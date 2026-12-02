"""Cut the 6 two-body redraws (girl/poses/redo/pAABB.jpg) -> girl/poses/pNN.png + info.json.
Each body is scaled so its crop-top width = 255 px (same as the first sheet)."""
import json, glob, os
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
D = 'girl/poses'; TARGET_SHIRT_W = 255
info = {}
for fn in sorted(glob.glob(f'{D}/redo/p*.jpg')):
    ids = [int(os.path.basename(fn)[1:3]), int(os.path.basename(fn)[3:5])]
    src = np.asarray(Image.open(fn).convert('RGB')).astype(np.float32)
    H, W, _ = src.shape; mn = src.min(2)
    lab, _ = ndi.label(mn > 232)
    border = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
    fg = ndi.binary_fill_holes(~np.isin(lab, list(border)))
    # shirts: big white blobs inside the bodies
    sh = (mn > 225) & fg & (ndi.distance_transform_edt(fg) > 3)
    sl, n = ndi.label(sh); sz = ndi.sum(sh, sl, range(1, n + 1))
    shirts = []
    for side in (0, 1):
        sel = np.zeros_like(sh)
        for i in range(1, n + 1):
            if sz[i - 1] < 0.05 * sz.max(): continue
            cxs = np.where(sl == i)[1].mean()
            if (cxs < W / 2) == (side == 0): sel |= sl == i
        ys, xs = np.where(sel); shirts.append((xs.mean(), xs.max() - xs.min()))
    mid = (shirts[0][0] + shirts[1][0]) / 2
    lab2, n2 = ndi.label(fg)
    dist = ndi.distance_transform_edt(fg)
    for side, pid in enumerate(ids):
        m = np.zeros_like(fg)
        for i, s_ in enumerate(ndi.find_objects(lab2), 1):
            if s_ is None: continue
            comp = lab2 == i
            if comp.sum() < 300: continue
            if s_[0].stop >= H - 2 or s_[0].start <= 1 or s_[1].stop - s_[1].start > 0.6 * W: continue   # edge strips
            cx = np.where(comp)[1].mean()
            if (cx < mid) == (side == 0): m |= comp
        ys, xs = np.where(m)
        y0, y1, x0, x1 = ys.min() - 3, ys.max() + 1, max(0, xs.min() - 3), min(W, xs.max() + 4)
        mm = m[y0:y1, x0:x1]
        a = mm.astype(np.float32)
        edge = mm & (dist[y0:y1, x0:x1] <= 2)
        wh = np.clip((mn[y0:y1, x0:x1] - 200) / 55, 0, 1)
        a[edge] = np.minimum(1, 1 - wh[edge] * 0.9)
        rgb = src[y0:y1, x0:x1]; al = np.clip(a, 1e-3, 1)[..., None]
        rgb2 = np.where(a[..., None] > 0.99, rgb, np.clip((rgb - 255 * (1 - al)) / al, 0, 255))
        im = Image.fromarray(np.dstack([rgb2, a * 255]).astype(np.uint8))
        s = TARGET_SHIRT_W / shirts[side][1]
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        im.save(f'{D}/p{pid:02d}.png')
        # neck stump: topmost run 30-80 px wide that sits on a run >150 px (shoulders) 45 px lower
        al2 = np.asarray(im)[..., 3] > 128
        def runs(r):
            xs_ = np.where(al2[r])[0]
            if len(xs_) == 0: return []
            br = np.where(np.diff(xs_) > 1)[0]
            return list(zip(np.r_[xs_[0], xs_[br + 1]], np.r_[xs_[br], xs_[-1]]))
        found = None
        for r in range(al2.shape[0] - 60):
            for a0, a1 in runs(r):
                if 30 <= a1 - a0 <= 80:
                    c = (a0 + a1) // 2
                    if any(b0 <= c <= b1 and b1 - b0 > 150 for b0, b1 in runs(r + 60)):
                        found = (r, c); break
            if found: break
        if found is None:      # fallback: column through the shirt centre
            c = int(round((shirts[side][0] - x0) * s))
            col = np.where(al2[:, c])[0]; found = (col.min(), c)
        ntop, cx = found
        seg = [ab for ab in runs(ntop + 12) if ab[0] <= cx <= ab[1]][0]
        info[pid] = [int((seg[0] + seg[1]) // 2), int(ntop), int(seg[1] - seg[0]), [0, 0, im.width, im.height]]
        print(pid, 'scale %.3f' % s, info[pid])
json.dump({k: info[k] for k in sorted(info)}, open(f'{D}/info.json', 'w'))
