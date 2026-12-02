"""(generated from cut_run4.py) Cut the 4 ARMLESS run bodies; orig doc: Cut the 4-frame run (girl/runs/sheet_run4.jpg, one row, ground line) -> girl/runs/r1..r4.png,
update info.json (r1..r4 replace the old 8-frame run; old frames kept in runs/v1/). Loop r1-r4."""
import json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
D = 'girl/runs'
src = np.asarray(Image.open('girl/arms/armless_sheet.jpg').convert('RGB')).astype(np.float32)
H, W, _ = src.shape; mn = src.min(2)
rows = [y for y in range(H) if (mn[y] < 200).mean() > 0.5]
g0, g1 = rows[0], rows[-1]
work = src.copy()
for y in range(g0 - 2, g1 + 3):
    for x in np.where(mn[y] < 240)[0]:
        if mn[g0 - 5, x] > 225: work[y, x] = 255
wm = work.min(2)
lab, _ = ndi.label(wm > 232)
border = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
fg0 = ~np.isin(lab, list(border)); fg = ndi.binary_fill_holes(fg0)
# enclosed background (gap between arm and body): neutral near-white blobs stay transparent
neutral = (wm > 248) & ((work.max(2) - wm) < 5)
hl_, hn_ = ndi.label(neutral & ~np.isin(lab, list(border)))
for j in range(1, hn_ + 1):
    if (hl_ == j).sum() > 800: fg &= ~(hl_ == j)
fg = ndi.binary_opening(fg, iterations=1)
lab2, n = ndi.label(fg); sz = ndi.sum(fg, lab2, range(1, n + 1))
comps = [i + 1 for i, s in enumerate(sz) if s > 400]
# group by head: each frame's hair blob gives its x; assign each component to the nearest head
hair = (src.max(2) < 90) & fg
hl, hn = ndi.label(hair); hs = ndi.sum(hair, hl, range(1, hn + 1))
heads = sorted([np.where(hl == i + 1)[1].mean() for i in np.argsort(hs)[-4:]])
print('heads', [int(h) for h in heads])
groups = {k: np.zeros_like(fg) for k in range(4)}
for c in comps:
    m = lab2 == c; cx = np.where(m)[1].mean()
    groups[int(np.argmin([abs(cx - h) for h in heads]))] |= m
info = {}
for k in range(4):
    m = groups[k]; dist = ndi.distance_transform_edt(m)
    ys, xs = np.where(m)
    y0, y1, x0, x1 = ys.min() - 3, ys.max() + 3, xs.min() - 3, xs.max() + 4
    mm = m[y0:y1, x0:x1]; a = mm.astype(np.float32)
    edge = mm & (dist[y0:y1, x0:x1] <= 2)
    wh = np.clip((wm[y0:y1, x0:x1] - 200) / 55, 0, 1)
    a[edge] = np.minimum(1, 1 - wh[edge] * 0.9)
    rgb = work[y0:y1, x0:x1]; al = np.clip(a, 1e-3, 1)[..., None]
    rgb2 = np.where(a[..., None] > 0.99, rgb, np.clip((rgb - 255 * (1 - al)) / al, 0, 255))
    name = f'b{k + 1}'
    Image.fromarray(np.dstack([rgb2, a * 255]).astype(np.uint8)).save(f'girl/arms/{name}.png')
    info[name] = dict(box=[int(x0), int(y0), int(x1), int(y1)], ground=int(g0), above=int(g0 - ys.max()),
                      head_cx=round(float(heads[k] - x0), 1), sheet='armless_sheet.jpg')
    print(name, info[name])
json.dump(info, open('girl/arms/body_info.json', 'w'), indent=0)
