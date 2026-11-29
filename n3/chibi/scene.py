"""Chibi mini-game episode renderer (code-drawn, no GPU). python3 scene.py script_k1"""
import asyncio, importlib, os, subprocess, sys, wave, json
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parts import chibi, tile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
V = os.path.join(ROOT, "n3", "gv", "out"); FONTS = os.path.join(ROOT, "fonts"); FPS = 30; SR = 48000
W, H = 1080, 1920
SCALE = 1.9; SVG_TOP = 260
SMILE = "<path d='M -10 30 Q 0 40 10 30' fill='none' stroke='#3b2a24' stroke-width='4.5' stroke-linecap='round'/>"
OPEN = "<ellipse cx='0' cy='35' rx='12' ry='13' fill='#8a2a2a' stroke='#3b2a24' stroke-width='4'/><ellipse cx='0' cy='41' rx='7' ry='5' fill='#e8737a'/>"
TAG = {"rio": "#3b6fd8", "mio": "#e0607e", "clerk": "#2aa84a"}
NAME = {"rio": "Rio", "mio": "Mio", "clerk": "店員"}


def clerk(step=0):
    L = "stroke='#3b2a24' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'"
    g = "<ellipse cx='0' cy='150' rx='62' ry='14' fill='#000' opacity='.18'/>"
    g += f"<path d='M -40 100 L -36 150 L 36 150 L 40 100 Z' fill='#2b3a55' {L}/>"
    g += f"<ellipse cx='-18' cy='{154+step}' rx='22' ry='9' fill='#fff' {L}/><ellipse cx='18' cy='{154-step}' rx='22' ry='9' fill='#fff' {L}/>"
    g += f"<rect x='-48' y='54' width='96' height='58' rx='20' fill='#2aa84a' {L}/><rect x='-48' y='80' width='96' height='12' fill='#f08a24'/>"
    g += f"<rect x='-34' y='92' width='68' height='20' rx='4' fill='#fff' {L}/><rect x='14' y='64' width='26' height='14' rx='3' fill='#fff' stroke='#3b2a24' stroke-width='3'/>"
    g += f"<circle cx='-54' cy='94' r='14' fill='#f2c9a5' {L}/><circle cx='54' cy='94' r='14' fill='#f2c9a5' {L}/>"
    g += f"<ellipse cx='0' cy='-6' rx='72' ry='66' fill='#f2c9a5' {L}/>"
    g += f"<path d='M -72 -14 C -76 -110 76 -110 72 -14 C 60 -30 40 -34 0 -34 C -40 -34 -60 -30 -72 -14 Z' fill='#1d1e29' {L}/>"
    g += f"<path d='M -78 -36 C -70 -110 70 -110 78 -36 Z' fill='#2aa84a' {L}/><rect x='-92' y='-40' width='184' height='20' rx='8' fill='#f08a24' {L}/><rect x='-92' y='-52' width='184' height='8' fill='#fff'/>"
    g += "<ellipse cx='-44' cy='20' rx='14' ry='8' fill='#ff8f8f' opacity='.5'/><ellipse cx='44' cy='20' rx='14' ry='8' fill='#ff8f8f' opacity='.5'/>"
    g += "<path d='M -36 2 Q -27 -8 -18 2' fill='none' stroke='#2a1a14' stroke-width='6' stroke-linecap='round'/><path d='M 18 2 Q 27 -8 36 2' fill='none' stroke='#2a1a14' stroke-width='6' stroke-linecap='round'/>"
    return g + SMILE


def sprite_svg(kind, step, mouth):
    inner = clerk(step) if kind == "clerk" else chibi(0, 0, 1, kind, 1, step, "")
    inner = inner.replace(SMILE, OPEN if mouth else SMILE) if kind == "clerk" else inner.replace("<path d='M -10 30 Q 0 40 10 30' fill='none' stroke='#3b2a24' stroke-width='4.5' stroke-linecap='round'/>", OPEN if mouth else "<path d='M -10 30 Q 0 40 10 30' fill='none' stroke='#3b2a24' stroke-width='4.5' stroke-linecap='round'/>")
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='300' height='340' viewBox='-150 -150 300 340'>{inner}</svg>"


