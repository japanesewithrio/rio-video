"""Voice conversion: Aivis line -> Ye's timbre via Seed-VC (HF Space). n3/vc/jobs.json: [{"src": "t13_02", "out": "y13_02.wav"}]. Reference = /tmp/ref.wav (decrypted)."""
import json, os, shutil, time
from gradio_client import Client, handle_file
H = os.path.dirname(os.path.abspath(__file__)); G = os.path.join(H, "..", "gv", "out"); O = os.path.join(H, "out"); os.makedirs(O, exist_ok=True)
tok = os.environ.get("HF_TOKEN") or None
cl = Client("Plachta/Seed-VC", **({"token": tok} if tok else {}))
open(os.path.join(H, "api.txt"), "w").write(str(cl.view_api(return_format="str")))
jobs = json.load(open(os.path.join(H, "jobs.json")))
for j in jobs:
    dst = os.path.join(O, j["out"])
    if os.path.exists(dst) and not j.get("force"): continue
    for a in range(4):
        try:
            res = cl.predict(source_audio_path=handle_file(os.path.join(G, j["src"] + ".wav")), target_audio_path=handle_file("/tmp/ref.wav"),
                             diffusion_steps=j.get("steps", 30), length_adjust=1.0, inference_cfg_rate=j.get("cfg", 0.7), f0_condition=j.get("f0", False),
                             auto_f0_adjust=True, pitch_shift=j.get("pitch", 0), api_name="/predict_1")
            p = res[1] if isinstance(res, (list, tuple)) and len(res) > 1 else res
            p = p[1] if isinstance(p, (list, tuple)) else p
            p = p["path"] if isinstance(p, dict) else p
            shutil.copy(p, dst); print("OK", j["out"], flush=True); break
        except Exception as e:
            print("retry", j["out"], a, type(e).__name__, str(e)[:300], flush=True); time.sleep(20)
