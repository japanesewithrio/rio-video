"""Rio v2 (looks like Ye): Kontext edits of the existing anime Rio. No photo of Ye is used or stored - the hair is described in words.
n3/rio2/jobs.json: [{"out": "x.png", "ref": "kb_rio", "prompt": "..."}] -> n3/rio2/out/x.png"""
import io, json, os, shutil, sys, time
from gradio_client import Client, handle_file
H = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(os.path.dirname(H), "cartoon", "assets"); O = os.path.join(H, "out"); os.makedirs(O, exist_ok=True)
tok = os.environ.get("HF_TOKEN") or None
for j in json.load(open(os.path.join(H, "jobs.json"))):
    dst = os.path.join(O, j["out"])
    if os.path.exists(dst) and not j.get("force"):
        continue
    ref = j["ref"] if os.path.exists(j["ref"]) else os.path.join(A, j["ref"] + ".png")
    for attempt in range(4):
        try:
            if j.get("t2i"):
                cl = Client("mcp-tools/Qwen-Image-Fast", **({"token": tok} if tok else {}))
                res = cl.predict(prompt=j["prompt"], aspect_ratio=j.get("aspect", "16:9"), randomize_seed=True, api_name="/generate_image")
            else:
                cl = Client("mcp-tools/FLUX.1-Kontext-Dev", **({"token": tok} if tok else {}))
                res = cl.predict(input_image=handle_file(ref), prompt=j["prompt"][:600], guidance_scale=j.get("gs", 2.5), steps=24, randomize_seed=True, api_name="/infer")
            p = res[0] if isinstance(res, (list, tuple)) else res
            p = p["path"] if isinstance(p, dict) else p
            shutil.copy(p, dst); print("OK", j["out"], flush=True); break
        except Exception as e:
            print("retry", j["out"], attempt, type(e).__name__, str(e)[:200], flush=True); time.sleep(25)
