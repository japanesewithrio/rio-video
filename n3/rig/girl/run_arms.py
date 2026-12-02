"""Glasses girl run with swinging arm pieces (like Rio's arms/test.py -> ref/run_arms_test.mp4).
Armless bodies girl/arms/b1..b4 + arm_near/arm_far rotated about the shoulder. 8-frame cycle:
body = b[k%4], arms swing in antiphase over 8 frames (so left/right arms alternate).
Usage: python3 girl/run_arms.py [out.mp4]"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
D = 'girl/arms'
B = [Image.open(f'{D}/b{i}.png') for i in range(1, 5)]
BI = json.load(open(f'{D}/body_info.json'))
NEAR = Image.open(f'{D}/arm_near.png'); FAR = Image.open(f'{D}/arm_far.png')
PIV = json.load(open(f'{D}/arm_info.json'))['pivot']
ARM_S = 0.19                     # arm piece -> body scale (Ye: smaller arms)
SWING = 28                       # degrees each way
CENTER = -8                      # rest angle: forearm about horizontal at chest height
OUT_W, OUT_H, VIEW = 700, 640, 0.56
CLEAR = False                    # True: transparent full-size frames (export_frames)


def shoulder(im):
    """joint point: inside the back of the chest, ~50px under the top of the crop top"""
    a = np.asarray(im)
    white = (a[..., 3] > 128) & (a[..., :3].min(2) > 225)
    wl, wn = ndi.label(white); sz = ndi.sum(white, wl, range(1, wn + 1))
    ys, xs = np.where(wl == (np.argmax(sz) + 1))
    y = ys.min() + 52
    row = np.where(a[y, :, 3] > 128)[0]
    return float(row.min() + 30), float(y)


SH = [shoulder(b) for b in B]

PONY_SWING = [3, 12, -3, -9]      # ponytail angle per body frame (deg, + = tail end goes down)
BUST = [3, -14, 9, 6]             # bust offset per body frame (px, lags the body bob)


def split_pony(im, info):
    a = np.asarray(im).astype(np.float32)
    H, W = a.shape[:2]
    gray = (a[..., 3] > 200) & (a[..., :3].min(2) > 95) & (a[..., :3].max(2) < 185) & ((a[..., :3].max(2) - a[..., :3].min(2)) < 22)
    gray[int(H * 0.09):] = False; gray[:, int(info['head_cx'] + 20):] = False
    l, n = ndi.label(gray); sz = ndi.sum(gray, l, range(1, n + 1))
    ty, tx = [v.mean() for v in np.where(l == (np.argmax(sz) + 1))]
    yy = np.arange(H)[:, None]; xx = np.arange(W)[None, :]
    region = (xx < tx - 8 - (yy - ty) * 0.1) & (yy < ty + 170) & (a[..., 3] > 0)
    hairish = a[..., :3].max(2) < 140
    lab, n2 = ndi.label(region & (hairish | (a[..., 3] < 250)))
    if n2:
        sz2 = ndi.sum(region, lab, range(1, n2 + 1)); m = lab == (np.argmax(sz2) + 1)
    else:
        m = np.zeros((H, W), bool)
    m = ndi.binary_dilation(m, iterations=2) & region
    pony = a.copy(); pony[..., 3] *= m
    rest = a.copy(); rest[..., 3] *= ~m
    # bust centre: the most forward point of the crop top (largest white blob), a bit inside
    white = (a[..., 3] > 200) & (a[..., :3].min(2) > 225)
    wl, wn = ndi.label(white); wsz = ndi.sum(white, wl, range(1, wn + 1))
    top = wl == (np.argmax(wsz) + 1)
    ys_, xs_ = np.where(top)
    rows = np.arange(ys_.min(), ys_.max())
    front = np.array([xs_[ys_ == r].max() if (ys_ == r).any() else 0 for r in rows])
    r0 = rows[int(np.argmax(front))]
    bust = (float(front.max() - 40), float(r0))
    return (Image.fromarray(rest.astype(np.uint8)), Image.fromarray(pony.astype(np.uint8)), (float(tx), float(ty + 6)), bust)


def bounce(im, centre, dy, sigma=48):
    if centre is None or dy == 0: return im
    from scipy.ndimage import map_coordinates
    a = np.asarray(im).astype(np.float32); H, W = a.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = dy * np.exp(-((xx - centre[0]) ** 2 + (yy - centre[1]) ** 2) / (2 * sigma ** 2))
    out = np.stack([map_coordinates(a[..., c], [yy - d, xx], order=1, mode='nearest') for c in range(4)], -1)
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


PARTS = [split_pony(b, BI[f'b{i + 1}']) for i, b in enumerate(B)]


def pony_base(pony, piv, r0=40, r1=70):
    a = np.asarray(pony).astype(np.float32); H, W = a.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.hypot(xx - piv[0], yy - piv[1])
    a[..., 3] *= np.clip((r1 - d) / (r1 - r0), 0, 1)
    return Image.fromarray(a.astype(np.uint8))


BASES = [pony_base(p[1], p[2]) for p in PARTS]


def put_arm(canvas, arm, at, ang):
    a = arm.resize((int(arm.width * ARM_S), int(arm.height * ARM_S)), Image.LANCZOS)
    px, py = PIV[0] * ARM_S, PIV[1] * ARM_S
    R = int(max(a.size) * 1.5)
    big = Image.new('RGBA', (2 * R, 2 * R), (0, 0, 0, 0)); big.paste(a, (int(R - px), int(R - py)))
    big = big.rotate(ang, resample=Image.BICUBIC, center=(R, R))   # + = counter-clockwise = forward
    canvas.alpha_composite(big, (int(at[0] - R), int(at[1] - R)))


def frame(k):
    i = k % 4; body = B[i]; info = BI[f'b{i + 1}']
    W, H = int(OUT_W / VIEW), int(OUT_H / VIEW)
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0) if CLEAR else (255, 255, 255, 255))
    gx, gy = W // 2, H - 60
    ox = int(gx - info['head_cx']); oy = int(gy - info['above'] - body.height)
    ph = 2 * math.pi * k / 8
    th = CENTER + SWING * math.cos(ph)
    thf = CENTER - SWING * math.cos(ph)
    sh = (SH[i][0] + ox, SH[i][1] + oy)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); put_arm(lay, FAR, (sh[0] + 10, sh[1] - 4), thf); c.alpha_composite(lay)
    rest, pony, piv, bust = PARTS[i]
    big = Image.new('RGBA', body.size, (0, 0, 0, 0)); big.alpha_composite(pony)
    big = big.rotate(PONY_SWING[i] + 5 * math.sin(ph), resample=Image.BICUBIC, center=piv)
    c.alpha_composite(big, (ox, oy))
    c.alpha_composite(bounce(rest, bust, BUST[i]), (ox, oy))
    c.alpha_composite(BASES[i], (ox, oy))          # un-rotated ponytail root hides the seam at the hair tie
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); put_arm(lay, NEAR, sh, th); c.alpha_composite(lay)
    if CLEAR: return c, (gx, gy)
    return c.resize((OUT_W, OUT_H), Image.LANCZOS).convert('RGB')


def export_frames(d='girl/arms/run_frames'):
    """transparent RGBA run frames f0..f7.png, cropped; anchor.json = [x of head centre, ground y] per frame"""
    global CLEAR
    CLEAR = True; os.makedirs(d, exist_ok=True); anc = []
    for k in range(8):
        c, (gx, gy) = frame(k); bb = c.getbbox(); c = c.crop(bb); c.save(f'{d}/f{k}.png')
        anc.append([gx - bb[0], gy - bb[1]])
    json.dump(anc, open(f'{d}/anchor.json', 'w')); CLEAR = False


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'export':
        export_frames(); sys.exit()
    out = sys.argv[1] if len(sys.argv) > 1 else 'girl/arms/run_arms.mp4'
    os.makedirs('/tmp/gra', exist_ok=True)
    fr = [frame(k) for k in range(8)]
    sheet = Image.new('RGB', (OUT_W * 4, OUT_H * 2))
    for k, f in enumerate(fr): sheet.paste(f, ((k % 4) * OUT_W, (k // 4) * OUT_H))
    sheet.resize((1400, 640)).save('girl/arms/contact.png')
    for n in range(64): fr[n % 8].save(f'/tmp/gra/{n:03d}.png')
    subprocess.run(f'ffmpeg -y -loglevel error -framerate 10 -i /tmp/gra/%03d.png -pix_fmt yuv420p {out}', shell=True, check=True)
    print('ok', out, SH)
