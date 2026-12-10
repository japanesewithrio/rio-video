"""Frames from the middle of every part of a mini video -> one grid jpg (for checking)."""
import json, subprocess, sys, tempfile, os
from PIL import Image
vid, out = sys.argv[1], sys.argv[2]
info = json.load(open(vid[:-4] + ".json"))
b = info["bounds"]
times = [1.3] + [2.6 + (b[i] + b[i + 1]) / 2 - b[0] for i in range(len(b) - 1)] + [info["secs"] - 1.0]
tmp = tempfile.mkdtemp()
ims = []
for i, t in enumerate(times):
    f = os.path.join(tmp, "%d.jpg" % i)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "%.2f" % t, "-i", vid, "-frames:v", "1", "-q:v", "3", f], check=True)
    ims.append(Image.open(f).resize((432, 768)))
g = Image.new("RGB", (432 * 4, 768 * ((len(ims) + 3) // 4)), "white")
for i, im in enumerate(ims):
    g.paste(im, (432 * (i % 4), 768 * (i // 4)))
g.save(out, quality=85)
print("grid", out, ["%.1f" % t for t in times])