def indoor():
    s = tile(0, 0, 1080, 1000, "#f4efe2")
    s += tile(0, 0, 1080, 60, "#2aa84a") + tile(0, 60, 1080, 14, "#f08a24") + tile(0, 74, 1080, 12, "#d9322f")
    for k in range(0, 1080, 120): s += tile(k + 10, 120, 100, 300, "#eae3d0")
    cols = ["#e8453c", "#f5b942", "#4fa6e0", "#6cc36b", "#b57ad9", "#f08a24"]
    for row, y in enumerate((160, 300)):
        s += tile(30, y + 70, 560, 14, "#8b6a4a", "stroke='#3b2a24' stroke-width='4'")
        for k in range(14): s += f"<rect x='{44+k*38}' y='{y+20+(k*7)%18}' width='30' height='{50-(k*7)%18}' rx='5' fill='{cols[(k+row*2)%6]}' stroke='#3b2a24' stroke-width='3'/>"
    s += "<g stroke='#3b2a24' stroke-width='5'><rect x='640' y='130' width='400' height='70' rx='10' fill='#fff'/></g>"
    s += "<text x='840' y='182' font-family='Round' font-size='46' font-weight='900' text-anchor='middle' fill='#2a9d5f'>コンビニ</text>"
    s += tile(0, 520, 1080, 480, "#e9e4d6")
    for i in range(0, 1080, 120):
        for j in range(520, 1000, 120):
            if (i // 120 + j // 120) % 2: s += tile(i, j, 120, 120, "#dcd6c6")
    s += "<g stroke='#3b2a24' stroke-width='5' stroke-linejoin='round'><rect x='700' y='430' width='360' height='150' rx='10' fill='#b9875a'/><rect x='700' y='430' width='360' height='24' fill='#d9a86f'/>"
    s += "<rect x='770' y='360' width='110' height='70' rx='8' fill='#cfd6e0'/><rect x='786' y='372' width='78' height='30' fill='#7fe0a0'/></g>"
    return s


def bg_html():
    css = f"@font-face{{font-family:Round;src:url('file://{FONTS}/MPLUSRounded1c-Bold.ttf')}}@font-face{{font-family:My;src:url('file://{FONTS}/NotoSansMyanmar.ttf')}}"
    hud = ("<div style='position:absolute;left:36px;top:150px;right:36px;display:flex;justify-content:space-between;font-family:Round;color:#fff;font-size:36px'>"
           "<div style='background:#14224fcc;border:6px solid #fff;border-radius:18px;padding:8px 26px'>Lv.1　コンビニ</div><div style='background:#14224fcc;border:6px solid #fff;border-radius:18px;padding:8px 26px'>⭐ {n} words</div></div>")
    return css, hud


import tempfile as _tf
_N = [0]


async def setc(pg, html):
    _N[0] += 1; p = os.path.join(_tf.gettempdir(), 'chibi_%d.html' % _N[0]); open(p, 'w').write(html); await pg.goto('file://' + p)


def half(p):
    im = Image.open(p); im.resize((im.width // 2, im.height // 2), Image.LANCZOS).save(p)


async def make_assets(S, tmp, lines):
    from playwright.async_api import async_playwright
    css, hud = bg_html()
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": W, "height": H})
        html = (f"<html><head><style>{css}body{{margin:0;width:1080px;height:1920px;background:#111;position:relative;overflow:hidden}}</style></head><body>"
                f"<div style='position:absolute;top:44px;left:0;right:0;text-align:center;font-family:Round;color:#fff;font-size:50px'>🏪 {S.TITLE} <span style='color:#ffe08a'>Rio &amp; Mio</span></div>"
                f"{hud.replace('{n}', str(S.WORDS))}<svg style='position:absolute;left:0;top:{SVG_TOP}px' width='1080' height='1000' viewBox='0 0 1080 1000'>{indoor()}</svg></body></html>")
        await setc(pg, html); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
        await pg.screenshot(path=os.path.join(tmp, "bg.png"))
        # sprites (transparent)
        pg2 = await b.new_page(viewport={"width": 300, "height": 340}, device_scale_factor=SCALE)
        for kind in ("rio", "mio", "clerk"):
            for step in (7, -7):
                for mouth in (0, 1):
                    await setc(pg2, f"<body style='margin:0;background:transparent'>{sprite_svg(kind, step, mouth)}</body>")
                    await pg2.screenshot(path=os.path.join(tmp, f"{kind}_{step}_{mouth}.png"), omit_background=True)
        # dialog boxes
        pg3 = await b.new_page(viewport={"width": W, "height": 450}, device_scale_factor=2)
        for i, L in enumerate(lines):
            jp = L["jp"]; sz = 62 if L["n"] <= 13 else 52
            box = (f"<div style='position:absolute;left:36px;right:36px;top:50px;height:380px;background:#14224f;border:10px solid #fff;border-radius:28px;box-shadow:0 0 0 6px #14224f,0 14px 0 6px #0a1230;padding:30px 40px;box-sizing:border-box'>"
                   f"<div style='position:absolute;left:30px;top:-34px;background:{TAG[L['who']]};color:#fff;border-radius:16px;padding:6px 30px;font-family:Round,My;font-size:40px;border:6px solid #fff'>{NAME[L['who']]}</div>"
                   f"<div style='font-family:My;color:#ffe08a;font-size:42px;margin-top:4px;line-height:1.4;-webkit-text-stroke:1.2px #ffe08a'>{L['mm']}</div>"
                   f"<div style='font-family:Round,My;color:#fff;font-size:{sz}px;margin-top:10px;line-height:1.55'>{jp}</div></div>")
            await setc(pg3, f"<html><head><style>{css}body{{margin:0;background:transparent}}</style></head><body>{box}</body></html>")
            await pg3.evaluate("document.fonts.ready"); await pg3.wait_for_timeout(150)
            await pg3.screenshot(path=os.path.join(tmp, f"box{i}.png"), omit_background=True); half(os.path.join(tmp, f"box{i}.png"))
            st = await pg3.add_style_tag(content="body > div > div:nth-child(n+2){color:transparent!important} span{background:transparent!important} rt{color:transparent!important}")
            await pg3.screenshot(path=os.path.join(tmp, f"boxe{i}.png"), omit_background=True); half(os.path.join(tmp, f"boxe{i}.png"))
            await pg3.evaluate("document.querySelectorAll('style').forEach((e,i)=>{if(i>0)e.remove()})")
        # popups (emoji / text bubbles), recap card, follow banner
        pg4 = await b.new_page(viewport={"width": W, "height": 800}, device_scale_factor=2)
        async def shot(name, inner, w, h):
            await pg4.set_viewport_size({"width": w, "height": h})
            await setc(pg4, f"<html><head><style>{css}body{{margin:0;background:transparent}}</style></head><body>{inner}</body></html>")
            await pg4.evaluate("document.fonts.ready"); await pg4.wait_for_timeout(120)
            await pg4.screenshot(path=os.path.join(tmp, name + ".png"), omit_background=True); half(os.path.join(tmp, name + ".png"))
        for nm, t in S.ICONS.items():
            await shot("ic_" + nm, f"<div style='width:200px;height:200px;border-radius:100px;background:#fff;border:8px solid #3b2a24;box-sizing:border-box;display:flex;align-items:center;justify-content:center;font-size:100px;font-family:Round'>{t}</div>", 200, 200)
        rows = "".join(f"<div style='display:flex;align-items:center;gap:24px;margin:18px 0'><div style='background:#3fbf7f;color:#fff;border-radius:18px;padding:8px 24px;font-family:Round,My;font-size:52px;white-space:nowrap'>{a}</div><div style='font-family:My;color:#ffe08a;font-size:46px;-webkit-text-stroke:1.2px #ffe08a'>{m}</div></div>" for a, m in S.RECAP)
        await shot("recap", f"<div style='margin:20px;width:940px;border:10px solid #fff;border-radius:34px;background:#14224f;padding:30px 40px;box-sizing:border-box;box-shadow:0 14px 0 4px #0a1230'><div style='font-family:Round,My;color:#fff;font-size:56px;text-align:center'>⭐ きょうの ことば</div>{rows}</div>", 980, 230 + 128 * len(S.RECAP))
        await shot("follow", "<div style='margin:10px;background:#fe2c55;color:#fff;border:8px solid #fff;border-radius:60px;padding:16px 40px;font-family:Round;font-size:52px;white-space:nowrap;box-shadow:0 10px 0 #a01a38'>＋ フォロー　Learn with Rio ♡</div>", 1040, 150)
        await b.close()


def rms_env(path, n):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(SR), "-ac", "1", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    hop = SR // FPS; m = len(x) // hop
    e = np.sqrt((x[:m * hop].reshape(m, hop) ** 2).mean(1)) if m else np.zeros(1)
    nz = x[np.abs(x) > .01]; rms = float(np.sqrt((nz ** 2).mean())) if len(nz) else 1e-3
    return e, x, rms


def sfx_pop():
    t = np.arange(int(SR * .25)) / SR; return (np.sin(2 * np.pi * np.cumsum(500 + 1500 * np.exp(-t * 25)) / SR) * np.exp(-t * 18) * .35).astype(np.float32)


def sfx_ding():
    t = np.arange(int(SR * 1.0)) / SR; return ((np.sin(2 * np.pi * 1318 * t) + .5 * np.sin(2 * np.pi * 1976 * t)) * np.exp(-t * 4) * .22).astype(np.float32)


def main(modname):
    S = importlib.import_module(modname)
    import tempfile
    tmp = tempfile.mkdtemp()
    lines = []
    t = .4; ev = []
    rms_list = []
    for L in S.EP:
        e, x, r = rms_env(os.path.join(V, L["v"] + ".wav"), 0)
        rms_list.append(r); L["_e"], L["_x"] = e, x
    ref = float(np.mean(rms_list))
    for L, r in zip(S.EP, rms_list):
        L["_x"] = L["_x"] * min(3, ref / r); L["_e"] = L["_e"] * min(3, ref / r)
    # timeline
    for i, L in enumerate(S.EP):
        if L.get("recap_before"):
            ev.append(("recap", t, 5.0)); t += 5.0
        d = len(L["_x"]) / SR; L["st"] = t; L["d"] = d
        ev.append(("line", t, d, i)); t += d + L.get("gap", .55)
    total = t + .8
    n = int(total * FPS)
    y = np.zeros(int(total * SR) + SR, np.float32)
    for L in S.EP:
        s = int(L["st"] * SR); y[s:s + len(L["_x"])] += L["_x"]
    for kind, st, *rest in ev:
        if kind == "recap": z = sfx_ding(); s = int(st * SR); y[s:s + len(z)] += z
    for L in S.EP:
        if L.get("enter"): z = sfx_pop(); s = int((L["st"] - .1) * SR); y[s:s + len(z)] += z
        if L.get("icon"): z = sfx_pop(); s = int((L["st"] + .2) * SR); y[s:s + len(z)] += z
    # music (Kevin MacLeod, CC BY)
    mus = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(ROOT, S.MUSIC), "-t", "%.2f" % total, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    mus = np.frombuffer(mus, np.float32).copy()[:len(y)]
    vm = np.zeros(len(mus), np.float32)
    for L in S.EP: vm[int(L["st"] * SR):int((L["st"] + L["d"]) * SR)] = 1
    duck = 1 - .55 * np.convolve(vm, np.ones(SR // 4) / (SR // 4), "same")
    fade = np.minimum(1, np.arange(len(mus)) / SR) * np.minimum(1, (len(mus) - np.arange(len(mus))) / (1.5 * SR))
    y[:len(mus)] += mus * .09 * duck * fade
    asyncio.run(make_assets(S, tmp, [dict(who=L["who"], jp=L["jp"], mm=L["mm"], n=L["n"]) for L in S.EP]))
    im = lambda f: Image.open(os.path.join(tmp, f)).convert("RGBA")
    bg = im("bg.png").convert("RGB")
    spr = {(k, s, m): im(f"{k}_{s}_{m}.png") for k in ("rio", "mio", "clerk") for s in (7, -7) for m in (0, 1)}
    boxes = [im(f"box{i}.png") for i in range(len(S.EP))]
    icons = {k: im("ic_" + k + ".png") for k in S.ICONS}; recap = im("recap.png"); follow = im("follow.png")
    GY = 868                   # origin y of characters (frame px)
    POS = {"rio": 215, "mio": 545, "clerk": 880}
    wv = os.path.join(tmp, "a.wav")
    with wave.open(wv, "wb") as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    out = os.path.join(HERE, "out", S.OUT); os.makedirs(os.path.dirname(out), exist_ok=True)
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", str(FPS), "-i", "-", "-i", wv,
                           "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "48000", "-c:a", "aac", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    clerk_in = min((L["st"] for L in S.EP if L.get("enter")), default=1e9)
    for f in range(n):
        tt = f / FPS
        cur = next((L for L in S.EP if L["st"] <= tt < L["st"] + L["d"] + .45), None)
        rec = next((e for e in ev if e[0] == "recap" and e[1] <= tt < e[1] + e[2]), None)
        fr = bg.convert("RGBA")
        idx = int(tt * 5)
        for k in ("rio", "mio", "clerk"):
            x = POS[k]
            if k == "clerk":
                p = (tt - (clerk_in - .1)) / .6
                if p < 0: continue
                x = POS[k] + int(480 * (1 - min(1, p)) ** 2)
                step = 7 if (idx % 2 and p < 1) else (-7 if p < 1 else 0)
            else: step = 0
            speaking = cur is not None and cur["who"] == k and cur["st"] <= tt < cur["st"] + cur["d"]
            mo = 0; hop = 0
            if speaking:
                fi = int((tt - cur["st"]) * FPS); e = cur["_e"]; mo = int(fi < len(e) and e[fi] > .025)
                hop = -int(14 * abs(np.sin((tt - cur["st"]) * 9)))
            bob = int(5 * np.sin(tt * 3 + (0 if k == "rio" else 1.7 if k == "mio" else 3.1)))
            sp = spr[(k, 7 if (step == 7) else -7 if step == -7 else 7, mo)]
            if step == 0: sp = spr[(k, 7, mo)]
            fr.alpha_composite(sp, (x - 330, int(GY - 330 + hop + bob)))
        if cur and cur.get("icon"):
            q = (tt - cur["st"] - .2) / .35
            if 0 < q:
                sc = min(1, q) ** .5; ic = icons[cur["icon"]]; w = int(ic.width * (1 + .15 * np.sin(min(q, 1) * 3.14)) * sc)
                if w > 4:
                    r = ic.resize((w, w)); fr.alpha_composite(r, (POS["clerk"] - w // 2 - 120, 540 - w // 2))
        if cur and cur.get("emo") and cur["st"] <= tt < cur["st"] + cur["d"]:
            ic = icons[cur["emo"]]; r = ic.resize((130, 130)); w0 = POS[cur["who"]]; fr.alpha_composite(r, (w0 + 150, 560 + int(8 * np.sin(tt * 10))))
        if rec:
            q = min(1, (tt - rec[1]) / .35); yy = 360 + int((1 - q) * -60)
            if q > 0: rr = recap.copy(); rr.putalpha(rr.getchannel("A").point(lambda a: int(a * q))); fr.alpha_composite(rr, (50, yy))
        elif cur:
            q = (tt - cur["st"]) / .6; bx = boxes[S.EP.index(cur)]
            if q > 0 or True:
                q = max(0, min(1, q)); r = bx.copy(); arr = np.array(r)
                cut1 = int(arr.shape[1] * min(1, q * 2)); cut2 = int(arr.shape[1] * max(0, q * 2 - 1))
                if q < 1:
                    arr[95:210, cut1:, :] = 0; arr[210:, cut2:, :] = 0
                    if q <= .0: arr[:, :, :] = 0
                    r = Image.fromarray(arr)
                fr.alpha_composite(r, (0, 1330 + int((1 - min(1, (tt - cur["st"]) / .2 + .0)) * 40) if tt - cur["st"] < .2 else 1330))
            if cur.get("follow") and tt >= cur["st"]:
                sc = 1 + .05 * np.sin(tt * 8); fw = follow.resize((int(follow.width * sc), int(follow.height * sc))); fr.alpha_composite(fw, (60 - (fw.width - follow.width) // 2, 1160))
        pr.stdin.write(fr.convert("RGB").tobytes())
    pr.stdin.close(); pr.wait(); print(out, "%.1fs" % total)


if __name__ == "__main__":
    main(sys.argv[1])
