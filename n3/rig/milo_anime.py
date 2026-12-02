"""Rio & Milo EP as a vertical 9:16 'Japanese anime' video (Ye 12/2: like watching anime, full screen).
Every shot = a Wan 2.2 clip (n3/i2v/out/mv_XX.mp4, vertical; made from n3/i2v/in/mv_XX.jpg), full screen, hard cuts.
Anime-style subtitles at the bottom (Japanese with furigana + Burmese), title/hook card at the start, recap card
over a dimmed shot, Follow button at the end. Voices / music / sfx = milo_ep.audio (same EP list).
Fallbacks per shot: landscape clip me_XX.mp4 (blurred fill) -> puppet still.
python3 n3/rig/milo_anime.py [out.mp4] [--preview t1,t2]"""
import asyncio, math, os, re, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import milo_ep as E

W, H, FPS, SR = 1080, 1920, 30, E.SR
I2V = os.path.join(ROOT, 'n3/i2v/out')
TITLE = ('リオとミロ', '第1話', '遅《おく》れちゃった！')
HOOK = 'Milo ဘာလို့ နောက်ကျတာလဲ? 🤔'
CLIP_OF = {23: 22, 19: 11, 20: 11, 21: 11}
MAXF = {16: 18, 5: 26, 7: 36}          # Wan drifted later in these clips (Rio grew glasses)
LIPSYNC = {11: False}
FORCE_PATCH = {16}          # Wan left light pink smeared lips in this clip
ENV = None
SPEED = {16: 0.5}               # play slower (the usable part of clip 16 is short)          # Wan drifted later in these clips (Rio grew glasses): use only the first frames    # outro 'bye' continues the line before; recap plays over shot 11 (both laughing)

CSS = E.CSS + """
.sub{position:absolute;left:30px;right:30px;top:230px;text-align:center}   /* top: never covers the mouths */
.sj{font-family:Round,'Noto Sans CJK JP';color:#fff;line-height:1.5;-webkit-text-stroke:12px #1a1a2e;paint-order:stroke fill}
.sj rt{font-size:.42em;color:#fff;-webkit-text-stroke:6px #1a1a2e}
.sj .hl{color:#ffe14d}
.sm{font-family:My;font-size:46px;color:#fff;line-height:1.6;margin-top:6px;text-shadow:0 0 8px #000,3px 3px 0 #1a1a2e,-2px -2px 0 #1a1a2e,2px -2px 0 #1a1a2e,-2px 2px 0 #1a1a2e}
.title{position:absolute;left:0;right:0;top:300px;text-align:center}
.t1{display:inline-block;font-family:Round;font-size:44px;color:#fff;background:#e0457b;border-radius:30px;padding:6px 30px}
.t2{font-family:Round;font-size:118px;color:#fff;line-height:1.3;-webkit-text-stroke:18px #e0457b;paint-order:stroke fill;margin-top:20px}
.t2 rt{font-size:.3em;-webkit-text-stroke:6px #e0457b}
.t3{display:inline-block;font-family:My;font-size:52px;color:#2b2b3a;background:rgba(255,255,255,.92);border-radius:24px;padding:14px 34px;margin-top:20px}
.card{position:absolute;left:60px;right:60px;top:380px;background:rgba(255,255,255,.95);border-radius:44px;padding:44px 40px;text-align:center}
.card h2{margin:0 0 20px;font-family:Round;font-size:96px;color:#e0457b}
.card .cm{font-family:My;font-size:44px;color:#2b2b3a;margin-bottom:16px}
.card .ri{border-top:3px dashed #f0d0dc;padding:20px 0}.card .ri .j{font-family:Round;font-size:58px;color:#222}.card .ri .j rt{font-size:.45em;color:#999}
.card .ri .j .hl{color:#e0457b}.card .ri .m{font-family:My;font-size:40px;color:#555;margin-top:4px}
"""


def ruby(s):
    s = re.sub(r'([一-龯々]+)《(.+?)》', r'<ruby>\1<rt>\2</rt></ruby>', s)
    return re.sub(r'\[(.+?)\]', r"<span class='hl'>\1</span>", s)


def page(body):
    return "<html><head><meta charset='utf-8'><style>%s</style></head><body>%s</body></html>" % (CSS, body)


def sub_html(e):
    n = len(re.sub(r'《.+?》|[\[\]]', '', e['jp']))
    px = 70 if n <= 13 else max(int(70 * 13 / n), 46)
    return page("<div class='sub'><div class='sj' style='font-size:%dpx'>%s</div><div class='sm'>%s</div></div>" % (px, ruby(e['jp']), e['mm']))


