"""Rio & Milo short story video (image puppets: Rio = exp2 heads + poses/, Milo = girl/exp + girl/poses + run frames).
python3 n3/rig/milo_story.py [out.mp4] [--preview t1,t2,...]
Needs: pillow, numpy, playwright (chromium) for the text panels; fonts/ (MPLUSRounded1c-Bold, NotoSansMyanmar) if present.
Voices: n3/gv/out/ml_XX.wav (Gemini TTS via lines.json / gvl workflow)."""
import asyncio, json, math, os, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from milo_chars import rio, milo

W, H, FPS, SR = 1080, 1920, 30, 24000
VO = os.path.join(ROOT, 'n3/gv/out')
FONTS = os.path.join(ROOT, 'fonts')
SCENE_Y, SCENE_H = 330, 1080          # scene square
PANEL_Y = SCENE_Y + SCENE_H            # subtitle panel below
BG = os.path.join(ROOT, 'n3/cartoon/assets/pp_bg_street_autumn.png')
TITLE = ('遅《おく》れちゃった！', '「〜ちゃった」 ကို သုံးတတ်ပြီလား?')
HOOK = 'ဂျပန်လို<br>"မတော်တဆ ~သွားပြီ" ကို<br>ဘယ်လိုပြောလဲ? 🤔'
R, M = 'rio', 'milo'
MS, RS = 1.12, 1.12 * 0.80            # puppet scales (Rio has a bigger chibi head, so a bit smaller)

