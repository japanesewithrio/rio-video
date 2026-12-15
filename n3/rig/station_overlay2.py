"""Text layer for the code-drawn Rio & Milo episodes, in the rio-story-02 look (Ye 12/15):
bottom subtitles over a dark band (name colour, Japanese, kana line, Burmese in yellow), a name tag above the
speaker's head (positions come from the renderer: <timeline>_tags.json), thought bubbles, a white hook card with
a green border, "30分後…" card, recap card 今日のポイント + comment question, Follow button.
Input : base mp4 (picture + sound, no text) + timeline json (+ _tags.json). Output: mp4."""
import asyncio, json, os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import milo_anime as MA
W, H, FPS = 1080, 1920, 30
NAMECOL = {'rio': '#8CBEFF', 'milo': '#FFAA80'}
NAME = {'rio': 'リオ', 'milo': 'ミロ'}
CSS = MA.CSS + """
body{margin:0}
.band{position:absolute;left:0;right:0;bottom:0;padding:170px 40px 80px;text-align:center;
      background:linear-gradient(to bottom,rgba(12,10,20,0) 0,rgba(12,10,20,.63) 170px,rgba(12,10,20,.63) 100%)}
.jp{font-family:Round,'Noto Sans CJK JP';font-size:58px;color:#fff;line-height:1.28;-webkit-text-stroke:8px #141018;paint-order:stroke fill}
.jp .hl{color:#ffe14d}
.kn{font-family:Round,'Noto Sans CJK JP';font-size:30px;color:#e1dce6;margin-top:6px;-webkit-text-stroke:5px #141018;paint-order:stroke fill}
.mm{font-family:My;font-size:44px;color:#ffecaa;line-height:1.5;margin-top:12px;-webkit-text-stroke:7px #141018;paint-order:stroke fill}
.tag{display:inline-block;font-family:Round;font-size:40px;padding:6px 26px 10px;border-radius:40px;background:rgba(28,22,40,.9);border:4px solid}
.hook{position:absolute;left:0;right:0;top:250px;text-align:center}
.hook div.c{display:inline-block;background:rgba(255,250,240,.95);border:8px solid #3C9664;border-radius:40px;padding:34px 50px;box-shadow:0 8px 0 rgba(0,0,0,.25)}
.hook .l1{font-family:My,Round;font-size:58px;color:#3C9664;line-height:1.6}
.hook .l2{font-family:My,Round;font-size:58px;color:#2A222C;line-height:1.6}
.bub{display:inline-block;background:#fff;border:6px solid #322838;border-radius:60px;padding:16px 40px;font-family:Round,'Noto Color Emoji';font-size:90px;line-height:1.1}
.rc{position:absolute;left:0;right:0;top:170px;text-align:center}
.rc h1{margin:0;font-family:Round;font-size:72px;color:#3C9664}
.rc .s{font-family:My;font-size:38px;color:#6E5A78;margin-top:10px}
.row{margin:26px 70px 0;background:#fff;border-radius:36px;box-shadow:0 8px 0 rgba(0,0,0,.08);padding:26px 20px}
.row .j{font-family:Round;font-size:62px;color:#2A222C}.row .j .hl{color:#2E9A64}.row .j rt{font-size:.4em;color:#999}
.row .m{font-family:My;font-size:38px;color:#6E5A78;margin-top:4px}
.cm{position:absolute;left:0;right:0;top:1150px;text-align:center}
.cm .a{font-family:My;font-size:48px;color:#2A222C}.cm .b{font-family:My,Round;font-size:44px;color:#E25A78;margin-top:6px}
.brand{position:absolute;left:56px;top:70px;font-family:Round;font-size:30px;color:#6E5A78}
"""


def page(body): return "<html><head><meta charset='utf-8'><style>%s</style></head><body>%s</body></html>" % (CSS, body)
def ruby(s): return MA.ruby(s)
def kana(s): return re.sub(r'([一-龯々0-9]+)《(.+?)》', r'\2', s).replace('[', '').replace(']', '')
def plain(s): return re.sub(r'《.+?》', '', s).replace('[', "<span class='hl'>").replace(']', '</span>')


def sub_html(e):
    jp = e['jp']; kn = kana(jp) if '《' in jp else ''
    return page("<div class='band'><div class='jp'>%s</div>%s<div class='mm'>%s</div></div>" % (plain(jp), "<div class='kn'>%s</div>" % kn if kn else '', e['mm']))


