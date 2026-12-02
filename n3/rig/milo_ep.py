"""Rio & Milo episode in the SAME LOOK as the running puppet episodes (n3/puppet/ep.py, e.g. puppet_ep12):
black page, hook on top with the pink chip, 16:9 scene band at y=560 (close-ups 'rio'/'milo', 'two' shot, 'run'),
Burmese + Japanese subtitles under it (green pill highlight, yellow furigana), music bed ducked under the voices,
recap card, Follow button outro. Characters = image puppets (milo_chars.py) instead of the SVG puppets.
python3 n3/rig/milo_ep.py [out.mp4] [--preview t1,t2]"""
import asyncio, json, math, os, re, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from milo_chars import rio, milo

W, H, FPS, SR = 1080, 1920, 30, 24000
BT, BH = 560, 608
VO = os.path.join(ROOT, 'n3/gv/out')
FONTS = os.path.join(ROOT, 'fonts')
A = os.path.join(ROOT, 'n3/cartoon/assets')
MUSIC = os.path.join(ROOT, 'n3/snd/out/bgm_wholesome.mp3')
BG = 'pp_bg_street_autumn.png'
HOOK = 'ရထားမှားစီးမိလို့<br>Yokohama အထိ ရောက်သွားတယ်?! 😱'
CHIP = 'Rio &amp; Milo'
R, M = 'rio', 'milo'
TALK = {R: ['a_small', 'a_big', 'o', 'a_small'], M: ['a', 'o', 'a', 'a']}
# per shot: scale of each puppet image and where its neck anchor goes (x, y of the body's bottom edge)
SHOT = {'two': {M: (0.66, 330, BH + 40), R: (0.66 * 0.8, 760, BH + 40)},
        'rio': {R: (1.25 * 0.8, 540, BH + 330)},
        'milo': {M: (1.25, 540, BH + 330)}}