# who, wav, jp, mm, {char: (pose, head, talk)} ; talk = swap mouths while speaking
LINES = [
    dict(shot='rio', who=R, v='ml_01', jp='ミロ、おそいなあ……。', mm='Milo နောက်ကျလိုက်တာ…', c={R: (11, 'worried', 0)}),
    dict(shot='run', dur=2.4, mm='', jp=''),
    dict(shot='two', who=M, v='ml_02', jp='ごめーん！ [遅《おく》れちゃった]！', mm='ဆောရီး! နောက်ကျသွားပြီ!', c={M: (10, 'worried', 0), R: (1, 'surprise', 0)}),
    dict(shot='two', who=R, v='ml_03', jp='大丈夫《だいじょうぶ》。また寝坊《ねぼう》？', mm='ရပါတယ်။ ထပ်ပြီး အိပ်ရာထ နောက်ကျတာလား?', c={R: (5, 'smile', 1), M: (10, 'worried', 0)}),
    dict(shot='two', who=M, v='ml_04', jp='ううん……電車《でんしゃ》、[間違《まちが》えちゃった]……。', mm='ဟင့်အင်း… ရထား မှားစီးမိသွားတယ်…', c={M: (9, 'embarrassed', 0), R: (1, 'smile', 0)}),
    dict(shot='two', who=R, v='ml_05', jp='えっ、どこまで[行《い》っちゃった]の？', mm='ဟင်၊ ဘယ်အထိ ရောက်သွားတာလဲ?', c={R: (3, 'surprise', 0), M: (9, 'embarrassed', 0)}),
    dict(shot='two', who=M, v='ml_06', jp='……横浜《よこはま》。', mm='…Yokohama။', c={M: (1, 'worried', 0), R: (3, 'surprise', 0)}),
    dict(shot='two', who=R, v='ml_07', jp='遠《とお》っ！', mm='ဝေးလိုက်တာ!', c={R: (1, 'surprise', 0), M: (1, 'worried', 0)}, shake=1),
    dict(shot='two', who=M, v='ml_08', jp='だから、走《はし》ってきた！', mm='အဲ့ဒါကြောင့် ပြေးလာခဲ့တာ!', c={M: (5, 'happy', 0), R: (1, 'surprise', 0)}),
    dict(shot='two', who=R, v='ml_09', jp='横浜《よこはま》から！？', mm='Yokohama ကနေလား!?', c={R: (3, 'surprise', 0), M: (5, 'happy', 0)}, shake=1),
    dict(shot='two', who=M, v='ml_10', jp='うそうそ。駅《えき》からだよ〜。', mm='နောက်တာပါ။ ဘူတာကနေပါ~ 😆', c={M: (7, 'laugh', 0), R: (1, 'surprise', 0)}),
    dict(shot='two', who=R, v='ml_11', jp='もう〜、[びっくりしちゃった]！', mm='တော်ပါတော့~ လန့်သွားတာပဲ!', c={R: (9, 'laugh', 0), M: (1, 'laugh', 0)}, post=0.5),
    dict(shot='recap', who=M, v='ml_14', jp='「〜ちゃった」は、「しまった！」っていう気持《きも》ちだよ。', mm='「〜ちゃった」= မတော်တဆ ဖြစ်သွားလို့ "သွားပါပြီ!" ဆိုတဲ့ ခံစားချက်',
         c={M: (4, 'smile', 1), R: (1, 'smile', 0)}, card=3),
    dict(shot='recap', dur=2.2, c={M: (1, 'smile', 0), R: (5, 'smile', 0)}, card=3, mm='', jp='', post=0.3),
    dict(shot='quiz', dur=0.9, q=-1, mm='', jp=''),
    dict(shot='quiz', dur=3.1, q=0, ans=0, mm='', jp=''),
    dict(shot='quiz', who=R, v='ml_15', q=0, ans=1, jp='宿題《しゅくだい》、[忘《わす》れちゃった]。', mm='အိမ်စာ မေ့သွားတယ်။', post=0.4),
    dict(shot='quiz', dur=3.1, q=1, ans=0, mm='', jp=''),
    dict(shot='quiz', who=M, v='ml_16', q=1, ans=1, jp='ケーキ、全部《ぜんぶ》[食《た》べちゃった]。', mm='ကိတ်မုန့် အကုန် စားမိသွားတယ်။', post=0.4),
    dict(shot='quiz', dur=3.1, q=2, ans=0, mm='', jp=''),
    dict(shot='quiz', who=R, v='ml_17', q=2, ans=1, jp='授業中《じゅぎょうちゅう》、[寝《ね》ちゃった]……。', mm='အတန်းထဲမှာ အိပ်ပျော်သွားတယ်…', post=0.6),
    dict(shot='two', who=R, v='ml_12', jp='リオとミロをフォローしてね！', mm='Learn with Rio ♡ ကို Follow လုပ်ထားနော်!', c={R: (2, 'laugh', 0), M: (2, 'happy', 0)}),
    dict(shot='two', who=M, v='ml_13', jp='バイバーイ！', mm='တာ့တာ! 👋', c={M: (2, 'laugh', 0), R: (2, 'laugh', 0)}, post=2.2),
]
HOOK_DUR = 2.6
QUIZ = [('အိမ်စာ မေ့သွားတယ်။', '宿題《しゅくだい》、忘《わす》れちゃった。'), ('ကိတ်မုန့် အကုန် စားမိသွားတယ်။', 'ケーキ、全部《ぜんぶ》食《た》べちゃった。'),
        ('အတန်းထဲမှာ အိပ်ပျော်သွားတယ်…', '授業中《じゅぎょうちゅう》、寝《ね》ちゃった。')]
CARD = ('〜ちゃった', 'မတော်တဆ ~သွားပြီ / ~မိသွားပြီ',
        [('忘《わす》れる → 忘《わす》れちゃった', 'မေ့သွားပြီ'), ('食《た》べる → 食《た》べちゃった', 'စားမိသွားပြီ'), ('寝《ね》る → 寝《ね》ちゃった', 'အိပ်ပျော်သွားပြီ')])
TALK = {R: ['smile', 'a_small', 'a_big', 'o'], M: ['smile', 'a', 'a', 'o']}


