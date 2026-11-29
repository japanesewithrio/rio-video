"""Anime stills via free HF Spaces. n3/an/jobs.json: [{"out","prompt","ref"(path or "ye"), "aspect"}] -> n3/an/out/<out>.png"""
import json, os, sys, time, shutil
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gradio_client import Client, handle_file
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "out"); tok = os.environ.get("HF_TOKEN") or None
def read(res):
    if isinstance(res, (list, tuple)): res = res[0]
    if isinstance(res, dict): res = res.get("path") or res.get("url")
    return res
for j in json.load(open(os.path.join(H, "jobs.json"))):
    dst = os.path.join(OUT, j["out"] + ".png")
    if os.path.exists(dst) and not j.get("force"): continue
    ref = j.get("ref"); ref = "/tmp/ye.jpg" if ref == "ye" else (os.path.join(H, "..", "..", ref) if ref else None)
    for a in range(4):
        try:
            if ref:
                cl = Client("mcp-tools/FLUX.1-Kontext-Dev", **({"token": tok} if tok else {}))
                res = cl.predict(input_image=handle_file(ref), prompt=j["prompt"][:700], guidance_scale=j.get("g", 2.5), steps=28, randomize_seed=True, api_name="/infer")
            else:
                cl = Client("mcp-tools/Qwen-Image-Fast", **({"token": tok} if tok else {}))
                res = cl.predict(prompt=j["prompt"], aspect_ratio=j.get("aspect", "16:9"), randomize_seed=True, api_name="/generate_image")
            shutil.copy(read(res), dst); print("OK", j["out"], flush=True); break
        except Exception as e:
            print("retry", j["out"], a, type(e).__name__, str(e)[:200], flush=True); time.sleep(25)
