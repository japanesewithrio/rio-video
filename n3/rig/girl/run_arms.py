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
ARM_S = 0.24                     # arm piece -> body scale (compact arms like Rio)
SWING = 28                       # degrees each way
CENTER = -8                      # rest angle: forearm about horizontal at chest height
OUT_W, OUT_H, VIEW = 700, 640, 0.56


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
    c = Image.new('RGBA', (W, H), (255, 255, 255, 255))
    gx, gy = W // 2, H - 60
    ox = int(gx - info['head_cx']); oy = int(gy - info['above'] - body.height)
    ph = 2 * math.pi * k / 8
    th = CENTER + SWING * math.cos(ph)
    thf = CENTER - SWING * math.cos(ph)
    sh = (SH[i][0] + ox, SH[i][1] + oy)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); put_arm(lay, FAR, (sh[0] + 10, sh[1] - 4), thf); c.alpha_composite(lay)
    c.alpha_composite(body, (ox, oy))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); put_arm(lay, NEAR, sh, th); c.alpha_composite(lay)
    return c.resize((OUT_W, OUT_H), Image.LANCZOS).convert('RGB')


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'girl/arms/run_arms.mp4'
    os.makedirs('/tmp/gra', exist_ok=True)
    fr = [frame(k) for k in range(8)]
    sheet = Image.new('RGB', (OUT_W * 4, OUT_H * 2))
    for k, f in enumerate(fr): sheet.paste(f, ((k % 4) * OUT_W, (k // 4) * OUT_H))
    sheet.resize((1400, 640)).save('girl/arms/contact.png')
    for n in range(48): fr[n % 8].save(f'/tmp/gra/{n:03d}.png')
    subprocess.run(f'ffmpeg -y -loglevel error -framerate 10 -i /tmp/gra/%03d.png -pix_fmt yuv420p {out}', shell=True, check=True)
    print('ok', out, SH)
