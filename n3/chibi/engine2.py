"""Chibi story engine v2: walking, scenes (street -> konbini), items, beats. python3 engine2.py script_k1b"""
import asyncio, importlib, os, re, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene as SC
from scene import setc
from parts import town, tile
W, H, FPS, SR, GY = 1080, 1920, 30, 48000, 868
HERE, ROOT, V = SC.HERE, SC.ROOT, SC.V


def indoor2():
    s = tile(0, 0, 1080, 1000, "#f4efe2") + tile(0, 0, 1080, 60, "#2aa84a") + tile(0, 60, 1080, 14, "#f08a24") + tile(0, 74, 1080, 12, "#d9322f")
    cols = ["#e8453c", "#f5b942", "#4fa6e0", "#6cc36b", "#b57ad9", "#f08a24"]
    for k in range(200, 1080, 120): s += tile(k + 10, 120, 100, 300, "#eae3d0")
    for row, y in enumerate((160, 300)):
        s += tile(230, y + 70, 560, 14, "#8b6a4a", "stroke='#3b2a24' stroke-width='4'")
        for k in range(14): s += f"<rect x='{244+k*38}' y='{y+20+(k*7)%18}' width='30' height='{50-(k*7)%18}' rx='5' fill='{cols[(k+row*2)%6]}' stroke='#3b2a24' stroke-width='3'/>"
    s += "<g stroke='#3b2a24' stroke-width='5'><rect x='20' y='110' width='180' height='410' fill='#bfe6f7'/><rect x='20' y='110' width='180' height='410' fill='none'/><line x1='110' y1='110' x2='110' y2='520'/></g>"
    s += "<path d='M 40 500 L 90 130' stroke='#fff' stroke-width='14' opacity='.5'/>"
    s += "<g stroke='#3b2a24' stroke-width='5'><rect x='640' y='120' width='400' height='70' rx='10' fill='#fff'/></g><text x='840' y='172' font-family='Round' font-size='46' font-weight='900' text-anchor='middle' fill='#2a9d5f'>コンビニ</text>"
    s += tile(0, 520, 1080, 480, "#e9e4d6")
    for i in range(0, 1080, 120):
        for j in range(520, 1000, 120):
            if (i // 120 + j // 120) % 2: s += tile(i, j, 120, 120, "#dcd6c6")
    return s


def counter_fg():
    L = "stroke='#3b2a24' stroke-width='5' stroke-linejoin='round'"
    return (f"<g {L}><rect x='640' y='700' width='440' height='260' fill='#b9875a'/><rect x='630' y='680' width='460' height='34' rx='6' fill='#d9a86f'/>"
            f"<rect x='660' y='575' width='110' height='105' rx='10' fill='#dfe5ee'/><rect x='674' y='590' width='62' height='72' rx='6' fill='#2a3140'/><rect x='744' y='596' width='18' height='60' rx='4' fill='#9aa5b8'/></g>")


async def make_assets2(S, tmp):
    from playwright.async_api import async_playwright
    css, hud = SC.bg_html()
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": W, "height": H})
        async def full(name, svg, omit=False, withbg=True):
            top = (f"<div style='position:absolute;top:44px;left:0;right:0;text-align:center;font-family:Round;color:#fff;font-size:50px'>🏪 {S.TITLE} <span style='color:#ffe08a'>Rio &amp; Mio</span></div>{hud.replace('{n}', str(S.WORDS))}") if withbg else ""
            await setc(pg, f"<html><head><style>{css}body{{margin:0;width:1080px;height:1920px;background:{'transparent' if omit else '#111'};position:relative;overflow:hidden}}</style></head><body>{top}<svg style='position:absolute;left:0;top:300px' width='1080' height='1000' viewBox='0 0 1080 1000'>{svg}</svg></body></html>")
            await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
            await pg.screenshot(path=os.path.join(tmp, name), omit_background=omit)
        await full("bg_out.png", town()); await full("bg_in.png", indoor2()); await full("fg_in.png", counter_fg(), True, False)
        pe = await b.new_page(viewport={"width": 160, "height": 160})
        for nm, em in S.ITEMS.items():
            await setc(pe, f"<body style='margin:0;background:transparent;font-size:110px;line-height:150px;text-align:center'>{em}</body>"); await pe.wait_for_timeout(100)
            await pe.screenshot(path=os.path.join(tmp, "it_" + nm + ".png"), omit_background=True)
        await b.close()


def parse(a, T):
    m = re.fullmatch(r"(\w+)\.(s|e)([+-][\d.]+)?", a)
    if not m: return float(a)
    e = T[m.group(1)]; return (e[0] if m.group(2) == "s" else e[0] + e[1]) + float(m.group(3) or 0)


def ease(u): return u * u * (3 - 2 * u)


def track_pos(pts, t):
    if t <= pts[0][0]: return pts[0][1]
    for (t0, x0), (t1, x1) in zip(pts, pts[1:]):
        if t < t1: return x0 + (x1 - x0) * ease((t - t0) / max(1e-6, t1 - t0))
    return pts[-1][1]


def main(modname):
    S = importlib.import_module(modname); tmp = tempfile.mkdtemp()
    for L in S.EP:
        if L.get("v"):
            e, x, r = SC.rms_env(os.path.join(V, L["v"] + ".wav"), 0); L["_e"], L["_x"], L["_r"] = e, x, r
    ref = float(np.mean([L["_r"] for L in S.EP if L.get("v")]))
    T = {}; t = .4; ev = []
    for L in S.EP:
        if L.get("recap_before"): ev.append(dict(kind="recap", st=t, d=5.0)); t += 5.0
        if L.get("v"):
            g = min(3, ref / L["_r"]); L["_x"] = L["_x"] * g; L["_e"] = L["_e"] * g; d = len(L["_x"]) / SR
            L["id"] = "L%d" % int(L["v"].split("_")[1])
        else: d = L["d"]
        L["st"], L["d"] = t, d; T[L["id"]] = (t, d); t += d + L.get("gap", .55 if L.get("v") else 0)
    total = t + .8; n = int(total * FPS)
    TR = {sc: {k: [(parse(a, T), x) for a, x in pts] for k, pts in d.items()} for sc, d in S.TRACKS.items()}
    sw = parse(S.SWITCH, T)
    items = [dict(it, kf=[(parse(a, T), p) for a, p in it["kf"]], show=(parse(it["show"][0], T), parse(it["show"][1], T))) for it in S.ITEMS_ANIM]
    def scene_at(tt): return "out" if tt < sw else "in"
    def cpos(k, tt):
        sc = scene_at(tt)
        if k not in TR[sc]: return None
        pts = TR[sc][k]; x = track_pos(pts, tt)
        v = (track_pos(pts, tt + .04) - track_pos(pts, tt - .04)) / .08
        return x, v
    # audio
    y = np.zeros(int(total * SR) + SR, np.float32)
    for L in S.EP:
        if L.get("v"): s = int(L["st"] * SR); y[s:s + len(L["_x"])] += L["_x"]
    def add(z, at): s = int(at * SR); m = min(len(z), len(y) - s); y[s:s + m] += z[:m]
    for e in ev:
        if e["kind"] == "recap": add(SC.sfx_ding(), e["st"])
    for L in S.EP:
        if L.get("icon"): add(SC.sfx_pop(), L["st"] + .2)
    for at, kind in [(parse(a, T), k) for a, k in S.SFX]:
        tt_ = np.arange(int(SR * .5)) / SR
        if kind == "chime": add((np.sin(2 * np.pi * 880 * tt_) * np.exp(-tt_ * 6) * .25 + np.sin(2 * np.pi * 1109 * np.maximum(tt_ - .18, 0)) * (tt_ > .18) * np.exp(-np.maximum(tt_ - .18, 0) * 6) * .25).astype(np.float32), at)
        if kind == "beep": add((np.sin(2 * np.pi * 2200 * tt_) * (tt_ < .12) * .18).astype(np.float32), at)
        if kind == "ding": add(SC.sfx_ding(), at)
        if kind == "pop": add(SC.sfx_pop(), at)
    rng = np.random.default_rng(3)
    for k in ("rio", "mio", "clerk"):
        last = -1
        for f in range(n):
            tt = f / FPS; c = cpos(k, tt)
            if c and abs(c[1]) > 40 and tt - last > .26:
                last = tt; z = (rng.standard_normal(int(SR * .05)) * np.exp(-np.arange(int(SR * .05)) / SR * 90) * .05).astype(np.float32); add(z, tt)
    mus = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(ROOT, S.MUSIC), "-t", "%.2f" % total, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).copy()[:len(y)]
    vm = np.zeros(len(mus), np.float32)
    for L in S.EP:
        if L.get("v"): vm[int(L["st"] * SR):int((L["st"] + L["d"]) * SR)] = 1
    duck = 1 - .55 * np.convolve(vm, np.ones(SR // 4) / (SR // 4), "same")
    fade = np.minimum(1, np.arange(len(mus)) / SR) * np.minimum(1, (len(mus) - np.arange(len(mus))) / (1.5 * SR))
    y[:len(mus)] += mus * .09 * duck * fade
    lines = [L for L in S.EP if L.get("v")]
    asyncio.run(SC.make_assets(S, tmp, [dict(who=L["who"], jp=L["jp"], mm=L["mm"], n=L["n"]) for L in lines]))
    asyncio.run(make_assets2(S, tmp))
    im = lambda f: Image.open(os.path.join(tmp, f)).convert("RGBA")
    bgs = {"out": im("bg_out.png").convert("RGB"), "in": im("bg_in.png").convert("RGB")}; fgin = im("fg_in.png")
    spr = {}
    for k in ("rio", "mio", "clerk"):
        for s_ in (7, -7):
            for m in (0, 1):
                a = im(f"{k}_{s_}_{m}.png"); spr[(k, s_, m, 1)] = a; spr[(k, s_, m, -1)] = a.transpose(Image.FLIP_LEFT_RIGHT)
    boxes = {L["id"]: im(f"box{i}.png") for i, L in enumerate(lines)}; boxe = {L["id"]: im(f"boxe{i}.png") for i, L in enumerate(lines)}
    icons = {k: im("ic_" + k + ".png") for k in S.ICONS}; recap = im("recap.png"); follow = im("follow.png")
    itim = {k: im("it_" + k + ".png") for k in S.ITEMS}
    wv = os.path.join(tmp, "a.wav")
    with wave.open(wv, "wb") as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    out = os.path.join(HERE, "out", S.OUT); os.makedirs(os.path.dirname(out), exist_ok=True)
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", str(FPS), "-i", "-", "-i", wv,
                           "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "48000", "-c:a", "aac", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    face = {"rio": 1, "mio": 1, "clerk": -1}
    for f in range(n):
        tt = f / FPS
        cur = next((L for L in lines if L["st"] <= tt < L["st"] + L["d"] + .45), None)
        sp_now = next((L for L in lines if L["st"] <= tt < L["st"] + L["d"]), None)
        rec = next((e for e in ev if e["kind"] == "recap" and e["st"] <= tt < e["st"] + e["d"]), None)
        a = bgs[scene_at(tt)]
        if abs(tt - sw) < .25: a = Image.blend(bgs["out"], bgs["in"], min(1, max(0, (tt - sw + .25) / .5)))
        fr = a.convert("RGBA"); sc = scene_at(tt); pos = {}
        for k in ("rio", "mio", "clerk"):
            c = cpos(k, tt)
            if not c: continue
            x, v = c; walking = abs(v) > 40
            if walking: face[k] = 1 if v > 0 else -1
            hop = 0; mo = 0
            if sp_now and sp_now["who"] == k:
                fi = int((tt - sp_now["st"]) * FPS); e = sp_now["_e"]; mo = int(fi < len(e) and e[fi] > .025); hop = -int(14 * abs(np.sin((tt - sp_now["st"]) * 9)))
            bob = int(5 * np.sin(tt * 3 + {"rio": 0, "mio": 1.7, "clerk": 3.1}[k])); step = 7
            if walking: bob = -int(16 * abs(np.sin(tt * 8))); step = 7 if int(tt * 4.5) % 2 else -7
            sprite = spr[(k, step, mo, face[k])]; pos[k] = (x, GY + hop + bob)
            fr.alpha_composite(sprite, (int(x) - 330, int(GY - 330 + hop + bob)))
        for it in items:
            if not (it["show"][0] <= tt < it["show"][1]) or sc != it.get("scene", "in"): continue
            pts = it["kf"]; res = []
            for (t_, p) in pts:
                if p[0] in pos or p[0] in ("mio", "rio", "clerk"):
                    q = pos.get(p[0], (0, GY)); res.append((t_, (q[0] + p[1], q[1] + p[2])))
                else: res.append((t_, (p[1], p[2])))
            xs = track_pos([(t_, q[0]) for t_, q in res], tt); ys = track_pos([(t_, q[1]) for t_, q in res], tt)
            sp = itim[it["img"]]; fr.alpha_composite(sp, (int(xs - 80), int(ys - 80)))
        if sc == "in": fr.alpha_composite(fgin)
        for fx in S.FX:
            t0 = parse(fx[0], T); dur = fx[1]
            if t0 <= tt < t0 + dur and fx[2] in icons:
                ic = icons[fx[2]]; q = min(1, (tt - t0) / .25); w = max(4, int(ic.width * (.6 + .4 * q) * (1 + .08 * np.sin(tt * 12))))
                fr.alpha_composite(ic.resize((w, w)), (fx[3] - w // 2, fx[4] - w // 2))
        if cur and cur.get("icon") and cur["st"] + .2 <= tt < cur["st"] + cur["d"] + .6:
            ic = icons[cur["icon"]]; q = min(1, (tt - cur["st"] - .2) / .3); w = max(4, int(ic.width * q ** .5))
            fr.alpha_composite(ic.resize((w, w)), (790 - w // 2, 560 - w // 2))
        if sp_now and sp_now.get("emo"):
            ic = icons[sp_now["emo"]].resize((130, 130)); q = pos.get(sp_now["who"], (540, GY))[0]; fr.alpha_composite(ic, (int(q) + 120, 580 + int(8 * np.sin(tt * 10))))
        if rec:
            q = min(1, (tt - rec["st"]) / .35); yy = 360 + int((1 - q) * -60)
            rr = recap.copy(); rr.putalpha(rr.getchannel("A").point(lambda v: int(v * q))); fr.alpha_composite(rr, (50, yy))
        elif cur:
            bx = boxes[cur["id"]]; q = max(0, min(1, (tt - cur["st"]) / .6)); arr = np.array(bx)
            if q < 1:
                arr[95:215, int(arr.shape[1] * min(1, q * 2)):, :] = 0; arr[215:, int(arr.shape[1] * max(0, q * 2 - 1)):, :] = 0
            oy = 1330 + (int((1 - (tt - cur["st"]) / .2) * 40) if tt - cur["st"] < .2 else 0)
            fr.alpha_composite(boxe[cur["id"]], (0, oy)); fr.alpha_composite(Image.fromarray(arr), (0, oy))
            if cur.get("follow"):
                s2 = 1 + .05 * np.sin(tt * 8); fw = follow.resize((int(follow.width * s2), int(follow.height * s2))); fr.alpha_composite(fw, (60 - (fw.width - follow.width) // 2, 1160))
        pr.stdin.write(fr.convert("RGB").tobytes())
    pr.stdin.close(); pr.wait(); print(out, "%.1fs" % total)


if __name__ == "__main__":
    main(sys.argv[1])
