"""Put a girl expression head on a girl pose. compose(pose_idx, expr) -> RGBA image (sheet-px scale)."""
import json
from PIL import Image
D = 'girl'
INFO = json.load(open(f'{D}/poses/info.json'))
CHIN = json.load(open(f'{D}/exp/chin.json'))
HEAD_SCALE = 48 / 100      # body neck width / head neck width
CHIN_DROP = 6              # chin sits this many px below the stump top


def compose(idx, expr, pad=40):
    cx, ntop, nw, (x0, y0, x1, y1) = INFO[str(idx)]
    body = Image.open(f'{D}/poses/p{idx:02d}.png')
    head = Image.open(f'{D}/exp/{expr}_c.png')
    s = HEAD_SCALE * 47 / 48          # bodies are normalised (shirt width 255), so one head size for all
    head = head.resize((round(head.width * s), round(head.height * s)), Image.LANCZOS)
    chx, chy = CHIN[expr][0] * s, CHIN[expr][1] * s
    hx, hy = cx - chx, ntop + CHIN_DROP - chy           # head top-left in sheet coords
    L, T = min(x0, hx) - pad, min(y0, hy) - pad
    R, B = max(x1, hx + head.width) + pad, y1
    can = Image.new('RGBA', (int(R - L), int(B - T)), (0, 0, 0, 0))
    can.alpha_composite(body, (int(x0 - L), int(y0 - T)))
    can.alpha_composite(head, (int(round(hx - L)), int(round(hy - T))))
    return can