# ---------------- audio ----------------
def load_wav(name):
    w = wave.open(os.path.join(VO, name + '.wav'))
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    if w.getframerate() != SR:
        x = np.interp(np.arange(0, len(x), w.getframerate() / SR), np.arange(len(x)), x)
    nz = np.where(np.abs(x) > 0.01)[0]          # trim silence at both ends
    if len(nz): x = x[max(0, nz[0] - 600): nz[-1] + 1200]
    return x


def plan():
    t = HOOK_DUR; ev = []
    for L in LINES:
        e = dict(L)
        if 'v' in L:
            x = load_wav(L['v']); e['x'] = x; e['d'] = len(x) / SR
        else:
            e['d'] = L['dur']
        e['st'] = t; t += e['d'] + L.get('post', 0.25)
        ev.append(e)
    return ev, t


def envelope(ev, total):
    n = int(total * FPS) + 2; env = {R: np.zeros(n), M: np.zeros(n)}
    mix = np.zeros(int(total * SR) + SR, np.float32)
    for e in ev:
        if 'x' not in e: continue
        x = e['x']; i = int(e['st'] * SR); mix[i:i + len(x)] += x
        hop = SR // FPS
        r = np.array([np.sqrt(np.mean(x[k:k + hop] ** 2)) if k < len(x) else 0 for k in range(0, len(x), hop)])
        r = r / (r.max() + 1e-6)
        a = int(e['st'] * FPS); env[e['who']][a:a + len(r)] = r[:n - a]
    def tone(f, d, v, decay):
        tt = np.arange(int(d * SR)) / SR
        return (v * np.sin(2 * np.pi * f * tt) * np.exp(-tt * decay)).astype(np.float32)
    for e in ev:
        i = int(e['st'] * SR)
        if e['shot'] == 'quiz' and e['q'] >= 0 and not e.get('ans'):
            for k in range(3):
                j = i + int(k * 1.0 * SR); x = tone(1300, .08, .10, 40); mix[j:j + len(x)] += x[:len(mix) - j]
        if e['shot'] == 'quiz' and e.get('ans'):
            x = tone(1760, .5, .08, 7) + tone(2637, .5, .05, 9); j = max(0, i - int(.15 * SR)); mix[j:j + len(x)] += x[:len(mix) - j]
        if e['shot'] == 'run':
            n_ = np.random.default_rng(1).standard_normal(int(.5 * SR)).astype(np.float32)
            sh = np.convolve(n_, np.ones(40) / 40, 'same') * np.hanning(len(n_)) * .25
            for k in range(4):
                j = i + int(k * .45 * SR); mix[j:j + len(sh)] += sh[:len(mix) - j] * .5
    return env, mix


# ---------------- text panels (HTML -> transparent PNG) ----------------
def ruby(s, hl=True):
    import re
    s = re.sub(r'([^\s《》\[\]、。！？「」〜…]+?)《(.+?)》', r'<ruby>\1<rt>\2</rt></ruby>', s)
    return s.replace('[', "<span class='hl'>").replace(']', '</span>') if hl else s.replace('[', '').replace(']', '')


CSS = """<style>
@font-face{font-family:Round;src:url('file://%(F)s/MPLUSRounded1c-Bold.ttf'),local('Noto Sans CJK JP Bold')}
@font-face{font-family:My;src:url('file://%(F)s/NotoSansMyanmar.ttf')}
body{margin:0;width:1080px;background:transparent;font-family:Round,'Noto Sans CJK JP',sans-serif}
.hl{background:linear-gradient(transparent 55%%,#ffe45c 55%%);border-radius:4px}
rt{font-size:.42em;color:#e0457b}
</style>""" % {'F': FONTS}


