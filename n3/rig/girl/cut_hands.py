"""Cut the girl's 12 hands (girl/hands/sheet.jpg, 4x3) -> girl/hands/<name>.png (sheet scale).
Holes (OK ring, pinch gap) are made transparent; other enclosed light areas (phone screen) stay."""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
D = 'girl/hands'
NAMES = ['palm', 'cup', 'fist', 'point', 'thumb', 'ok', 'peace', 'card', 'phone', 'pen', 'pinch', 'offer']
HOLES = {'ok', 'pinch'}
src = np.asarray(Image.open(f'{D}/sheet.jpg').convert('RGB')).astype(np.float32)
H, W, _ = src.shape; mn = src.min(2); mx = src.max(2)
white = (mn > 238) & (mx - mn < 10)
lab, _ = ndi.label(mn > 232)
border = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
bg = np.isin(lab, list(border))
fg = ndi.binary_fill_holes(~bg)
lab2, n = ndi.label(fg)
sz = ndi.sum(fg, lab2, range(1, n + 1))
cells = {}
for i, s in enumerate(sz):
    if s < 500: continue
    ys, xs = np.where(lab2 == i + 1)
    cells.setdefault((int(ys.mean() // (H / 3)), int(xs.mean() // (W / 4))), []).append(i + 1)
assert len(cells) == 12, sorted(cells)
for k, key in enumerate(sorted(cells)):
    name = NAMES[k]
    m = np.isin(lab2, cells[key])
    if name in HOLES:
        wl, wn = ndi.label(white & m)
        for j in range(1, wn + 1):
            if (wl == j).sum() > 150: m &= ~(wl == j)
    dist = ndi.distance_transform_edt(m)
    ys, xs = np.where(m)
    y0, y1, x0, x1 = ys.min() - 3, ys.max() + 4, xs.min() - 3, xs.max() + 4
    mm = m[y0:y1, x0:x1]; a = mm.astype(np.float32)
    edge = mm & (dist[y0:y1, x0:x1] <= 2)
    wh = np.clip((mn[y0:y1, x0:x1] - 200) / 55, 0, 1)
    a[edge] = np.minimum(1, 1 - wh[edge] * 0.9)
    rgb = src[y0:y1, x0:x1]; al = np.clip(a, 1e-3, 1)[..., None]
    rgb2 = np.where(a[..., None] > 0.99, rgb, np.clip((rgb - 255 * (1 - al)) / al, 0, 255))
    Image.fromarray(np.dstack([rgb2, a * 255]).astype(np.uint8)).save(f'{D}/{name}.png')
    print(name, x1 - x0, y1 - y0)
