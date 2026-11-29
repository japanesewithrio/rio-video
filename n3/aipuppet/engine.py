"""AI-art puppet engine: AI-drawn characters (base/open/blink) + AI backgrounds, moved by code. python3 engine.py script_k1c"""
import asyncio, importlib, os, re, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, "n3", "chibi"))
import scene as SC
from scene import setc
from cut import cut
from engine2 import parse, track_pos
W, H, FPS, SR = 1080, 1920, 30, 48000
V = SC.V; AI = os.path.join(ROOT, "n3", "rio2", "out"); FONTS = SC.FONTS


def prep_char(k, S):
    nt = k == "mio"
    imgs = [cut(os.path.join(AI, f"c_{k}{v}.png"), neutral=nt) for v in ("", "_open", "_blink")]
    bb0 = imgs[0].getbbox(); sc = S.CHAR_H[k] / (bb0[3] - bb0[1]); th = int((bb0[3] - bb0[1]) * sc); out = []
    for i, im in enumerate(imgs):
        bb = im.getbbox(); c = im.crop(bb); s2 = th / c.height
        if i and abs(s2 * c.width - (bb0[2] - bb0[0]) * sc) > 0.25 * (bb0[2] - bb0[0]) * sc: s2 = sc   # proportions drifted: keep base scale
        c = c.resize((int(c.width * s2), int(c.height * s2)), Image.LANCZOS)
        cv = Image.new("RGBA", (int((bb0[2] - bb0[0]) * sc) + 80, th)); cv.alpha_composite(c, ((cv.width - c.width) // 2, th - c.height)); out.append(cv)
    return out


async def make_assets(S, tmp, lines):
    from playwright.async_api import async_playwright
    css = f"@font-face{{font-family:Round;src:url('file://{FONTS}/MPLUSRounded1c-Bold.ttf')}}@font-face{{font-family:My;src:url('file://{FONTS}/NotoSansMyanmar.ttf')}}body{{margin:0;background:transparent;font-family:Round,My}}"
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": W, "height": 360}, device_scale_factor=2)
        for i, L in enumerate(lines):
            tag = {"rio": "#3b6fd8", "mio": "#e0607e", "clerk": "#2aa84a"}[L["who"]]; nm = {"rio": "Rio", "mio": "Mio", "clerk": "店員"}[L["who"]]
            sz = 62 if L["n"] <= 13 else 52
            html = (f"<div style='position:relative;width:1080px;height:360px;background:{'linear-gradient(#000c 55%,#0000)' if getattr(S, 'SUB_TOP', 0) else 'linear-gradient(#0000,#000b 45%)'};'><div style='position:absolute;left:0;right:0;top:{40 if getattr(S, 'SUB_TOP', 0) else 70}px;text-align:center;color:#fff;padding:0 50px;text-shadow:0 3px 10px #000,0 0 5px #000'>"
                    f"<span style='background:{tag};border-radius:14px;padding:2px 22px;font-size:34px'>{nm}</span>"
                    f"<div style='font-family:My;font-size:42px;color:#ffe08a;margin-top:10px;line-height:1.4'>{L['mm']}</div><div style='font-size:{sz}px;line-height:1.5;margin-top:4px'>{L['jp']}</div></div></div>")
            await setc(pg, f"<html><head><style>{css}</style></head><body>{html}</body></html>"); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(150)
            await pg.screenshot(path=os.path.join(tmp, f"sub{i}.png"), omit_background=True); SC.half(os.path.join(tmp, f"sub{i}.png"))
        pg4 = await b.new_page(viewport={"width": W, "height": 800}, device_scale_factor=2)
        async def shot(name, inner, w, h):
            await pg4.set_viewport_size({"width": w, "height": h}); await setc(pg4, f"<html><head><style>{css}</style></head><body>{inner}</body></html>")
            await pg4.evaluate("document.fonts.ready"); await pg4.wait_for_timeout(120); await pg4.screenshot(path=os.path.join(tmp, name + ".png"), omit_background=True); SC.half(os.path.join(tmp, name + ".png"))
        for nm, t in S.ICONS.items():
            await shot("ic_" + nm, f"<div style='width:200px;height:200px;border-radius:100px;background:#fff;border:8px solid #2b2b33;box-sizing:border-box;display:flex;align-items:center;justify-content:center;font-size:100px'>{t}</div>", 200, 200)
        for nm, em in S.ITEMS.items():
            await shot("it_" + nm, f"<div style='font-size:110px;line-height:150px;width:160px;text-align:center'>{em}</div>", 160, 160)
        rows = "".join(f"<div style='display:flex;align-items:center;gap:24px;margin:16px 0'><div style='background:#3fbf7f;color:#fff;border-radius:18px;padding:8px 24px;font-size:52px;white-space:nowrap'>{a}</div><div style='font-family:My;color:#ffe08a;font-size:46px'>{m}</div></div>" for a, m in S.RECAP)
        await shot("recap", f"<div style='margin:20px;width:940px;border:8px solid #fff;border-radius:34px;background:#14224fee;padding:30px 40px;box-sizing:border-box'><div style='color:#fff;font-size:56px;text-align:center'>⭐ きょうの ことば</div>{rows}</div>", 980, 230 + 128 * len(S.RECAP))
        await shot("follow", "<div style='margin:10px;background:#fe2c55;color:#fff;border:8px solid #fff;border-radius:60px;padding:16px 40px;font-size:52px;white-space:nowrap;box-shadow:0 10px 0 #a01a38'>＋ フォロー　Learn with Rio ♡</div>", 1040, 150)
        await b.close()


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
            g = min(3, ref / L["_r"]); L["_x"] = L["_x"] * g; L["_e"] = L["_e"] * g; d = len(L["_x"]) / SR; L["id"] = "L%d" % int(L["v"].split("_")[1])
        else: d = L["d"]
        L["st"], L["d"] = t, d; T[L["id"]] = (t, d); t += d + L.get("gap", .55 if L.get("v") else 0)
    total = t + .8; n = int(total * FPS)
    TR = {sc: {k: [(parse(a, T), x) for a, x in pts] for k, pts in d.items()} for sc, d in S.TRACKS.items()}
    sw = parse(S.SWITCH, T)
    items = [dict(it, kf=[(parse(a, T), p) for a, p in it["kf"]], show=(parse(it["show"][0], T), parse(it["show"][1], T))) for it in S.ITEMS_ANIM]
    scene_at = lambda tt: "out" if tt < sw else "in"
    def cpos(k, tt):
        sc = scene_at(tt)
        if k not in TR[sc]: return None
        pts = TR[sc][k]; return track_pos(pts, tt), (track_pos(pts, tt + .04) - track_pos(pts, tt - .04)) / .08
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
            if c and abs(c[1]) > 40 and tt - last > .3: last = tt; add((rng.standard_normal(int(SR * .05)) * np.exp(-np.arange(int(SR * .05)) / SR * 90) * .05).astype(np.float32), tt)
    mus = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(ROOT, S.MUSIC), "-t", "%.2f" % total, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).copy()[:len(y)]
    vm = np.zeros(len(mus), np.float32)
    for L in S.EP:
        if L.get("v"): vm[int(L["st"] * SR):int((L["st"] + L["d"]) * SR)] = 1
    duck = 1 - .55 * np.convolve(vm, np.ones(SR // 4) / (SR // 4), "same")
    fade = np.minimum(1, np.arange(len(mus)) / SR) * np.minimum(1, (len(mus) - np.arange(len(mus))) / (1.5 * SR)); y[:len(mus)] += mus * .09 * duck * fade
    lines = [L for L in S.EP if L.get("v")]
    asyncio.run(make_assets(S, tmp, [dict(who=L["who"], jp=L["jp"], mm=L["mm"], n=L["n"]) for L in lines]))
    im = lambda f: Image.open(os.path.join(tmp, f)).convert("RGBA")
    bgs = {k: Image.open(os.path.join(AI, f"bg_{k}.png")).convert("RGB").resize((W, H), Image.LANCZOS) for k in ("out", "in")}
    chars = {k: prep_char(k, S) for k in ("rio", "mio", "clerk")}
    subs = {L["id"]: im(f"sub{i}.png") for i, L in enumerate(lines)}
    icons = {k: im("ic_" + k + ".png") for k in S.ICONS}; recap = im("recap.png"); follow = im("follow.png"); itim = {k: im("it_" + k + ".png") for k in S.ITEMS}
    fg = None
    if getattr(S, "COUNTER", None):
        x0, y0, x1, y1 = S.COUNTER; fg = bgs["in"].crop((x0, y0, x1, y1)).convert("RGBA")
    wv = os.path.join(tmp, "a.wav")
    with wave.open(wv, "wb") as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    out = os.path.join(HERE, "out", S.OUT); os.makedirs(os.path.dirname(out), exist_ok=True)
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", str(FPS), "-i", "-", "-i", wv,
                           "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "48000", "-c:a", "aac", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    face = {"rio": 1, "mio": 1, "clerk": -1}; blink_t = {"rio": 1.1, "mio": 2.3, "clerk": 3.4}
    still = os.environ.get('STILL')
    for f in (range(n) if not still else [int(float(still) * FPS)]):
        tt = f / FPS
        cur = next((L for L in lines if L["st"] <= tt < L["st"] + L["d"] + .45), None); sp_now = next((L for L in lines if L["st"] <= tt < L["st"] + L["d"]), None)
        rec = next((e for e in ev if e["kind"] == "recap" and e["st"] <= tt < e["st"] + e["d"]), None)
        a = bgs[scene_at(tt)]
        if abs(tt - sw) < .25: a = Image.blend(bgs["out"], bgs["in"], min(1, max(0, (tt - sw + .25) / .5)))
        # slow camera push on the background
        zoom = 1 + .02 * (tt / total); bw = int(W * zoom); fr = a.resize((bw, int(H * zoom)), Image.BILINEAR).crop(((bw - W) // 2, 0, (bw - W) // 2 + W, H)).convert("RGBA")
        sc = scene_at(tt); pos = {}
        for k in ("rio", "mio", "clerk"):
            c = cpos(k, tt)
            if not c: continue
            x, v = c; walking = abs(v) > 40
            if walking: face[k] = 1 if v > 0 else -1
            mo = 0; hop = 0
            if sp_now and sp_now["who"] == k:
                fi = int((tt - sp_now["st"]) * FPS); e = sp_now["_e"]; mo = int(fi < len(e) and e[fi] > .025); hop = -int(6 * abs(np.sin((tt - sp_now["st"]) * 8)))
            ph = (tt * 4.2) % 1.0
            bob = -int(18 * abs(np.sin(ph * np.pi))) if walking else int(4 * np.sin(tt * 2.4 + {"rio": 0, "mio": 1.7, "clerk": 3.1}[k]))
            ang = (2.6 * np.sin(ph * 2 * np.pi) if walking else .6 * np.sin(tt * 1.7 + 1)) * face[k]
            bl = (tt - blink_t[k]) % 3.6 < .14
            sprite = chars[k][1 if mo else (2 if bl else 0)]
            if face[k] == -1 and not (k == "clerk"): sprite = sprite.transpose(Image.FLIP_LEFT_RIGHT)
            if k == "clerk" and face[k] == 1: sprite = sprite.transpose(Image.FLIP_LEFT_RIGHT)
            pad = 60; cv = Image.new("RGBA", (sprite.width + 2 * pad, sprite.height + 2 * pad)); cv.alpha_composite(sprite, (pad, pad))
            cv = cv.rotate(ang, resample=Image.BICUBIC, center=(cv.width // 2, cv.height - pad))
            feet = S.FEET[sc]; px = int(x - cv.width // 2); py = int(feet - cv.height + pad + hop + bob)
            fr.alpha_composite(cv, (px, py)); pos[k] = (x, feet + hop + bob, sprite.height)
        for it in items:
            if not (it["show"][0] <= tt < it["show"][1]) or sc != it.get("scene", "in"): continue
            res = []
            for (t_, p) in it["kf"]:
                if p[0] in ("mio", "rio", "clerk"):
                    q = pos.get(p[0], (0, S.FEET[sc], 0)); res.append((t_, (q[0] + p[1], q[1] + p[2])))
                else: res.append((t_, (p[1], p[2])))
            xs = track_pos([(t_, q[0]) for t_, q in res], tt); ys = track_pos([(t_, q[1]) for t_, q in res], tt)
            sp = itim[it["img"]]; fr.alpha_composite(sp, (int(xs - 80), int(ys - 80)))
        if sc == "in" and fg is not None:
            fr.alpha_composite(fg, (S.COUNTER[0], S.COUNTER[1]))
        for fx in S.FX:
            t0 = parse(fx[0], T)
            if t0 <= tt < t0 + fx[1] and fx[2] in icons:
                ic = icons[fx[2]]; q = min(1, (tt - t0) / .25); w = max(4, int(ic.width * (.6 + .4 * q) * (1 + .08 * np.sin(tt * 12)))); fr.alpha_composite(ic.resize((w, w)), (fx[3] - w // 2, fx[4] - w // 2))
        if cur and cur.get("icon") and cur["st"] + .2 <= tt < cur["st"] + cur["d"] + .6:
            ic = icons[cur["icon"]]; q = min(1, (tt - cur["st"] - .2) / .3); w = max(4, int(ic.width * q ** .5)); fr.alpha_composite(ic.resize((w, w)), (S.ICON_XY[0] - w // 2, S.ICON_XY[1] - w // 2))
        if sp_now and sp_now.get("emo") and sp_now["who"] in pos:
            px_, py_, hh = pos[sp_now["who"]]; ic = icons[sp_now["emo"]].resize((130, 130)); fr.alpha_composite(ic, (int(px_) + 90, int(py_ - hh) - 20 + int(8 * np.sin(tt * 10))))
        if rec:
            q = min(1, (tt - rec["st"]) / .35); rr = recap.copy(); rr.putalpha(rr.getchannel("A").point(lambda v: int(v * q))); fr.alpha_composite(rr, (50, 330 + int((1 - q) * -60)))
        elif cur:
            bx = subs[cur["id"]].copy(); q = max(0, min(1, (tt - cur["st"] - .05) / .3)); bx.putalpha(bx.getchannel("A").point(lambda v: int(v * q))); fr.alpha_composite(bx, (0, S.SUB_Y))
            if cur.get("follow"): s2 = 1 + .05 * np.sin(tt * 8); fw = follow.resize((int(follow.width * s2), int(follow.height * s2))); fr.alpha_composite(fw, (20, S.SUB_Y + 300))
        if still: fr.convert('RGB').save('/tmp/mk2/still.png'); pr.stdin.close(); pr.wait(); return
        pr.stdin.write(fr.convert("RGB").tobytes())
    pr.stdin.close(); pr.wait(); print(out, "%.1fs" % total)


if __name__ == "__main__":
    main(sys.argv[1])