def title_html():
    return page("<div class='title'><div class='t1'>%s ・ %s</div><div class='t2'>%s</div><div class='t3'>%s</div></div>" % (TITLE[0], TITLE[1], ruby(TITLE[2]), HOOK))


def card_html(k):
    rows = ''.join("<div class='ri' style='opacity:%d'><div class='j'>%s</div><div class='m'>%s</div></div>" % (1 if i < k else 0, ruby(j), m)
                   for i, (j, m) in enumerate(E.RECAP[1]))
    return page("<div class='card'><h2>〜ちゃった</h2><div class='cm'>~မိသွားပြီ / ~သွားပြီ (နောင်တ ခံစားချက်)</div>%s</div>" % rows)


def follow_html(z):
    return page(("<div style='position:absolute;left:0;right:0;top:1560px;text-align:center'><span style='display:inline-block;transform:scale(%.3f);"
                 "background:#fe2c55;color:#fff;border-radius:60px;padding:22px 56px;font-family:Round;font-size:58px;box-shadow:0 8px 0 #b81e3d'>"
                 "＋ Follow　Learn with Rio ♡</span></div>") % z)


async def shots(items, tmp):
    from playwright.async_api import async_playwright
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': W, 'height': H})
        f = os.path.join(tmp, 'x.html')
        for key, html in items:
            open(f, 'w', encoding='utf-8').write(html)
            await pg.goto('file://' + f); await pg.evaluate('document.fonts.ready')
            dst = os.path.join(tmp, 'o_%s.png' % key)
            await pg.screenshot(path=dst, omit_background=True)
            out[key] = Image.open(dst).convert('RGBA')
        await b.close()
    return out


# ---------------- clips ----------------
_clip = {}


def decode(path, vf):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    n = len(raw) // (W * H * 3)
    return np.frombuffer(raw, np.uint8)[:n * W * H * 3].reshape(n, H, W, 3)


def clip(i):
    """frames for shot i at 1080x1920: vertical clip (cover) > landscape clip (blurred fill) > None"""
    if i in _clip: return _clip[i]
    _clip.clear()
    v = os.path.join(I2V, 'mvc_%02d.mp4' % i)            # closed-mouth version (we draw the talking mouth)
    if not os.path.exists(v): v = os.path.join(I2V, 'mv_%02d.mp4' % i)
    l = os.path.join(I2V, 'me_%02d.mp4' % i)
    fr = None
    if os.path.exists(v):
        fr = decode(v, 'scale=%d:%d:force_original_aspect_ratio=increase:flags=lanczos,crop=%d:%d,unsharp=5:5:0.6' % (W, H, W, H))
    elif os.path.exists(l):
        fr = decode(l, ("split[a][b];[a]scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,boxblur=30:2,eq=brightness=-0.08[bg];"
                        "[b]scale=%d:-2:flags=lanczos[fg];[bg][fg]overlay=0:(H-h)/2-120") % (W, H, W, H, W))
    _clip[i] = fr
    _track.clear()
    return fr


# ---------------- lip-sync (lipsync.py) ----------------
import lipsync
from milo_chars import mouth_in
import milo_vshots as VSH
_track = {}
CIN = 2 / 3; COUT = 1920 / 832; CX0 = 14       # input 720x1280 -> clip 480x832 (cover, y-10) -> output 1108x1920 (crop x 14)


def mouth_out(ev, base, who):
    """mouth (x, y, w, h) of `who` in output space for the composition of shot `base` (clip frame 0)"""
    shot = ev[base]['shot']
    if shot not in VSH.VS or who not in VSH.VS[shot]: return None
    st = E.state(ev, base, who)
    if st is None: return None
    pose, head, _ = st
    sc, x, b = VSH.VS[shot][who]
    im, anc = E.puppet(who, pose, head, sc)
    mx, my, mw, mh = mouth_in(who, pose, head)
    ix, iy = x - anc[0] + mx * sc, b - anc[1] + my * sc
    return (ix * CIN * COUT - CX0, (iy * CIN - 10) * COUT, mw * sc * CIN * COUT, mh * sc * CIN * COUT)


def offsets(fr, base, who, m):
    key = (base, who)
    if key not in _track:
        t = lipsync.Tracker(fr[0], (m[0], m[1]), (m[2], m[3]))
        _track[key] = [t.track(f) for f in fr]
    return _track[key]


