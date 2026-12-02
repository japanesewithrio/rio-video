"""Cut the running-arm piece (girl/arms/arm_sheet.jpg) -> girl/arms/arm_near.png, arm_far.png (darker),
arm_info.json: pivot (shoulder joint inside the sleeve cap) in png coords."""
import json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
src = np.asarray(Image.open('girl/arms/arm_sheet.jpg').convert('RGB')).astype(np.float32)
mn = src.min(2)
neutral = (mn > 236) & ((src.max(2) - mn) < 8)      # pure background; the sleeve is pink-tinted
lab, _ = ndi.label(neutral)
border = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
fg = ndi.binary_fill_holes(~np.isin(lab, list(border)))
l2, n = ndi.label(fg); sz = ndi.sum(fg, l2, range(1, n + 1)); m = l2 == (np.argmax(sz) + 1)
dist = ndi.distance_transform_edt(m)
ys, xs = np.where(m); y0, y1, x0, x1 = ys.min() - 3, ys.max() + 4, xs.min() - 3, xs.max() + 4
mm = m[y0:y1, x0:x1]; a = mm.astype(np.float32)
edge = mm & (dist[y0:y1, x0:x1] <= 2)
a[edge] = np.minimum(1, 1 - np.clip((mn[y0:y1, x0:x1][edge] - 200) / 55, 0, 1) * 0.9)
rgb = src[y0:y1, x0:x1]; al = np.clip(a, 1e-3, 1)[..., None]
rgb = np.where(a[..., None] > 0.99, rgb, np.clip((rgb - 255 * (1 - al)) / al, 0, 255))
Image.fromarray(np.dstack([rgb, a * 255]).astype(np.uint8)).save('girl/arms/arm_near.png')
far = rgb * np.array([0.93, 0.90, 0.92])          # back arm a bit darker
Image.fromarray(np.dstack([far, a * 255]).clip(0, 255).astype(np.uint8)).save('girl/arms/arm_far.png')
white = mm & (rgb.min(2) > 225) & ((rgb.max(2) - rgb.min(2)) >= 8)
wl, wn = ndi.label(white); s2 = ndi.sum(white, wl, range(1, wn + 1)); sl = wl == (np.argmax(s2) + 1)
sy, sx = np.where(sl)
pivot = [float((sx.min() + sx.max()) / 2), float(sy.min() + 0.35 * (sy.max() - sy.min()))]
json.dump(dict(pivot=pivot, size=[int(x1 - x0), int(y1 - y0)]), open('girl/arms/arm_info.json', 'w'))
print('arm', x1 - x0, y1 - y0, 'pivot', pivot)
