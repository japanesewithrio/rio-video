"""Remove the leftover back-arm stub from the armless run bodies girl/arms/b1..b4.png (in place,
originals kept as bN_raw.png). Cut = everything behind a 'back line' through the crop-top back edge
(leaning forward, slope SLOPE), between the shoulder and the crop-top hem; new outline drawn on the cut."""
import os, shutil
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
SLOPE = 0.15; BULGE = 28; LINE = np.array([77, 45, 50], np.float32); T = 3.5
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
    # curved back: quadratic Bezier from the shoulder top to the hem, bulging backwards (shoulder blade)
    p0 = np.array([x_low + (yr - y_t) * SLOPE + 10, y_t - 8.0])   # shoulder top
    p2 = np.array([float(x_low), float(yr)])
    p1 = np.array([min(p0[0], p2[0]) - BULGE, y_t + 0.35 * (yr - y_t)])
    t = np.linspace(0, 1, 400)[:, None]
    curve = (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t ** 2 * p2
    xb = np.interp(np.arange(a.shape[0]), curve[:, 1], curve[:, 0])
    back = xb[:, None] + 0 * yy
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
