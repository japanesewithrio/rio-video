"""Our own lip-sync for the Wan anime clips (no free lip-sync model works on anime faces).
1. The mouth position in the clip's first frame is known (we composed the input image with milo_chars).
2. Track the face in every clip frame (OpenCV template match of the eyes/nose area) -> mouth moves with the head.
3. Paint over the clip's own mouth with skin colour and draw an anime mouth whose openness follows the voice.
Works in output space (1080x1920, clip cover-scaled)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUTLINE = (70, 34, 40); INSIDE = (150, 44, 60); TONGUE = (235, 128, 140); TEETH = (255, 255, 255)


class Tracker:
    """track a face patch through frames (numpy RGB, same size). pos0 = mouth (x, y) in frame 0, size = mouth (w, h)."""

    def __init__(self, f0, mouth, size):
        import cv2
        self.cv2 = cv2
        mx, my = mouth; mw, mh = size
        # template: eyes + nose band above the mouth (the mouth itself changes, so do not use it)
        w, h = int(mw * 3.2), int(mh * 2.6)
        self.tx0, self.ty0 = int(mx - w / 2), int(my - mh * 0.6 - h)
        g = cv2.cvtColor(f0, cv2.COLOR_RGB2GRAY)
        H, W = g.shape
        self.tx0 = max(0, min(W - w, self.tx0)); self.ty0 = max(0, min(H - h, self.ty0))
        self.tpl = g[self.ty0:self.ty0 + h, self.tx0:self.tx0 + w]
        self.off = (0.0, 0.0); self.w, self.h = w, h

    def track(self, f):
        cv2 = self.cv2
        g = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY); H, W = g.shape
        R = int(max(self.w, self.h) * 0.35)
        x0 = int(max(0, self.tx0 + self.off[0] - R)); y0 = int(max(0, self.ty0 + self.off[1] - R))
        x1 = int(min(W, self.tx0 + self.off[0] + self.w + R)); y1 = int(min(H, self.ty0 + self.off[1] + self.h + R))
        win = g[y0:y1, x0:x1]
        if win.shape[0] < self.h or win.shape[1] < self.w: return self.off
        r = cv2.matchTemplate(win, self.tpl, cv2.TM_CCOEFF_NORMED)
        _, mx, _, ml = cv2.minMaxLoc(r)
        if mx > 0.35:
            nx, ny = x0 + ml[0] - self.tx0, y0 + ml[1] - self.ty0
            self.off = (0.6 * nx + 0.4 * self.off[0], 0.6 * ny + 0.4 * self.off[1])   # a little smoothing
        return self.off


def skin_colour(f, x, y, w, h):
    """median colour of light, warm pixels in a ring around the mouth (the face skin of this frame)"""
    H, W, _ = f.shape
    x0, x1 = int(max(0, x - w)), int(min(W, x + w)); y0, y1 = int(max(0, y - h * 1.2)), int(min(H, y + h * 1.2))
    p = f[y0:y1, x0:x1].reshape(-1, 3).astype(int)
    ok = (p.min(1) > 150) & (p[:, 0] > p[:, 2] + 8)
    return tuple(int(v) for v in np.median(p[ok], 0)) if ok.sum() > 20 else (250, 215, 200)


def draw_mouth(img, cx, cy, w, h, level, shape='a', erase=True, skin=None):
    """img: PIL RGBA (modified). level 0..1 = how open. cx, cy = where the closed mouth line sits."""
    S = 4
    bw, bh = int(w * 1.7), int(h * 2.0)
    lay = Image.new('RGBA', (bw * S, bh * S), OUTLINE + (0,)); d = ImageDraw.Draw(lay)
    ox, oy = bw * S / 2, bh * S * 0.3                      # mouth line at 30% from the top of the layer
    lw = max(2, int(w * 0.055)) * S
    if erase and skin is not None:                          # cover the clip's own mouth (soft-edged patch, own layer)
        pat = Image.new('RGBA', (bw * S, bh * S), skin + (0,)); pd = ImageDraw.Draw(pat)   # skin-coloured transparent: no dark halo
        ew, eh = w * 0.80 * S, h * 1.05 * S
        pd.ellipse([ox - ew, oy - eh * 0.55, ox + ew, oy + eh * 1.25], fill=skin + (255,))
        al = pat.getchannel('A').resize((bw, bh), Image.LANCZOS).filter(ImageFilter.GaussianBlur(max(1.5, w * 0.05)))
        pat = Image.new('RGBA', (bw, bh), skin + (255,)); pat.putalpha(al)       # solid colour, only alpha soft
        img.alpha_composite(pat, (int(cx - bw / 2), int(cy - bh * 0.3)))
    mw = w * (0.30 + 0.12 * level) * S if shape != 'o' else w * (0.17 + 0.05 * level) * S
    mh = h * (0.05 + 0.85 * level) * S if shape != 'o' else h * (0.25 + 0.55 * level) * S
    if level < 0.12:                                        # closed: small soft smile line
        d.arc([ox - mw, oy - mw * 0.5, ox + mw, oy + mw * 0.35], 20, 160, fill=OUTLINE, width=lw)
    elif shape == 'o':
        box = [ox - mw, oy - mh * 0.15, ox + mw, oy + mh]
        d.ellipse(box, fill=INSIDE, outline=OUTLINE, width=lw)
    else:                                                   # anime 'D' mouth: flat top, round bottom
        box = [ox - mw, oy - mh, ox + mw, oy + mh]
        d.pieslice(box, 0, 180, fill=INSIDE)
        if level > 0.35:                                    # tongue + upper teeth
            d.chord([ox - mw * 0.62, oy + mh * 0.38, ox + mw * 0.62, oy + mh * 1.25], 180, 360, fill=TONGUE)
            d.rectangle([ox - mw * 0.8, oy, ox + mw * 0.8, oy + mh * 0.18], fill=TEETH)
            d.pieslice(box, 0, 180, fill=None, outline=OUTLINE, width=lw)
        d.arc(box, 0, 180, fill=OUTLINE, width=lw)
        d.line([ox - mw, oy, ox + mw, oy], fill=OUTLINE, width=lw)
    lay = lay.resize((bw, bh), Image.LANCZOS)
    img.alpha_composite(lay, (int(cx - bw / 2), int(cy - bh * 0.3)))