EP = [
    dict(shot='rio', who=R, v='ml_01', jp='ミロ、おそいなあ……。', mm='Milo နောက်ကျလိုက်တာ…', c={R: (11, 'worried', 0)}),
    dict(shot='run', dur=2.4),
    dict(shot='two', who=M, v='ml_02b', jp='ごめーん！ [遅《おく》れちゃった]！', mm='ဆောရီး! နောက်ကျသွားပြီ!', c={M: (10, 'worried', 0), R: (1, 'surprise', 0)}),
    dict(shot='rio', who=R, v='ml_03', jp='大丈夫《だいじょうぶ》。また寝坊《ねぼう》？', mm='ရပါတယ်။ ထပ်ပြီး အိပ်ရာထ နောက်ကျတာလား?', c={R: (5, 'smile', 1)}),
    dict(shot='milo', who=M, v='ml_04', jp='ううん……電車《でんしゃ》、[間違《まちが》えちゃった]……。', mm='ဟင့်အင်း… ရထား မှားစီးမိသွားတယ်…', c={M: (9, 'embarrassed', 0)}),
    dict(shot='rio', who=R, v='ml_05', jp='えっ、どこまで[行《い》っちゃった]の？', mm='ဟင်၊ ဘယ်အထိ ရောက်သွားတာလဲ?', c={R: (3, 'surprise', 0)}),
    dict(shot='milo', who=M, v='ml_06', jp='……横浜《よこはま》。', mm='…Yokohama။', c={M: (1, 'worried', 0)}),
    dict(shot='rio', who=R, v='ml_07', jp='遠《とお》っ！', mm='ဝေးလိုက်တာ!', c={R: (1, 'surprise', 0)}, shake=1, sfx='don'),
    dict(shot='milo', who=M, v='ml_08', jp='だから、走《はし》ってきた！', mm='အဲ့ဒါကြောင့် ပြေးလာခဲ့တာ!', c={M: (5, 'happy', 0)}),
    dict(shot='two', who=R, v='ml_09', jp='横浜《よこはま》から！？', mm='Yokohama ကနေလား!?', c={R: (3, 'surprise', 0), M: (5, 'happy', 0)}, shake=1),
    dict(shot='milo', who=M, v='ml_10b', jp='うそうそ。駅《えき》からだよ〜。', mm='နောက်တာပါ။ ဘူတာကနေ ပြေးလာတာပါ~ 😆', c={M: (7, 'laugh', 0)}),
    dict(shot='two', who=R, v='ml_11', jp='もう〜、[びっくりしちゃった]！', mm='တော်ပါတော့~ လန့်သွားတာပဲ!', c={R: (9, 'laugh', 0), M: (1, 'laugh', 0)}),
    dict(shot='rio', who=R, v='ml_18', jp='じゃあ、なんで遅《おく》れたの？', mm='ဒါဆို ဘာလို့ နောက်ကျတာလဲ?', c={R: (12, 'think', 0)}),
    dict(shot='milo', who=M, v='ml_19', jp='……実《じつ》は、[寝坊《ねぼう》しちゃった]。', mm='…တကယ်တော့ အိပ်ရာထ နောက်ကျသွားတာ။', c={M: (12, 'embarrassed', 0)}),
    dict(shot='two', who=R, v='ml_20', jp='やっぱり！', mm='ထင်သားပဲ!', c={R: (4, 'laugh', 0), M: (12, 'embarrassed', 0)}),
    dict(shot='milo', who=M, v='ml_21', jp='ごめんね！ お詫《わ》びに、ジュースおごるよ！', mm='ဆောရီးနော်! တောင်းပန်တဲ့အနေနဲ့ ဖျော်ရည် တိုက်မယ်!', c={M: (10, 'happy', 0)}),
    dict(shot='rio', who=R, v='ml_22', jp='やった！ ……あれ？ 財布《さいふ》、家《いえ》に[忘《わす》れちゃった]……。', mm='ဟေး! …ဟင်? ပိုက်ဆံအိတ် အိမ်မှာ မေ့ကျန်ခဲ့တယ်…', c={R: (1, 'worried', 0)}, sfx='don', sfxat=1.6),
    dict(shot='two', who=M, v='ml_23', jp='リオも「ちゃった」じゃん！', mm='Rio လည်း "ちゃった" ဖြစ်နေပြီပဲ! 😂', c={M: (8, 'laugh', 0), R: (9, 'worried', 0)}, post=0.4),
    dict(shot='milo', who=M, v='ml_14', jp='「〜ちゃった」は、「しまった！」っていう気持《きも》ちだよ。', mm='「〜ちゃった」ဆိုတာ "သွားပါပြီ!" ဆိုတဲ့ နောင်တ ခံစားချက်ပါ', c={M: (4, 'smile', 1)}),
    dict(shot='recap', who=R, v='ml_15', rows=1, c={}),
    dict(shot='recap', who=M, v='ml_16', rows=2, c={}),
    dict(shot='recap', who=R, v='ml_17b', rows=3, c={}, post=0.8),
    dict(shot='two', who=R, v='ml_12', jp='リオとミロをフォローしてね！', mm='Learn with Rio ♡ ကို Follow လုပ်ထားနော်!', c={R: (2, 'laugh', 0), M: (2, 'happy', 0)}, follow=1),
    dict(shot='two', who=M, v='ml_13', jp='バイバーイ！', mm='တာ့တာ! 👋', c={M: (2, 'laugh', 0), R: (2, 'laugh', 0)}, follow=1, post=1.2),
]
RECAP = ('[〜ちゃった] = ~မိသွားပြီ / ~သွားပြီ',
         [('宿題《しゅくだい》、[忘《わす》れちゃった]。', 'အိမ်စာ မေ့သွားတယ်။'),
          ('ケーキ、全部《ぜんぶ》[食《た》べちゃった]。', 'ကိတ်မုန့် အကုန် စားမိသွားတယ်။'),
          ('授業中《じゅぎょうちゅう》、[寝《ね》ちゃった]……。', 'အတန်းထဲမှာ အိပ်ပျော်သွားတယ်…')])


# ---------------- audio ----------------
def load_wav(name):
    w = wave.open(os.path.join(VO, name + '.wav'))
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    nz = np.where(np.abs(x) > 0.01)[0]
    if len(nz): x = x[max(0, nz[0] - 600): nz[-1] + 1200]
    return x


def plan():
    t = 0.2; ev = []
    for L in EP:
        e = dict(L)
        if 'v' in L:
            e['x'] = load_wav(L['v']); e['d'] = len(e['x']) / SR + 0.45
        else:
            e['d'] = L['dur']
        e['d'] += L.get('post', 0)
        e['st'] = t; t += e['d']; ev.append(e)
    return ev, t + 0.2


