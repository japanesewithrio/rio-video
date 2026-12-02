"""Cut the girl's 12 headless upper bodies (girl/poses/sheet.jpg = waist-slimmed
by girl/slim_waist.py from sheet_orig.jpg) -> girl/poses/pNN.png + info.json.
info.json: {idx: [neck_cx, neck_top, neck_w, [x0,y0,x1,y1]]} in sheet coords (like poses/)."""
import json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
D = 'girl/poses'
src = np.asarray(Image.open(f'{D}/sheet.jpg').convert('RGB')).astype(np.float32)
H, W, _ = src.shape
mn = src.min(2)
lab, _ = ndi.label(mn > 232)
border = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
fg = ndi.binary_fill_holes(~np.isin(lab, list(border)))
lab2, n = ndi.label(fg)
sz = ndi.sum(fg, lab2, range(1, n + 1))
cells = {}
for i, s in enumerate(sz):
    if s < 300: continue
    ys, xs = np.where(lab2 == i + 1)
    key = (int(ys.mean() // (H / 3)), int(xs.mean() // (W / 4)))
    cells.setdefault(key, []).append(i + 1)
assert len(cells) == 12, sorted(cells)
dist = ndi.distance_transform_edt(fg)
info = {}
for k, key in enumerate(sorted(cells)):
    m = np.isin(lab2, cells[key])
    ys, xs = np.where(m)
    y0, y1, x0, x1 = ys.min() - 3, ys.max() + 1, xs.min() - 3, xs.max() + 4
    mm = m[y0:y1, x0:x1]
    a = mm.astype(np.float32)
    edge = mm & (dist[y0:y1, x0:x1] <= 2)
    wh = np.clip((mn[y0:y1, x0:x1] - 200) / 55, 0, 1)
    a[edge] = np.minimum(1, 1 - wh[edge] * 0.9)
    # bottom edge = sheet crop line: keep fully opaque
    rgb = src[y0:y1, x0:x1]
    al = np.clip(a, 1e-3, 1)[..., None]
    rgb2 = np.where(a[..., None] > 0.99, rgb, np.clip((rgb - 255 * (1 - al)) / al, 0, 255))
    Image.fromarray(np.dstack([rgb2, a * 255]).astype(np.uint8)).save(f'{D}/p{k+1:02d}.png')
    # neck stump: topmost run 35-80 px wide whose centre, 45 px lower, sits in a run >150 px (shoulders)
    def runs(r):
        xs_ = np.where(mm[r])[0]
        if len(xs_) == 0: return []
        br = np.where(np.diff(xs_) > 1)[0]
        st = np.r_[xs_[0], xs_[br + 1]]; en = np.r_[xs_[br], xs_[-1]]
        return list(zip(st, en))
    found = None
    for r in range(mm.shape[0] - 50):
        for a0, a1 in runs(r):
            w_ = a1 - a0
            if 35 <= w_ <= 80:
                c = (a0 + a1) // 2
                for b0, b1 in runs(r + 45):
                    if b0 <= c <= b1 and b1 - b0 > 150:
                        found = (r, c); break
            if found: break
        if found: break
    ntop, cx = found
    seg = [ab for ab in runs(ntop + 12) if ab[0] <= cx <= ab[1]][0]
    nw = int(seg[1] - seg[0]); cx = int((seg[0] + seg[1]) // 2)
    info[k + 1] = [int(cx + x0), int(ntop + y0), nw, [int(x0), int(y0), int(x1), int(y1)]]
    print(k + 1, info[k + 1])
json.dump(info, open(f'{D}/info.json', 'w'))