def mouth_level(env, who, fi):
    """3 anime mouth shapes, changed every 2 frames: 0 closed, .45 half, .9 open"""
    f2 = fi - fi % 2
    lv = max(env[who][f2:f2 + 2]) if f2 < len(env[who]) else 0
    return 0 if lv < .15 else (.45 if lv < .5 else .9), ('o' if (f2 // 2) % 5 == 3 else 'a')


def still(ev, i):
    from PIL import Image as I
    p = os.path.join(ROOT, 'n3/i2v/in/mv_%02d.jpg' % i)
    if os.path.exists(p): return np.asarray(I.open(p).convert('RGB').resize((W, H), I.LANCZOS))[None]
    return np.zeros((1, H, W, 3), np.uint8)


def frame(ev, fi, ov):
    t = fi / FPS
    idx = max([i for i, e in enumerate(ev) if e['st'] <= t + 1e-9] or [0])
    e = ev[idx]; lt = t - e['st']
    base = CLIP_OF.get(idx, idx)
    fr = clip(base)
    if fr is None: fr = still(ev, base)
    off = e['st'] - ev[base]['st'] if base != idx else 0
    n = min(len(fr), MAXF.get(base, 999)); k = int((lt + off) * 16 * SPEED.get(base, 1))
    if n > 1:
        k %= (2 * n - 2); k = k if k < n else 2 * n - 2 - k
    kk = max(0, min(n - 1, k))
    im = Image.fromarray(fr[kk]).convert('RGBA')
    who = e.get('who')
    if who and 'x' in e and e['shot'] not in ('recap', 'run') and LIPSYNC.get(base, True):
        for c in (E.R, E.M):                     # speaker: mouth follows the voice; listener: mouth kept closed
            m = mouth_out(ev, base, c)
            if m is None or len(fr) < 2: continue
            dx, dy = offsets(fr, base, c, m)[kk]
            X, Y = m[0] + dx, m[1] + dy
            lv, shp = mouth_level(ENV, c, fi) if c == who else (0, 'a')
            lipsync.draw_mouth(im, X, Y, m[2], m[3], lv, shp, True, lipsync.skin_colour(fr[kk], X, Y, m[2], m[3]), base in FORCE_PATCH)
    if e.get('shake') and lt < .5:
        dx = int(14 * math.sin(lt * 60) * (1 - lt / .5)); im = im.transform(im.size, Image.AFFINE, (1, 0, -dx, 0, 1, 0))
    if e['shot'] == 'recap':
        im.alpha_composite(Image.new('RGBA', (W, H), (20, 10, 30, 110)))
        im.alpha_composite(ov['card%d' % e['rows']])
    if t < 2.6:                                   # title + hook over the first shot
        a = min(1, t / .25) * min(1, (2.6 - t) / .3)
        tt = ov['title']
        im.alpha_composite(Image.fromarray((np.asarray(tt) * np.array([1, 1, 1, a])).astype(np.uint8)))
    if e.get('follow'):
        im.alpha_composite(ov['follow%d' % (fi % 6)])
    if e.get('jp') and lt <= e['d']:
        im.alpha_composite(ov['sub%d' % idx])
    if e['shot'] == 'recap' and e['rows'] == 1 and lt < 0.3:      # small flash into the recap (eyecatch)
        im.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(200 * (1 - lt / .3)))))
    return im.convert('RGB')


def main(out, preview=None):
    global ENV
    ev, total = E.plan()
    env, y = E.audio(ev, total); ENV = env
    tmp = tempfile.mkdtemp()
    items = [('title', title_html())] + [('card%d' % k, card_html(k)) for k in range(4)]
    items += [('sub%d' % i, sub_html(e)) for i, e in enumerate(ev) if e.get('jp')]
    items += [('follow%d' % k, follow_html(1 + .06 * abs(math.sin(k / 6 * math.pi)))) for k in range(6)]
    ov = asyncio.run(shots(items, tmp))
    if preview:
        for t in preview:
            frame(ev, int(t * FPS), ov).save(os.path.join(tmp, 'pv_%05.1f.jpg' % t), quality=90)
        print('preview', tmp, 'total %.1fs' % total); return tmp
    wv = os.path.join(tmp, 'a.wav')
    with wave.open(wv, 'wb') as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    part = out[:-4] + '.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-i', wv, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                          '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', '-c:a', 'aac', '-shortest', '-movflags', '+faststart', part], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        p.stdin.write(frame(ev, fi, ov).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(part, out)
    print(out, '%.1fs' % total)


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = args[0] if args else os.path.join(ROOT, 'n3/puppet/out/milo_anime_ep1.mp4')
    pv = [float(v) for v in sys.argv[sys.argv.index('--preview') + 1].split(',')] if '--preview' in sys.argv else None
    main(out, pv)
