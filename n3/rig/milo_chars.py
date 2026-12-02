"""Image puppets for the Rio & Milo story videos (front view, waist up).
rio(pose, head) / milo(pose, head) -> RGBA image + anchor (x of neck, y of the body's bottom edge)."""
import json, os
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__))
_cache = {}


def _img(p, clean=False):
    if p not in _cache:
        im = Image.open(os.path.join(H, p)).convert('RGBA')
        if clean:      # drop stray bits of the neighbour pose that touch the left/right edge (Rio p07/p08)
            import numpy as np
            from PIL import ImageChops
            a = np.array(im); m = a[..., 3] > 20
            lab = _label(m); keep = np.zeros_like(m)
            sizes = {}
            for v in np.unique(lab[lab > 0]): sizes[v] = (lab == v).sum()
            big = max(sizes.values()) if sizes else 0
            for v, n in sizes.items():
                if n > 0.04 * big: keep |= lab == v
            a[..., 3] = np.where(keep, a[..., 3], 0); im = Image.fromarray(a)
        _cache[p] = im
    return _cache[p]


def _label(m):
    """connected components without scipy (the GitHub runner has only pillow + numpy)"""
    import numpy as np
    from PIL import Image as _I
    lab = np.zeros(m.shape, np.int32); n = 0
    ys, xs = np.nonzero(m)
    seen = np.zeros(m.shape, bool)
    for y0, x0 in zip(ys, xs):
        if seen[y0, x0]: continue
        n += 1; st = [(y0, x0)]; seen[y0, x0] = True
        while st:
            y, x = st.pop(); lab[y, x] = n
            for yy, xx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= yy < m.shape[0] and 0 <= xx < m.shape[1] and m[yy, xx] and not seen[yy, xx]:
                    seen[yy, xx] = True; st.append((yy, xx))
    return lab


RINFO = json.load(open(os.path.join(H, 'poses/info.json')))
RCHIN = json.load(open(os.path.join(H, 'poses/chin.json')))      # anchor in exp2/<head>.png (neck bottom)
GINFO = json.load(open(os.path.join(H, 'girl/poses/info.json')))
GCHIN = json.load(open(os.path.join(H, 'girl/exp/chin.json')))


RCHIN_C = {}


def _chin_c(head):
    """chin bottom of a neckless Rio head exp2/<head>_c.png (lowest opaque row, its centre x)"""
    if head not in RCHIN_C:
        import numpy as np
        a = np.asarray(_img('exp2/%s_c.png' % head))[..., 3] > 128
        ys, xs = np.where(a); yb = ys.max()
        RCHIN_C[head] = (float(xs[ys > yb - 4].mean()), float(yb))
    return RCHIN_C[head]


def rio(pose, head, pad=60):
    cx, ntop, nw, (x0, y0, x1, y1) = RINFO[str(pose)]
    body = _img('poses/p%02d.png' % pose, clean=True); hd = _img('exp2/%s_c.png' % head)
    s = 0.93 / 0.96; hd = hd.resize((round(hd.width * s), round(hd.height * s)), Image.LANCZOS)
    chx, chy = _chin_c(head)
    hx, hy = cx - chx * s, ntop + 14 - chy * s
    L, T = min(x0, hx) - pad, min(y0, hy) - pad; R, B = max(x1, hx + hd.width) + pad, y1
    can = Image.new('RGBA', (int(R - L), int(B - T)))
    can.alpha_composite(body, (int(x0 - L), int(y0 - T)))
    can.alpha_composite(hd, (int(round(hx - L)), int(round(hy - T))))
    return can, (cx - L, B - T)


def milo(pose, head, pad=60):
    cx, ntop, nw, (x0, y0, x1, y1) = GINFO[str(pose)]
    body = _img('girl/poses/p%02d.png' % pose); hd = _img('girl/exp/%s_c.png' % head)
    s = 0.47; hd = hd.resize((round(hd.width * s), round(hd.height * s)), Image.LANCZOS)
    hx, hy = cx - GCHIN[head][0] * s, ntop + 6 - GCHIN[head][1] * s
    L, T = min(x0, hx) - pad, min(y0, hy) - pad; R, B = max(x1, hx + hd.width) + pad, y1
    can = Image.new('RGBA', (int(R - L), int(B - T)))
    can.alpha_composite(body, (int(x0 - L), int(y0 - T)))
    can.alpha_composite(hd, (int(round(hx - L)), int(round(hy - T))))
    return can, (cx - L, B - T)


# mouth of each head in its own _c image (centre x, centre y, width, height) - measured by eye on a_big_c / a_c
MOUTH = {'rio': (315, 420, 92, 72), 'milo': (408, 500, 66, 62)}   # y = closed mouth line


def mouth_in(who, pose, head):
    """mouth centre/size inside the composed puppet image returned by rio()/milo() (same pad=60)"""
    pad = 60
    if who == 'rio':
        cx, ntop, nw, (x0, y0, x1, y1) = RINFO[str(pose)]
        s = 0.93 / 0.96; hd = _img('exp2/%s_c.png' % head)
        chx, chy = _chin_c(head); hx, hy = cx - chx * s, ntop + 14 - chy * s
        hw = round(hd.width * s)
    else:
        cx, ntop, nw, (x0, y0, x1, y1) = GINFO[str(pose)]
        s = 0.47; hd = _img('girl/exp/%s_c.png' % head)
        hx, hy = cx - GCHIN[head][0] * s, ntop + 6 - GCHIN[head][1] * s
        hw = round(hd.width * s)
    L, T = min(x0, hx) - pad, min(y0, hy) - pad
    mx, my, mw, mh = MOUTH[who]
    return (round(hx - L) + mx * s, round(hy - T) + my * s, mw * s, mh * s)
