"""Cut + align the glasses girl's 12 expression heads (like exp2/ for Rio).

Input : girl/exp/sheet.jpg (4x3 ChatGPT sheet, white background)
Output: girl/exp/<name>.png    640x720 RGBA, head with neck, all aligned
        girl/exp/<name>_c.png  same canvas, neck removed (for poses)
        girl/exp/align.json    per-head offset/scale used + chin anchor
Alignment: hair+glasses never change, so every head is matched to head 1
(smile) by its dark-pixel mask (shift + small scale search).
"""
import json, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = sys.argv[1] if len(sys.argv) > 1 else 'girl/exp'
NAMES = ['smile', 'laugh', 'happy', 'a',
         'o', 'surprise', 'worried', 'cry',
         'angry', 'embarrassed', 'think', 'lookup']
CW, CH = 640, 720          # canvas, same as exp2/
SCALE = 1.25               # sheet px -> canvas px
TOP = 40                   # top of head on canvas (exp2 uses ~40)

src = np.asarray(Image.open(f'{HERE}/sheet.jpg').convert('RGB')).astype(np.float32)
H, W, _ = src.shape
mn = src.min(2)

# ---- background: white region connected to the border --------------------
bgc = mn > 232
lab, _ = ndi.label(bgc)
border = set(np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])) - {0}
bg = np.isin(lab, list(border))
fg = ~bg
fg = ndi.binary_fill_holes(fg)
lab2, n = ndi.label(fg)
sizes = ndi.sum(fg, lab2, range(1, n + 1))
keep = [i + 1 for i, s in enumerate(sizes) if s > 20000]
assert len(keep) == 12, len(keep)
objs = ndi.find_objects(lab2)
heads = sorted(keep, key=lambda i: (round(objs[i - 1][0].start / 400), objs[i - 1][1].start))

# soft alpha: inside = 1, edge pixels fade by how white they are
dist_in = ndi.distance_transform_edt(fg)


def cut(i):
    sl = objs[i - 1]
    y0, y1 = sl[0].start - 4, sl[0].stop + 4
    x0, x1 = sl[1].start - 4, sl[1].stop + 4
    m = (lab2[y0:y1, x0:x1] == i)
    rgb = src[y0:y1, x0:x1]
    a = m.astype(np.float32)
    edge = m & (dist_in[y0:y1, x0:x1] <= 2)
    whiteness = np.clip((mn[y0:y1, x0:x1] - 200) / 55, 0, 1)
    a[edge] = np.minimum(1, 1 - whiteness[edge] * 0.9)
    # un-premultiply from white so edges don't keep a white halo
    al = np.clip(a, 1e-3, 1)[..., None]
    rgb2 = np.clip((rgb - 255 * (1 - al)) / al, 0, 255)
    rgb2 = np.where(a[..., None] > 0.99, rgb, rgb2)
    return np.dstack([rgb2, a * 255]).astype(np.uint8), (x0, y0)


cuts = [cut(i) for i in heads]
dark = [(c[0][..., :3].min(2) < 90) & (c[0][..., 3] > 128) for c in cuts]


def place(img, s, dx, dy):
    """scale RGBA img by s and paste with its top-left at (dx,dy) on canvas."""
    im = Image.fromarray(img)
    w, h = im.size
    im = im.resize((round(w * s), round(h * s)), Image.LANCZOS)
    can = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
    can.alpha_composite(im, (round(dx), round(dy)))
    return can


# reference = head 1: hair mask on canvas
ref_img, _ = cuts[0]
rh, rw = ref_img.shape[:2]
ref_dx = (CW - rw * SCALE) / 2 + 20   # nudge right: ponytail sticks out left
ref_dy = TOP
ref_dark = np.asarray(place(np.dstack([np.repeat(dark[0][..., None] * 255, 3, 2), dark[0] * 255]).astype(np.uint8),
                            SCALE, ref_dx, ref_dy))[..., 3] > 128


def score(mask_img, s, dx, dy):
    m = np.asarray(place(mask_img, s, dx, dy))[..., 3] > 128
    inter = (m & ref_dark).sum()
    return inter / ((m | ref_dark).sum() + 1)


out = {}
for k, (name, (img, org)) in enumerate(zip(NAMES, cuts)):
    dm = dark[k]
    # only hair/glasses-ish area: upper 62% of the head (face features change below)
    dm = dm.copy(); dm[int(dm.shape[0] * 0.62):] = False
    mimg = np.dstack([np.repeat(dm[..., None] * 255, 3, 2), dm * 255]).astype(np.uint8)
    if k == 0:
        best = (1.0, SCALE, ref_dx, ref_dy)
    else:
        # coarse: centre the bbox, then search
        h, w = img.shape[:2]
        bx = ref_dx + (rw - w) * SCALE / 2
        by = ref_dy + (rh - h) * SCALE / 2
        best = (-1, None, None, None)
        for s in np.arange(SCALE * 0.97, SCALE * 1.031, SCALE * 0.01):
            for dx in range(-14, 15, 2):
                for dy in range(-14, 15, 2):
                    sc = score(mimg, s, bx + dx, by + dy)
                    if sc > best[0]:
                        best = (sc, s, bx + dx, by + dy)
        sc0, s0, x0, y0 = best
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for ds in (-0.004, 0, 0.004):
                    sc = score(mimg, s0 + ds, x0 + dx, y0 + dy)
                    if sc > best[0]:
                        best = (sc, s0 + ds, x0 + dx, y0 + dy)
    sc, s, dx, dy = best
    can = place(img, s, dx, dy)
    can.save(f'{HERE}/{name}.png')
    out[name] = dict(iou=round(float(sc), 4), scale=round(float(s), 4), dx=round(float(dx), 1), dy=round(float(dy), 1))
    print(name, out[name])

json.dump(out, open(f'{HERE}/align.json', 'w'), indent=1)
