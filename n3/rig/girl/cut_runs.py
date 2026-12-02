"""Cut the girl's run/walk sheet (girl/runs/sheet.jpg: 4x3, side view facing right, ground lines)
-> girl/runs/r1..r8.png (run: contact, down, passing, up x2) + w1..w4.png (walk) + info.json
info: {name: {box:[x0,y0,x1,y1] in sheet, ground: y of line, above: px between lowest foot and ground, head_cx: x of head centre in the png}}"""
import json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
D = 'girl/runs'
src = np.asarray(Image.open(f'{D}/sheet.jpg').convert('RGB')).astype(np.float32)
H, W, _ = src.shape; mn = src.min(2)
dark = mn < 120
# ground lines: rows where dark pixels cover > 50% of the width
lines = [y for y in range(H) if dark[y].mean() > 0.5]
groups = []
for y in lines:
    if groups and y - groups[-1][-1] <= 2: groups[-1].append(y)
    else: groups.append([y])
grounds = [g[0] for g in groups]
assert len(grounds) == 3, grounds
work = src.copy()
for g in groups:
    for y in range(g[0] - 2, g[-1] + 3):
        for x in np.where(mn[y] < 240)[0]:
            if mn[g[0] - 5, x] > 225: work[y, x] = 255        # erase line unless a shoe sits on it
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
names = [f'r{i}' for i in range(1, 9)] + [f'w{i}' for i in range(1, 5)]
bands = [0] + [(grounds[i] + grounds[i + 1]) // 2 for i in range(2)] + [H]
cells = {}
for i, s in enumerate(sz):
    if s < 400: continue
    ys, xs = np.where(lab2 == i + 1)
    row = sum(ys.max() > g + 10 for g in grounds)          # by feet: which ground line it stands above
    cells.setdefault((row, int(xs.mean() // (W / 4))), []).append(i + 1)
assert len(cells) == 12, sorted(cells)
info = {}
for k, key in enumerate(sorted(cells)):
    m = np.isin(lab2, cells[key]); dist = ndi.distance_transform_edt(m)
    ys, xs = np.where(m)
    y0, y1, x0, x1 = ys.min() - 3, ys.max() + 3, xs.min() - 3, xs.max() + 4
    mm = m[y0:y1, x0:x1]; a = mm.astype(np.float32)
    edge = mm & (dist[y0:y1, x0:x1] <= 2)
    wh = np.clip((wm[y0:y1, x0:x1] - 200) / 55, 0, 1)
    a[edge] = np.minimum(1, 1 - wh[edge] * 0.9)
    rgb = work[y0:y1, x0:x1]; al = np.clip(a, 1e-3, 1)[..., None]
    rgb2 = np.where(a[..., None] > 0.99, rgb, np.clip((rgb - 255 * (1 - al)) / al, 0, 255))
    Image.fromarray(np.dstack([rgb2, a * 255]).astype(np.uint8)).save(f'{D}/{names[k]}.png')
    hair = (src[y0:y1, x0:x1].max(2) < 90) & mm
    hy = np.where(hair.any(1))[0]; top = hair[: hy.min() + 120]
    head_cx = float(np.where(top)[1].mean())
    g = grounds[key[0]]
    info[names[k]] = dict(box=[int(x0), int(y0), int(x1), int(y1)], ground=int(g), above=int(g - ys.max()), head_cx=round(head_cx, 1))
    print(names[k], info[names[k]])
json.dump(info, open(f'{D}/info.json', 'w'), indent=0)
