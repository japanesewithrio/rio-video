"""Cut an AI character off its plain light background (flood fill from the border) -> RGBA, cropped to the figure."""
import numpy as np
from PIL import Image, ImageFilter
from collections import deque
def cut(path, tol=28, neutral=False):
    im = Image.open(path).convert("RGB"); a = np.array(im).astype(int); h, w, _ = a.shape
    bgc = np.median(np.concatenate([a[0, :], a[-1, :], a[:, 0], a[:, -1]]), axis=0)
    d = np.abs(a - bgc).max(axis=2); near = d <= tol
    if neutral:
        near = (a.max(axis=2) - a.min(axis=2)) < 22; d = np.where(near, 0, 255)
    seen = np.zeros((h, w), bool); q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if near[y, x] and not seen[y, x]: seen[y, x] = True; q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if near[y, x] and not seen[y, x]: seen[y, x] = True; q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            yy, xx = y + dy, x + dx
            if 0 <= yy < h and 0 <= xx < w and near[yy, xx] and not seen[yy, xx]: seen[yy, xx] = True; q.append((yy, xx))
    # enclosed light gaps (between legs / beside arms) and the floor shadow, in the lower body only
    sat = a.max(axis=2) - a.min(axis=2); bright = a.min(axis=2)
    low = np.zeros((h, w), bool); low[int(h * .55):] = (d[int(h * .55):] <= 40) | ((sat[int(h * .55):] < 14) & (bright[int(h * .55):] > 150))
    low[int(h * .55):int(h * .86)] &= (d[int(h * .55):int(h * .86)] <= 22)
    low[int(h * .9):] |= (sat[int(h * .9):] < 60) & (bright[int(h * .9):] > 170)
    low[int(h * .93):] |= (sat[int(h * .93):] < 58)
    seen = seen | low
    if neutral:    # a wide floor band remains beside the skirt: clip rows below the hips to the skirt width
        ys = int(h * .72); cols = np.where(~seen[ys])[0]
        if len(cols):
            cx, wd = (cols.min() + cols.max()) // 2, cols.max() - cols.min()
            xs = np.arange(w); out = np.abs(xs - cx) > wd * .62 + 8
            seen[int(h * .74):, out] = True
    alpha = Image.fromarray(((~seen) * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    out = im.convert("RGBA"); out.putalpha(alpha); return out
