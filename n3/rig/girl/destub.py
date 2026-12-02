"""Remove the leftover back-arm stub from the armless run bodies girl/arms/b1..b4.png (in place,
originals kept as bN_raw.png). Cut = everything behind a 'back line' through the crop-top back edge
(leaning forward, slope SLOPE), between the shoulder and the crop-top hem; new outline drawn on the cut."""
import os, shutil
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
SLOPE = 0.15; LINE = np.array([77, 45, 50], np.float32); T = 3.5
for k in range(1, 5):
    fn = f'girl/arms/b{k}.png'; raw = f'girl/arms/b{k}_raw.png'
    if not os.path.exists(raw): shutil.copy(fn, raw)
    a = np.asarray(Image.open(raw)).astype(np.float32)
    al = a[..., 3] > 128
    white = al & (a[..., :3].min(2) > 225)
    wl, wn = ndi.label(white); sz = ndi.sum(white, wl, range(1, wn + 1))
    top = wl == (np.argmax(sz) + 1)                         # crop top (+ stub sleeve)
    ys, xs = np.where(top); y_t, y_b = ys.min(), ys.max()
    yr = y_b - 25
    x_low = np.where(al[yr])[0].min() + 2
    yy = np.arange(a.shape[0])[:, None]; xx = np.arange(a.shape[1])[None, :]
    back = x_low + (yr - yy) * SLOPE
    hair = a[..., :3].max(2) < 90
    cut = al & (xx < back) & (yy >= y_t - 10) & (yy <= yr) & ~hair
    keep = al & ~cut
    keep = ndi.binary_opening(keep, iterations=2) | (al & hair)
    lab, n = ndi.label(keep); sz2 = ndi.sum(keep, lab, range(1, n + 1))
    keep = lab == (np.argmax(sz2) + 1)                     # drop loose bits
    out = a.copy(); out[..., 3] = np.where(keep, a[..., 3], 0)
    # outline along the cut
    f = ndi.distance_transform_edt(keep)
    near_cut = ndi.binary_dilation(cut, iterations=int(T) + 2)
    w = np.clip(T + 0.5 - f, 0, 1)[..., None]
    sel = (keep & near_cut)[..., None]
    out[..., :3] = np.where(sel, out[..., :3] * (1 - w) + LINE * w, out[..., :3])
    Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(fn)
    print(k, 'crop top', y_t, y_b, 'x_low', x_low, 'cut px', int(cut.sum()))