def panel_html(e):
    jp, mm = e.get('jp', ''), e.get('mm', '')
    n = len(jp) - jp.count('《') * 3
    px = 76 if n <= 13 else max(int(76 * 13 / n), 46)
    who = {R: ('Rio', '#4a90d9'), M: ('Milo', '#e0457b')}.get(e.get('who'), ('', '#999'))
    return CSS + """<div style='width:1000px;box-sizing:border-box;margin:20px auto;padding:26px 30px 30px;background:#fff;border-radius:36px;
box-shadow:0 6px 0 #f3c6d6;text-align:center'>
<div style='display:inline-block;padding:4px 22px;border-radius:20px;background:%s;color:#fff;font-size:30px'>%s</div>
<div style='font-size:%dpx;color:#2b2b3a;line-height:1.55;margin-top:10px'>%s</div>
<div style='font-family:My;font-size:46px;color:#5d5d70;line-height:1.7;margin-top:10px'>%s</div></div>""" % (who[1], who[0], px, ruby(jp), mm)


def title_html():
    return CSS + """<div style='width:1080px;height:330px;text-align:center;padding-top:40px;box-sizing:border-box'>
<div style='display:inline-block;padding:6px 26px;border-radius:24px;background:#e0457b;color:#fff;font-size:30px'>Learn with Rio ♡</div>
<div style='font-size:88px;color:#2b2b3a;margin-top:6px;line-height:1.5'>%s</div>
<div style='font-family:My;font-size:38px;color:#e0457b;margin-top:-6px'>%s</div></div>""" % (ruby(TITLE[0]), TITLE[1])


def hook_html():
    return CSS + """<div style='width:1080px;text-align:center;padding:40px 0'><div style='display:inline-block;max-width:920px;padding:40px 40px;
background:rgba(255,255,255,.95);border-radius:40px;border:8px solid #e0457b;font-family:My;font-size:60px;line-height:1.7;color:#2b2b3a'>%s</div></div>""" % HOOK


def quiz_html(q, ans):
    if q < 0:
        body = "<div style='font-size:84px;color:#e0457b'>YOUR TURN!</div><div style='font-family:My;font-size:46px;color:#2b2b3a;margin-top:14px'>ဂျပန်လို ပြောကြည့်ပါ 🗣️</div>"
    else:
        body = ("<div style='font-size:40px;color:#e0457b'>YOUR TURN! %d/3</div><div style='font-family:My;font-size:50px;color:#2b2b3a;margin-top:18px;line-height:1.6'>%s</div>"
                "<div style='font-size:58px;color:#2b2b3a;margin-top:26px;opacity:%d'>%s</div>") % (q + 1, QUIZ[q][0], ans, ruby(QUIZ[q][1]) if ans else '&nbsp;<br>&nbsp;')
    return CSS + """<div style='width:1080px;text-align:center;padding:30px 0'><div style='display:inline-block;width:900px;padding:40px 30px 46px;
background:#fff;border-radius:40px;box-shadow:0 8px 0 #f3c6d6'>%s</div></div>""" % body


def card_html(k):
    rows = ''.join("<div style='margin-top:18px;opacity:%s'><span style='font-size:50px'>%s</span><br><span style='font-family:My;font-size:36px;color:#5d5d70'>%s</span></div>"
                   % (1 if i < k else 0, ruby(a, False), b) for i, (a, b) in enumerate(CARD[2]))
    return CSS + """<div style='width:1080px;text-align:center;padding:30px 0'><div style='display:inline-block;width:900px;padding:34px 30px 40px;
background:#fff;border-radius:40px;box-shadow:0 8px 0 #f3c6d6'>
<div style='font-size:96px;color:#e0457b'><span class='hl'>%s</span></div>
<div style='font-family:My;font-size:40px;color:#2b2b3a;margin-top:6px'>%s</div>%s</div></div>""" % (CARD[0], CARD[1], rows)


async def render_html(items, tmp):
    from playwright.async_api import async_playwright
    out = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1000})
        f = os.path.join(tmp, 'x.html')
        for key, html in items:
            open(f, 'w', encoding='utf-8').write("<html><head><meta charset='utf-8'></head><body>%s</body></html>" % html)
            await pg.goto('file://' + f); await pg.evaluate('document.fonts.ready')
            dst = os.path.join(tmp, 'h_%s.png' % key)
            await pg.screenshot(path=dst, omit_background=True, full_page=True)
            im = Image.open(dst).convert('RGBA'); bb = im.getbbox()
            out[key] = im.crop((0, bb[1], 1080, bb[3])) if bb else im
        await b.close()
    return out