def sfx(kind):
    n = int(SR * 1.6); t = np.arange(n) / SR
    if kind == 'don':
        return (np.sin(2 * np.pi * 55 * t) * np.exp(-t * 5) * .8 + np.sin(2 * np.pi * np.cumsum(520 * np.exp(-t * 2.2)) / SR) * np.exp(-t * 3) * .25).astype(np.float32)
    if kind == 'whoosh':
        nz = np.random.default_rng(1).standard_normal(int(.45 * SR)).astype(np.float32)
        return (np.convolve(nz, np.ones(40) / 40, 'same') * np.hanning(len(nz)) * .35).astype(np.float32)
    return np.zeros(1, np.float32)


def audio(ev, total):
    n = int(total * FPS) + 2; env = {R: np.zeros(n), M: np.zeros(n)}
    y = np.zeros(int(total * SR) + SR, np.float32); vm = np.zeros_like(y)
    hop = SR // FPS
    for e in ev:
        if 'x' in e:
            x = e['x']; s = int((e['st'] + .15) * SR); m = min(len(x), len(y) - s)
            y[s:s + m] += x[:m]; vm[s:s + m] = 1
            r = np.array([np.sqrt(np.mean(x[k:k + hop] ** 2)) for k in range(0, len(x), hop)]); r /= r.max() + 1e-6
            a = int((e['st'] + .15) * FPS); env[e['who']][a:a + len(r)] = r[:n - a]
        if e.get('sfx'):
            z = sfx(e['sfx']); s = int((e['st'] + e.get('sfxat', 0)) * SR); m = min(len(z), len(y) - s); y[s:s + m] += z[:m]
        if e['shot'] == 'run':
            for k in range(4):
                z = sfx('whoosh') * .5; s = int((e['st'] + k * .45) * SR); m = min(len(z), len(y) - s); y[s:s + m] += z[:m]
    if os.path.exists(MUSIC):           # music bed, ducked under voices (same as ep.py)
        mus = subprocess.run(['ffmpeg', '-v', 'error', '-i', MUSIC, '-t', '%.2f' % total, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
        mus = np.frombuffer(mus, np.float32).copy()[:len(y)]
        duck = 1 - .55 * np.convolve(vm[:len(mus)], np.ones(SR // 4) / (SR // 4), 'same')
        fade = np.minimum(1, np.arange(len(mus)) / SR) * np.minimum(1, (len(mus) - np.arange(len(mus))) / (1.5 * SR))
        y[:len(mus)] += mus * .09 * duck * fade
    return env, y


# ---------------- HTML overlays (same CSS as ep.py) ----------------
def ruby(s):
    s = re.sub(r'([一-龯々]+)《(.+?)》', r'<ruby>\1<rt>\2</rt></ruby>', s)
    return re.sub(r'\[(.+?)\]', r"<span class='pill'>\1</span>", s)


CSS = """@font-face{font-family:Round;src:url('file://%(F)s/MPLUSRounded1c-Bold.ttf'),local('Noto Sans CJK JP Bold')}
@font-face{font-family:My;src:url('file://%(F)s/NotoSansMyanmar.ttf')}
body{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden;font-family:Round,'Noto Sans CJK JP'}
.hook{position:absolute;top:190px;left:40px;right:40px;text-align:center;font-family:My,Round;color:#fff;font-size:46px;line-height:1.5}
.ep{display:inline-block;background:#e0607e;color:#fff;border-radius:14px;padding:2px 18px;font-family:Round;font-size:34px;margin-bottom:10px}
.ej{position:absolute;left:70px;right:90px;top:1218px;text-align:center}
.m2{font-family:My;font-size:42px;color:#fff;line-height:1.6;text-shadow:0 0 6px #000,2px 2px 0 #000}
.j2{font-family:Round,My;color:#fff;line-height:1.45;margin-top:18px;-webkit-text-stroke:10px #000;paint-order:stroke fill}
.j2 rt{font-size:.45em;color:#ffe08a;-webkit-text-stroke:5px #000}
.pill{background:#3fbf7f;border-radius:14px;padding:0 10px;white-space:nowrap}
.recap{position:absolute;left:50px;right:50px;top:440px;background:#fff;border-radius:40px;padding:40px 46px}
.recap h2{margin:0 0 26px;font-family:My,Round;font-size:50px;color:#2a9d5f}
.recap h2 .pill{color:#fff}
.ri{border-bottom:2px dashed #e5e5e5;padding:16px 0}.ri .j{font-family:Round;font-size:48px;color:#222}.ri .j rt{font-size:.5em;color:#888}
.ri .j .pill{color:#fff}.ri .m{font-family:My;font-size:34px;color:#555;margin-top:4px}
""" % {'F': FONTS}


def page(body):
    return "<html><head><meta charset='utf-8'><style>%s</style></head><body>%s</body></html>" % (CSS, body)


def hook_html():
    return page("<div class='hook'><div class='ep'>%s</div><br>%s</div>" % (CHIP, HOOK))


def sub_html(e):
    n = len(re.sub(r'《.+?》|[\[\]]', '', e['jp']))
    px = 66 if n <= 15 else max(int(66 * 15 / n), 42)
    return page("<div class='ej'><div class='m2'>%s</div><div class='j2' style='font-size:%dpx'>%s</div></div>" % (e['mm'], px, ruby(e['jp'])))


def recap_html(k):
    rows = ''.join("<div class='ri' style='opacity:%d'><div class='j'>%s</div><div class='m'>%s</div></div>" % (1 if i < k else 0, ruby(j), m)
                   for i, (j, m) in enumerate(RECAP[1]))
    return page("<div class='recap'><h2>%s</h2>%s</div>" % (ruby(RECAP[0]), rows))


def follow_html(z):
    return page(("<div style='position:absolute;left:0;right:0;top:1470px;text-align:center'><span style='display:inline-block;transform:scale(%.3f);"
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


# ---------------- band (scene) ----------------
_pc = {}


def puppet(who, pose, head, s):
    k = (who, pose, head, round(s, 3))
    if k not in _pc:
        im, anc = (rio if who == R else milo)(pose, head)
        _pc[k] = (im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS), (anc[0] * s, anc[1] * s))
    return _pc[k]


def backgrounds():
    im = Image.open(os.path.join(A, BG)).convert('RGB').resize((W, BH), Image.LANCZOS)
    two = im.filter(ImageFilter.GaussianBlur(3))
    cu = im.crop((180, 60, 900, 465)).resize((W, BH), Image.LANCZOS).filter(ImageFilter.GaussianBlur(8))
    return {'raw': im, 'two': two, 'cu': cu}


RUNF = None


def run_frames():
    global RUNF
    if RUNF is None:
        d = os.path.join(HERE, 'girl/arms/run_frames'); anc = json.load(open(os.path.join(d, 'anchor.json'))); s = 0.42
        RUNF = []
        for k in range(8):
            im = Image.open(os.path.join(d, 'f%d.png' % k)).convert('RGBA')
            RUNF.append((im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS), (anc[k][0] * s, anc[k][1] * s)))
    return RUNF


def state(ev, idx, who):
    for e in reversed(ev[:idx + 1]):
        if who in e.get('c', {}): return e['c'][who]
    return None


I2V = os.path.join(ROOT, 'n3/i2v/out')
CLIP_OF = {23: (22, None)}         # outro: 'bye' continues the clip of the line before it
_clip = {}


def clip_frames(name):
    """Wan 2.2 clip -> list of 1080x608 RGB frames (cover-crop); only the current clip is kept in memory"""
    if name not in _clip:
        _clip.clear()
        path = os.path.join(I2V, name)
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', 'scale=1080:-2:flags=lanczos,crop=1080:608', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                             capture_output=True).stdout
        n = len(raw) // (1080 * 608 * 3)
        fr = np.frombuffer(raw, np.uint8)[:n * 1080 * 608 * 3].reshape(n, 608, 1080, 3)
        _clip[name] = fr
    return _clip[name]


def clip_for(ev, idx):
    base, _ = CLIP_OF.get(idx, (idx, None))
    name = 'me_%02d.mp4' % base
    if os.path.exists(os.path.join(I2V, name)) and not os.environ.get('NO_I2V'):
        return name, ev[idx]['st'] - ev[base]['st']
    return None, 0


def band(ev, idx, t, fi, env, bgs):
    e = ev[idx]; lt = t - e['st']; shot = e['shot']
    cname, off = clip_for(ev, idx) if shot not in ('recap', 'run') else (None, 0)
    if cname:
        fr = clip_frames(cname); n = len(fr); k = int((lt + off) * 16)
        if n > 1:
            k = k % (2 * n - 2); k = k if k < n else 2 * n - 2 - k      # ping-pong when the line is longer than the clip
        im = Image.fromarray(fr[max(0, min(n - 1, k))]).convert('RGBA')
        if e.get('shake') and lt < .5:
            dx = int(10 * math.sin(lt * 60) * (1 - lt / .5)); im = im.transform(im.size, Image.AFFINE, (1, 0, -dx, 0, 1, 0))
        return im
    if shot == 'recap':
        prev = max(i for i in range(idx) if ev[i]['shot'] != 'recap'); shot = 'two'; e2 = ev[prev]
    else:
        e2 = e
    zoom = 1 + .025 * lt
    if shot == 'run':
        b = bgs['raw'].copy().convert('RGBA')
        fr = run_frames(); k = int(lt * 12) % 8; im, a = fr[k]
        p = min(1, lt / (e['d'] * 0.85)); p = 1 - (1 - p) ** 1.6
        x = -220 + p * (W * 0.5 + 220)
        b.alpha_composite(im, (int(x - a[0]), int(BH - 40 - a[1])))
        return b
    b = bgs['two' if shot == 'two' else 'cu'].copy().convert('RGBA')
    for who, (s, x, base) in SHOT[shot].items():
        st = state(ev, idx, who)
        if st is None: continue
        pose, head, talk = st
        lv = env[who][min(fi, len(env[who]) - 1)] if e.get('who') == who else 0
        if talk and lv > 0.12: head = TALK[who][(fi // 3) % 4] if lv > 0.3 else TALK[who][0]
        im, anc = puppet(who, pose, head, s)
        dy = 3 * math.sin(2 * math.pi * (t / 3.1 + (0.4 if who == R else 0))) - 9 * lv
        dx = 0
        if e.get('shake') and e.get('who') == who and lt < .5: dx = 10 * math.sin(lt * 60) * (1 - lt / .5)
        if who in e2.get('c', {}) and lt < .14:
            kk = 1 + .03 * (1 - lt / .14); im = im.resize((int(im.width * kk), int(im.height * kk))); anc = (anc[0] * kk, anc[1] * kk)
        b.alpha_composite(im, (int(x - anc[0] + dx), int(base - anc[1] + dy)))
    if zoom > 1.001:
        w2, h2 = int(W / zoom), int(BH / zoom)
        b = b.crop(((W - w2) // 2, (BH - h2) // 2, (W - w2) // 2 + w2, (BH - h2) // 2 + h2)).resize((W, BH), Image.BILINEAR)
    return b


def frame(ev, fi, env, bgs, ov):
    t = fi / FPS
    idx = max(i for i, e in enumerate(ev) if e['st'] <= t + 1e-9) if t >= ev[0]['st'] else 0
    e = ev[idx]; lt = t - e['st']
    can = Image.new('RGBA', (W, H), (17, 17, 17, 255))
    if e['shot'] != 'recap':                 # like ep.py: the recap card stands alone on the black page
        can.alpha_composite(band(ev, idx, t, fi, env, bgs), (0, BT))
    can.alpha_composite(ov['hook'])
    if e['shot'] == 'recap':
        can.alpha_composite(ov['recap%d' % e['rows']])
    if e.get('follow'):
        can.alpha_composite(ov['follow%d' % (fi % 6)])
    elif e.get('jp') and lt <= e['d']:
        can.alpha_composite(ov['sub%d' % idx])
    return can.convert('RGB')


def main(out, preview=None):
    ev, total = plan()
    env, y = audio(ev, total)
    tmp = tempfile.mkdtemp()
    items = [('hook', hook_html())] + [('recap%d' % k, recap_html(k)) for k in range(4)]
    items += [('sub%d' % i, sub_html(e)) for i, e in enumerate(ev) if e.get('jp')]
    items += [('follow%d' % k, follow_html(1 + .06 * abs(math.sin(k / 6 * math.pi)))) for k in range(6)]
    ov = asyncio.run(shots(items, tmp))
    bgs = backgrounds()
    if preview:
        for t in preview:
            frame(ev, int(t * FPS), env, bgs, ov).save(os.path.join(tmp, 'pv_%05.1f.jpg' % t), quality=90)
        print('preview', tmp, 'total %.1fs' % total); return tmp
    wv = os.path.join(tmp, 'a.wav')
    with wave.open(wv, 'wb') as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    part = out[:-4] + '.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-i', wv, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                          '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', '-c:a', 'aac', '-shortest', '-movflags', '+faststart', part], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        p.stdin.write(frame(ev, fi, env, bgs, ov).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(part, out)
    print(out, '%.1fs' % total)


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = args[0] if args else os.path.join(ROOT, 'n3/puppet/out/milo_ep1.mp4')
    pv = [float(v) for v in sys.argv[sys.argv.index('--preview') + 1].split(',')] if '--preview' in sys.argv else None
    main(out, pv)