def main(base, tl, out):
    T = json.load(open(tl, encoding='utf-8')); ev, dur = T['ev'], T['dur']
    tags = json.load(open(tl.replace('.json', '_tags.json')))
    items = [('hook', page("<div class='hook'><div class='c'><div class='l1'>%s</div><div class='l2'>%s</div></div></div>" % tuple(T['hook']))),
             ('later', page("<div style='position:absolute;left:0;right:0;top:760px;text-align:center'><div class='t2' style='font-size:120px'>%s</div><div class='t3'>%s</div></div>" % (ruby(T['later'][0]), T['later'][1])))]
    for who in NAME:
        items.append(('tag_' + who, page("<div style='position:absolute;left:0;top:0'><span class='tag' style='color:%s;border-color:%s'>%s</span></div>" % (NAMECOL[who], NAMECOL[who], NAME[who]))))
    rows = T['card'][2]
    for k in range(len(rows) + 1):
        body = "<div class='brand'>Learn with Rio ♡</div><div class='rc'><h1>%s</h1><div class='s'>%s</div>%s</div>" % (
            T['card'][0], T['card'][1], ''.join("<div class='row' style='opacity:%d'><div class='j'>%s</div><div class='m'>%s</div></div>" % (1 if i < k else 0, ruby(j), m) for i, (j, m) in enumerate(rows)))
        items.append(('card%d' % k, page(body)))
    items.append(('comment', page("<div class='cm'><div class='a'>%s</div><div class='b'>%s</div></div>" % tuple(T['comment']))))
    for i in range(8):
        z = 1 + 0.06 * np.sin(i / 8 * 2 * np.pi)
        items.append(('follow%d' % i, page("<div style='position:absolute;left:0;right:0;top:1265px;text-align:center'><span style='display:inline-block;transform:scale(%.3f);background:#fe2c55;color:#fff;border-radius:60px;padding:18px 50px;font-family:Round;font-size:50px;box-shadow:0 8px 0 #b81e3d'>＋ Follow　Learn with Rio ♡</span></div>" % z)))
    for i, e in enumerate(ev):
        if e.get('jp') and not e.get('outro'): items.append(('sub%d' % i, sub_html(e)))
        if e.get('bubble'): items.append(('bub%d' % i, page("<div style='position:absolute;left:0;top:0'><span class='bub'>%s</span></div>" % e['bubble'][0])))
    tmp = tempfile.mkdtemp()
    ov = asyncio.run(MA.shots(items, tmp))
    small = {}
    for k, im in ov.items():                         # tags / bubbles: crop to their content box
        if k.startswith(('tag_', 'bub')):
            bb = im.getbbox(); small[k] = np.asarray(im.crop(bb), np.float32)
    ov = {k: np.asarray(v, np.float32) for k, v in ov.items() if k not in small}

    def layers(n):
        t = n / FPS; L = []
        for i, e in enumerate(ev):
            nxt = ev[i + 1]['st'] if i + 1 < len(ev) else dur
            if not (e['st'] <= t < nxt): continue
            if e.get('hook'): L.append(('hook', 0, 0, min(1, (t - 0.2) / 0.3, (nxt - t) / 0.25)))
            if e.get('later'): L.append(('later', 0, 0, max(0, min(1, (t - e['st'] - 0.3) / 0.3, (nxt - t - 0.2) / 0.3))))
            if e.get('recap') or e.get('outro'):
                k = len(rows) if e.get('outro') else min(len(rows), sum(t >= e['vs'] + e['vd'] * f for f in (0.0, 0.33, 0.66)))
                L.append(('card%d' % k, 0, 0, 1))
                if e.get('outro') or t > e['vs'] + e['vd'] + 0.3: L.append(('comment', 0, 0, 1))
                if e.get('outro'): L.append(('follow%d' % (n // 2 % 8), 0, 0, 1))
            if e.get('jp') and not e.get('outro') and t >= e['vs'] - 0.1:
                a = min(1, (t - e['vs'] + 0.1) / 0.2, (nxt - t) / 0.2)
                L.append(('sub%d' % i, 0, 0, a))
                p = tags[min(n, len(tags) - 1)].get(e['who']) if e.get('who') else None
                if p:
                    tg = small['tag_' + e['who']]; th, tw = tg.shape[:2]
                    x = int(min(max(p[0] - tw / 2, 24), W - tw - 24)); y = int(max(p[1] - th - 26, 110))
                    if y < 1200: L.append(('tag_' + e['who'], x, y, a))
            if e.get('bubble'):
                txt, bx, by, t0 = e['bubble']; a = max(0, min(1, (t - e['st'] - t0) / 0.2))
                if a > 0:
                    b = small['bub%d' % i]; L.append(('bub%d' % i, int(bx - b.shape[1] / 2), int(by - b.shape[0] / 2 + (1 - a) * 20), a))
        return L

    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', base, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                            '-i', base, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                            '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', out], stdin=subprocess.PIPE)
    n = 0
    while True:
        raw = dec.stdout.read(W * H * 3)
        if len(raw) < W * H * 3: break
        f = np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32)
        for k, x, y, a in layers(n):
            o = ov[k] if k in ov else small[k]
            h, w = o.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
            if x1 <= x0 or y1 <= y0: continue
            oo = o[y0 - y:y1 - y, x0 - x:x1 - x]; al = oo[..., 3:4] / 255 * a
            f[y0:y1, x0:x1] = f[y0:y1, x0:x1] * (1 - al) + oo[..., :3] * al
        enc.stdin.write(f.clip(0, 255).astype(np.uint8).tobytes()); n += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    print('frames', n, '->', out)


if __name__ == '__main__':
    main(*sys.argv[1:4])