# ---------------- drawing ----------------
_pcache = {}


def puppet(who, pose, head):
    k = (who, pose, head)
    if k not in _pcache:
        im, anc = (rio if who == R else milo)(pose, head)
        s = RS if who == R else MS
        _pcache[k] = (im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS), (anc[0] * s, anc[1] * s))
    return _pcache[k]


RUN = None


def run_frames():
    global RUN
    if RUN is None:
        d = os.path.join(HERE, 'girl/arms/run_frames'); anc = json.load(open(os.path.join(d, 'anchor.json')))
        s = 0.62
        RUN = [(Image.open(os.path.join(d, 'f%d.png' % k)).convert('RGBA'), anc[k]) for k in range(8)]
        RUN = [(im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS), (a[0] * s, a[1] * s)) for im, a in RUN]
    return RUN


def scene_bg():
    im = Image.open(BG).convert('RGB'); w, h = im.size
    sq = im.crop(((w - h) // 2, 0, (w + h) // 2, h)).resize((SCENE_H, SCENE_H), Image.LANCZOS)
    wide = im.resize((int(w * SCENE_H / h), SCENE_H), Image.LANCZOS)
    return sq.filter(ImageFilter.GaussianBlur(1.2)), wide


def current(ev, t):
    cur = None
    for e in ev:
        if t >= e['st']: cur = e
    return cur


def char_state(ev, t, who):
    """pose/head of a character = from the latest line that sets it"""
    st = None
    for e in ev:
        if t >= e['st'] and who in e.get('c', {}): st = e['c'][who]
    return st


def draw_frame(fi, ev, env, assets, bgs):
    t = fi / FPS
    can = Image.new('RGBA', (W, H), (253, 238, 243, 255))
    sq, wide = bgs
    e = current(ev, t)
    shot = e['shot'] if e else 'rio'
    scene = Image.new('RGBA', (W, SCENE_H)); scene.paste(sq if shot != 'run' else wide.crop((0, 0, W, SCENE_H)), (0, 0))
    lt = t - e['st'] if e else t
    breath = lambda ph: 3 * math.sin(2 * math.pi * (t / 3.1 + ph))

    def put(who, x, base, scale=1.0, extra_y=0):
        stt = char_state(ev, t, who)
        if stt is None: return
        pose, head, talk = stt
        lv = env[who][min(fi, len(env[who]) - 1)]
        if talk and lv > 0.12:
            seq = TALK[who]; head = seq[1 + (fi // 3) % 3] if lv > 0.35 else seq[1]
        im, anc = puppet(who, pose, head)
        if scale != 1.0:
            im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS); anc = (anc[0] * scale, anc[1] * scale)
        dy = breath(0.3 if who == R else 0.0) - 10 * lv + extra_y
        dx = 0
        if e and e.get('shake') and e.get('who') == who and lt < 0.5: dx = 9 * math.sin(lt * 60) * (1 - lt / 0.5)
        if e and e.get('c', {}).get(who) and lt < 0.14:          # little pop when the pose changes
            k = 1 + 0.03 * (1 - lt / 0.14); im = im.resize((int(im.width * k), int(im.height * k))); anc = (anc[0] * k, anc[1] * k)
        scene.alpha_composite(im, (int(x - anc[0] + dx), int(base - anc[1] + dy)))

    if shot == 'rio':
        put(R, 540, SCENE_H + 40, 1.18)
    elif shot == 'run':
        fr = run_frames(); k = int(lt * 12) % 8; im, a = fr[k]
        p = min(1, lt / (e['d'] * 0.9)); p = 1 - (1 - p) ** 1.6
        x = -250 + p * (W * 0.55 + 250)
        scene.alpha_composite(im, (int(x - a[0]), int(SCENE_H - 70 - a[1])))
    elif shot == 'two':
        put(M, 300, SCENE_H + 40); put(R, 790, SCENE_H + 40)
    elif shot == 'recap':
        dim = Image.new('RGBA', (W, SCENE_H), (255, 240, 245, 120)); scene.alpha_composite(dim)
        put(M, 190, SCENE_H + 40, 0.62); put(R, 890, SCENE_H + 40, 0.62)
        card = assets['card%d' % e['card']]
        scene.alpha_composite(card, (0, 40))
    elif shot == 'quiz':
        dim = Image.new('RGBA', (W, SCENE_H), (255, 240, 245, 150)); scene.alpha_composite(dim)
        put(M, 190, SCENE_H + 40, 0.62); put(R, 890, SCENE_H + 40, 0.62)
        scene.alpha_composite(assets['q%d_%d' % (e['q'], e.get('ans', 0))], (0, 60))
        if e['q'] >= 0 and not e.get('ans'):          # 3-2-1 countdown
            n = 3 - int(lt / 1.0)
            if n > 0: scene.alpha_composite(assets['n%d' % n], (W // 2 - 70, 560))
    can.alpha_composite(scene, (0, SCENE_Y))
    can.alpha_composite(assets['title'], (0, 0))
    if t < HOOK_DUR:                      # hook pops in
        hk = assets['hook']; k = min(1, t / 0.25); k = 0.6 + 0.4 * (1 - (1 - k) ** 3)
        hk2 = hk.resize((int(hk.width * k), int(hk.height * k)), Image.LANCZOS)
        can.alpha_composite(hk2, (int((W - hk2.width) / 2), int(SCENE_Y + 260 - hk2.height / 2 + 200)))
    if e and e.get('jp'):
        pn = assets['p%d' % ev.index(e)]
        a = min(1, lt / 0.12)
        pn2 = pn if a >= 1 else Image.fromarray((np.asarray(pn) * np.array([1, 1, 1, a])).astype(np.uint8))
        can.alpha_composite(pn2, (0, PANEL_Y + max(10, (H - PANEL_Y - pn2.height) // 2 - 10)))
    return can.convert('RGB')


def main(out, preview=None):
    ev, total = plan()
    env, mix = envelope(ev, total)
    tmp = tempfile.mkdtemp()
    items = [('title', title_html()), ('hook', hook_html())] + [('card%d' % k, card_html(k)) for k in range(4)]
    items += [('p%d' % i, panel_html(e)) for i, e in enumerate(ev) if e.get('jp')]
    items += [('q%d_%d' % (q, a), quiz_html(q, a)) for q in range(-1, 3) for a in (0, 1)]
    items += [('n%d' % k, CSS + "<div style='width:140px;height:140px;border-radius:70px;background:#e0457b;color:#fff;font-size:96px;line-height:140px;text-align:center'>%d</div>" % k) for k in (1, 2, 3)]
    assets = asyncio.run(render_html(items, tmp))
    bgs = scene_bg()
    if preview:
        for t in preview:
            draw_frame(int(t * FPS), ev, env, assets, bgs).save(os.path.join(tmp, 'pv_%05.1f.jpg' % t), quality=90)
        print('preview', tmp, 'total %.1fs' % total); return tmp
    wv = os.path.join(tmp, 'a.wav')
    with wave.open(wv, 'wb') as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(mix * 0.9, -1, 1) * 32767).astype(np.int16).tobytes())
    part = out[:-4] + '.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-i', wv, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                          '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', '-c:a', 'aac', '-shortest', '-movflags', '+faststart', part], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        p.stdin.write(draw_frame(fi, ev, env, assets, bgs).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(part, out)
    print(out, '%.1fs' % total)


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = args[0] if args else os.path.join(ROOT, 'n3/puppet/out/milo_ep1.mp4')
    pv = None
    if '--preview' in sys.argv:
        pv = [float(v) for v in sys.argv[sys.argv.index('--preview') + 1].split(',')]
    main(out, pv)
