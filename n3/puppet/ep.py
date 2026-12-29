"""Puppet anime episode (Ye 11/28): code-drawn Rio & Mio, voice-driven mouths, scripted emotions.
python n3/puppet/ep.py -> n3/puppet/out/puppet_ep1.mp4"""
import asyncio, math, os, re, subprocess, tempfile, wave
import numpy as np
from PIL import Image, ImageFilter
import puppet as P
import fullbody as FB

ROOT, HERE, FPS, SR = P.ROOT, P.HERE, 30, 24000
A = os.path.join(ROOT, "n3/cartoon/assets")
V = os.path.join(ROOT, "n3/gv/out")

HOOK = "ဂျပန်မှာ「月が綺麗ですね」ဆိုတာ<br>တကယ်က ဘာကိုဆိုလိုလဲ သိလား? 🌕"
# who, voice, inner?, shot, jp, mm, expressions {rio:{}, mio:{}} (start) , end-expressions, extra
EP = [
    dict(shot="moon", dur=2.2, mm="ညဘက်… မြစ်ကမ်းနားမှာ 🌙", sfx="twinkle"),
    dict(who="rio", v="pp_01", inner=1, shot="rio", jp="（心《こころ》の声《こえ》）今日《きょう》こそ……言《い》うぞ。",
         mm="(စိတ်ထဲက) ဒီနေ့တော့… ပြောကို ပြောမယ်။", ex={"rio": dict(blush=.6, brow=.2, smile=0, eye=1.05)}),
    dict(who="mio", v="pp_02", shot="two", jp="リオくん、どうしたの？ 顔《かお》、赤《あか》いよ。",
         mm="Rio… ဘာဖြစ်လို့လဲ? မျက်နှာ နီနေတယ်။",
         ex={"rio": dict(blush=1, look=-.2, smile=.1), "mio": dict(worry=.6, brow=.4, look=-.7, tilt=-4, smile=.3)}),
    dict(who="rio", v="pp_03", shot="rio", jp="え、えっと……ミオさん。[月《つき》が、綺麗《きれい》ですね]。",
         mm="အ… ဟို… Mio ရေ… လက… လှလိုက်တာနော်။", ex={"rio": dict(blush=1, sweat=1, look=.5, smile=.2)},
         end={"rio": dict(look=0, smile=.5)}),
    dict(who="mio", v="pp_04", shot="mio", jp="ほんとだ！ まんまるだね〜。", mm="ဟုတ်သားပဲ! ဝိုင်းစက်နေတာပဲ 🌕",
         ex={"mio": dict(lookup=1, smile=1, eye=1.1, tilt=4)}),
    dict(who="rio", v="pp_05", inner=1, shot="rio", jp="（心《こころ》の声《こえ》）……伝《つた》わってない！",
         mm="(စိတ်ထဲက) …နားမလည်ဘူး!", sfx="don",
         ex={"rio": dict(eye=1.25, brow=1, worry=1, wavy=1, sweat=1, blush=.4, shake=1)}),
    dict(who="rio", v="pp_06", shot="two", jp="い、いや、[そうじゃなくて]……ずっと前《まえ》から、その……",
         mm="မ… မဟုတ်ဘူး… ဟိုးအရင်ကတည်းက… အဲ့ဒါ…",
         ex={"rio": dict(blush=1, worry=.8, brow=.6, look=.6, sweat=1, tilt=3), "mio": dict(look=-.6, smile=.4, tilt=-3)}),
    dict(who="mio", v="pp_07", shot="mio", jp="うん？", mm="အင်း?", ex={"mio": dict(tilt=-9, brow=.5, smile=.4, look=-.3)}),
    dict(who="rio", v="pp_08", shot="rio", jp="……す、すき……", mm="…ချ… ချစ်…",
         ex={"rio": dict(blush=1.4, shut=1, worry=.6, brow=.5, tilt=-3)}, post=.3),
    dict(who="mio", v="pp_09", shot="mio", jp="[すき焼《や》き]？ いいね！ 今度《こんど》一緒《いっしょ》に食《た》べに行《い》こう！",
         mm="Sukiyaki လား? ကောင်းသားပဲ! နောက်တစ်ခါ အတူတူ သွားစားရအောင်! 🍲", ex={"mio": dict(happy=1, smile=1, blush=.5, bounce=1)}),
    dict(who="rio", v="pp_10", inner=1, shot="rio", jp="（心《こころ》の声《こえ》）……すき焼《や》きじゃない……。",
         mm="(စိတ်ထဲက) …Sukiyaki မဟုတ်ဘူးကွာ…", sfx="fall", ex={"rio": dict(droop=1, eye=.8, lookup=-.8, worry=1, brow=.3, nod=10, wavy=1, smile=0)}, post=.4),
    dict(who="mio", v="pp_11", shot="mio", jp="……でも、月《つき》、ほんとに綺麗《きれい》だね。",
         mm="…ဒါပေမဲ့ လက တကယ် လှတယ်နော်။", ex={"mio": dict(eye=.95, lookup=-.6, look=-.3, blush=1.1, smile=.8, tilt=-5)},
         end={"mio": dict(look=-.8, lookup=-.2, eye=1)}),
    dict(who="rio", v="pp_12", shot="rio", jp="……うん。", mm="…အင်း။", ex={"rio": dict(eye=1.2, brow=.8, blush=.6, smile=0)},
         end={"rio": dict(eye=.9, brow=0, blush=1.2, smile=1)}, post=.5),
    dict(shot="two_up", dur=3.0, mm="", ex={"rio": dict(lookup=1, smile=.9, blush=1), "mio": dict(lookup=1, smile=.9, blush=1)}),
]
RECAP = ("月《つき》が綺麗《きれい》ですね",
         [("月が綺麗ですね", "\"ချစ်တယ်\" ကို ကဗျာဆန်ဆန် ပြောတဲ့နည်း 🌕"),
          ("今日《きょう》こそ", "ဒီနေ့တော့ သေချာပေါက်"),
          ("〜じゃなくて", "…မဟုတ်ဘဲ"),
          ("食《た》べに行《い》こう", "သွားစားရအောင်")])


OUT = "puppet_ep1.mp4"
MUSIC = "n3/snd/out/bgm_wholesome.mp3"
SWAY = 0
AMB = None
TABLE = False
BIG = False         # bigger picture, subtitles and hiragana (Ye 12/29)
FULL_FIT = (112, .6)   # (y, scale) of full-body figures in two-shots
FULL = None          # e.g. {"rio": "myanmar", "mio": "myanmar"}: full-body figures
LEFT_ARM = {"box", "wave", "clap", "haul", "belly"}
RIGHT_ARM = {"bag", "bags", "fan", "glass", "spoon", "scratch", "facepalm", "thumb", "point_self", "phone_ear", "slip", "wallet", "juice", "box", "shh", "phone_out", "clap", "point", "haul", "chicken", "hide", "belly"}
BG = {"two": ("pp_bg_night.png", 4), "cu": ("pp_bg_night.png", 9), "moon": "pp_moon.png"}
LN = "stroke='#3b2a24' stroke-linejoin='round' stroke-linecap='round'"

GRAN = dict(P.MIO, skin="#f3d3bf", shade="#e2b9a3", hair="#c9c9d2", hair2="#e6e6ee", brow="#8a8a92", cloth="#cfe3d4", cloth2="#a8c4b0", blouse="#c9bfe6", gran=True)
GIRL = dict(P.MIO, skin="#fbe3d2", shade="#f0c4ad", hair="#26222e", hair2="#4a4560", brow="#2a2330", cloth="#ffd9a0", cloth2="#e8bb78", style="casual", girl=True)
RIO_DATE = dict(P.RIO, jacket="#8a2f3c")
STAFF = dict(P.RIO, skin="#d9a47c", shade="#c08a62", hair="#26222e", hair2="#3a3544", brow="#2a2330", style="casual", cloth="#2c3a5c", cloth2="#1f2a45", dad=True)
def cap_svg(x, y, sc):
    return ("<g transform='translate(%.1f %.1f) scale(%.3f)'><path d='M -105 -40 Q -100 -150 0 -150 Q 100 -150 105 -40 L 105 -20 Q 0 -45 -105 -20 Z' fill='#243456' stroke='#3b2a24' stroke-width='6'/>"
            "<path d='M -118 -22 Q 0 -60 118 -22 L 118 -4 Q 0 -36 -118 -4 Z' fill='#162038' stroke='#3b2a24' stroke-width='5'/><circle cx='0' cy='-96' r='20' fill='#f2c200' stroke='#3b2a24' stroke-width='4'/></g>") % (x, y, sc)
PH = [0.0, 1.0, 0.0]   # run phase, run strength, pant
def _run_legs(c, pants, shoe, t, step=0):
    s = ""; ph, k, pant = PH
    for side in (-1, 1):
        psi = ph + (0 if side < 0 else math.pi)
        up = max(0, math.sin(psi)) * k; lift = up * 165
        x = 55 * side + up * 12 * side; h = 430 - lift
        s += "<rect x='%d' y='560' width='86' height='%d' rx='30' fill='%s' %s/>" % (x - 43, h, pants, LN)
        if up > .15:
            s += "<ellipse cx='%d' cy='%d' rx='46' ry='30' fill='%s' %s/>" % (x, 560 + h - 70, pants, LN)
        sc = 1 + .25 * up
        s += "<ellipse cx='%d' cy='%d' rx='%d' ry='%d' fill='%s' %s/>" % (x + 10 * side, 1010 - lift, 56 * sc, 26 * sc, shoe, LN)
    return s
def _run_arm(c, side, sleeve, t, swing=0):
    ph, k, pant = PH; sx = 122 * side
    if pant > 0:
        el = (sx + 40 * side, 360 + 40 * pant); wr = (sx * .85, 360 + 160 * pant + 5 * math.sin(t * 9))
        return FB.limb(((sx, 220), el, wr), sleeve) + FB.hand(c, wr[0], wr[1] + 10, 0, side)
    psi = ph + (math.pi if side < 0 else 0); p = math.sin(psi) * k
    el = (sx + 52 * side, 345)
    wy = 350 - 130 * max(-.25, p) - (0 if p > -.25 else (p + .25) * 120)
    wr = (sx + (18 + 20 * (1 - max(0, p))) * side, wy)
    return FB.limb(((sx, 220), el, wr), sleeve) + FB.hand(c, wr[0], wr[1] + 10, 0, side)
def card_svg(lt):
    k = min(1, lt / .6); k = 1 - (1 - k) ** 3
    x = -140 + (590 + 140) * k; y = 560 + (330 - 560) * k; rot = -22 + 8 * k
    sh = 0
    if lt > .65: sh = 7 * math.sin(lt * 60) * math.exp(-(lt - .65) * 4)
    w = 330; h = w * .63; col = "#2fa86a"
    o = "<g transform='translate(%.1f %.1f) rotate(%.1f)'>" % (x + sh, y, rot)
    o += "<rect x='%d' y='%d' width='%d' height='%d' rx='18' fill='%s' %s/>" % (-w / 2, -h / 2, w, h, col, LN + " stroke-width='5'")
    o += "<rect x='%d' y='%d' width='%d' height='%d' rx='18' fill='#fff' opacity='.18'/><circle cx='%d' cy='%d' r='34' fill='#fff'/>" % (-w / 2, -h / 2, w, h * .38, -w / 2 + 62, -h / 2 + 58)
    o += "<text x='%d' y='%d' font-size='44' fill='%s' text-anchor='middle' font-family='Noto Sans CJK JP' font-weight='bold'>R</text>" % (-w / 2 + 62, -h / 2 + 72, col)
    o += "<text x='%d' y='%d' font-size='26' fill='#fff' text-anchor='end' font-family='Noto Sans CJK JP' font-weight='bold'>Rio Card</text>" % (w / 2 - 20, h / 2 - 22)
    o += "<text x='%d' y='%d' font-size='24' fill='#fff' font-family='Noto Sans CJK JP' font-weight='bold'>ICカード</text></g>" % (-w / 2 + 24, h / 2 - 22)
    if lt > .65:
        o += "<rect width='1080' height='608' fill='#e03a3a' opacity='%.2f'/>" % (.28 * abs(math.sin((lt - .65) * 12)) * math.exp(-(lt - .65) * 1.2))
    return o
def run_scene(ev, lt, t, p, raw):
    """Front view: Rio runs toward the camera on the road (world layers rush out of the vanishing point)."""
    STOP = ev.get("stop", ev["d"] - 1.2)
    run = min(1, lt / .3) * (1 if lt < STOP else max(0, 1 - (lt - STOP) / .6))
    pant = 0 if lt < STOP + .3 else min(1, (lt - STOP - .3) / .4)
    ph = 2 * math.pi * 2.3 * .85 * min(lt, STOP + .3)
    PH[0], PH[1], PH[2] = ph, run, pant
    cam = .35 * min(lt, STOP + .6) * (.3 + .7 * run)
    breath = math.sin(t * 7.5)
    p = dict(p); p.update(tilt=3 * math.sin(ph) * run, nod=6 * pant, bow=.45 * pant)
    if ev.get("runface") is None:
        p.update(eye=1.1, brow=.7 * run + .4 * pant, worry=.4 * run + .6 * pant, sweat=1, smile=.05, wide=.7)
        p["mouth"] = max(p.get("mouth", 0), (.45 + .4 * abs(math.sin(ph)) * run) if pant == 0 else .5 + .35 * (breath * .5 + .5))
    bob = abs(math.sin(ph)) * 24 * run
    lean = 4 * run * math.sin(ph) * .6
    u = min(1, lt / STOP); u = u * u * (3 - 2 * u) * .35 + u * .65
    sc = .2 + .27 * u ** 1.1; foot = 482 + (590 - 482) * u ** 1.1
    old = FB.legs, FB.arm_down; FB.legs, FB.arm_down = _run_legs, _run_arm
    try:
        chars = ("<g transform='translate(0 %.1f) rotate(%.2f 540 %.0f)'>" % (-bob * sc / .44 + 3 * pant * breath, lean, foot)) + char(ev.get("rio_style") or dict(P.RIO, style="casual"), 540, foot - 1010 * sc, sc, p, t, "") + "</g>"
    finally:
        FB.legs, FB.arm_down = old
    fx = ""
    for i in range(14):
        ang = i * 2 * math.pi / 14 + .2; d = (t * 1.6 + i * .37) % 1
        r0 = 120 + d * 520; r1 = r0 + 40 + d * 120
        fx += "<line x1='%.0f' y1='%.0f' x2='%.0f' y2='%.0f' stroke='#fff' stroke-width='5' stroke-linecap='round' opacity='%.2f'/>" % (
            540 + r0 * math.cos(ang) * 1.5, 250 + r0 * math.sin(ang), 540 + r1 * math.cos(ang) * 1.5, 250 + r1 * math.sin(ang), .55 * run * (1 - d * .4))
    fx += "<ellipse cx='540' cy='%.0f' rx='%d' ry='%d' fill='#000' opacity='.2'/>" % (foot, (270 * sc) - 30 * sc * abs(math.sin(ph)) * run, 30 * sc)
    if pant > 0:
        for i in range(3):
            d = (t * 1.1 + i / 3) % 1
            fx += "<path d='M %d %d q 10 16 0 26 q -12 -10 0 -26 z' fill='#8fd3ff' stroke='#3b8ab8' stroke-width='3' opacity='%.2f' transform='translate(0 %.0f)'/>" % (440 + i * 90, 150, pant * (1 - d), d * 60)
    svg = "<svg style='position:absolute;left:0;top:0' xmlns='http://www.w3.org/2000/svg' width='1080' height='608' viewBox='0 0 1080 608'>%s%s%s%s</svg>" % (P.DEFS, FB.PAT, fx, chars)
    def layer(off):
        q = (cam + off) % 1; s2 = 1 + q * 1.1; op = (0 if ev.get('nolayers') else 1) * min(1, q / .12) * min(1, (1 - q) / .25) * (1 - min(1, max(0, (lt - STOP) / .7)))
        return "<img src='file://%s' style='position:absolute;left:0;top:0;width:1080px;height:608px;transform-origin:540px 250px;transform:scale(%.3f);opacity:%.2f'>" % (raw, s2, op)
    sh = math.sin(t * 40) * 2.5 * run
    return ("<div style='position:absolute;inset:0;transform:translate(%.1fpx,%.1fpx) scale(1.03)'><img src='file://%s' style='position:absolute;left:0;top:0;width:1080px;height:608px'>%s%s%s</div>"
            % (sh, abs(sh), raw, layer(0), layer(.5), svg))

DAD = dict(P.RIO, skin="#d9a47c", shade="#c08a62", hair="#6d6d73", hair2="#9a9aa2", brow="#4a4a50", jacket="#6b4f3a", dad=True)
SLEEVE = {("rio", "myanmar"): "#2c3550", ("mio", "myanmar"): "#f7c6d0"}
def arm(c, sh, el, hd, front=False, fist=None, osc=0):
    """sleeve from shoulder (sh) via elbow (el) to hand (hd); hand drawn on top."""
    cl = SLEEVE.get((c["kind"], (FULL or {}).get(c["kind"])), c["cloth"])
    if c.get("jacket") and (FULL or {}).get(c["kind"]) == "myanmar":
        cl = c["jacket"]
    hx, hy = hd[0], hd[1] + osc
    d = "M %d %d Q %d %d %d %d" % (sh[0], sh[1], el[0], el[1], hx, hy)
    s = "<path d='%s' fill='none' %s stroke-width='60'/>" % (d, LN)
    s += "<path d='%s' fill='none' stroke='%s' stroke-width='53' stroke-linecap='round'/>" % (d, cl)
    if fist is None:            # mitten hand pointing away from the elbow
        ang = math.degrees(math.atan2(-(hx - el[0]), hy - el[1]))
        side = 1 if sh[0] > 0 else -1
        s += FB.hand(c, hx, hy, ang, side)
    else:
        s += "<circle cx='%d' cy='%d' r='27' fill='%s' %s stroke-width='3.5'/>" % (hx, hy, c["skin"], LN)
    if fist == "thumb":
        s += "<rect x='%d' y='%d' width='16' height='34' rx='8' fill='%s' %s stroke-width='3.5'/>" % (hx - 8, hy - 52, c["skin"], LN)
    if fist == "point":
        s += "<rect x='%d' y='%d' width='40' height='14' rx='7' fill='%s' %s stroke-width='3'/>" % (hx - 54, hy - 10, c["skin"], LN)
    if fist == "palm":
        for k in range(4):
            s += "<rect x='%d' y='%d' width='13' height='40' rx='6' fill='%s' %s stroke-width='3'/>" % (hx - 28 + k * 14, hy - 56, c["skin"], LN)
    return s

def drum(x, y, r):
    """a fried-chicken drumstick"""
    return ("<g transform='translate(%d %d) rotate(%d)'><rect x='-6' y='22' width='12' height='34' rx='5' fill='#fbf3e4' %s stroke-width='3'/>"
            "<circle cx='-8' cy='58' r='8' fill='#fbf3e4' %s stroke-width='3'/><circle cx='8' cy='58' r='8' fill='#fbf3e4' %s stroke-width='3'/>"
            "<ellipse cx='0' cy='0' rx='30' ry='34' fill='#c9782f' %s stroke-width='3.5'/>"
            "<path d='M -14 -14 q 6 -6 12 0 M 4 4 q 6 -6 12 0 M -12 14 q 6 -6 12 0' stroke='#9a5420' stroke-width='3' fill='none'/></g>") % (x, y, r, LN, LN, LN, LN)


def arms(c, pose, t):
    o = math.sin(t * 14) * 10
    if pose == "scratch":      # hand scratching the side of the head
        return arm(c, (150, 230), (250, 120), (118, -70), osc=o)
    if pose == "facepalm":     # hand over the eyes
        return arm(c, (150, 230), (170, 140), (20, -5), fist="palm")
    if pose == "thumb":
        return arm(c, (150, 230), (215, 320), (110, 170), fist="thumb")
    if pose == "point_self":
        return arm(c, (150, 230), (170, 380), (50, 290), fist="point")
    if pose == "wave":
        return arm(c, (-150, 230), (-240, 150), (-210, 10), fist="palm", osc=o * .6)
    if pose == "fan":          # fanning the mouth (too spicy!)
        o2 = math.sin(t * 26) * 22
        return arm(c, (150, 230), (220, 230), (70 + o2, 90), fist="palm")
    if pose == "glass":        # holding out a glass of water
        a = arm(c, (150, 230), (230, 300), (180, 210))
        return a + ("<rect x='150' y='120' width='54' height='80' rx='8' fill='#cfe9ff' opacity='.9' %s stroke-width='3'/>"
                    "<rect x='154' y='150' width='46' height='46' rx='6' fill='#8fc8f5' opacity='.8'/>" % LN) + \
            "<circle cx='180' cy='210' r='27' fill='%s' %s stroke-width='3.5'/>" % (c["skin"], LN)
    if pose == "spoon":        # spoon up to the mouth
        a = arm(c, (150, 230), (200, 300), (60, 150))
        return a + "<path d='M 60 150 L 14 92' stroke='#b9bfc8' stroke-width='9' stroke-linecap='round'/><ellipse cx='10' cy='86' rx='16' ry='11' fill='#d7dce3' %s stroke-width='2'/>" % LN + \
            "<circle cx='60' cy='150' r='27' fill='%s' %s stroke-width='3.5'/>" % (c["skin"], LN)
    if pose == "point":        # pointing toward the viewer / the other person
        return arm(c, (150, 230), (230, 250), (190, 140), fist="point")
    if pose == "phone_ear":    # holding a phone to the right ear
        a = arm(c, (150, 230), (215, 170), (112, 20))
        return a + "<rect x='92' y='-62' width='34' height='70' rx='8' fill='#2f3440' %s stroke-width='3'/>" % LN + \
            "<circle cx='%d' cy='%d' r='27' fill='%s' %s stroke-width='3.5'/>" % (112, 20, c["skin"], LN)
    if pose == "slip":         # holding up a delivery notice slip
        a = arm(c, (150, 230), (215, 330), (120, 205))
        return a + ("<g transform='rotate(-8 105 150)'><rect x='55' y='90' width='100' height='124' rx='6' fill='#fffdf4' %s stroke-width='3'/>"
                    "<rect x='55' y='90' width='100' height='28' rx='6' fill='#f2b233'/>"
                    "<text x='105' y='148' font-size='26' text-anchor='middle' fill='#333' font-family='Noto Sans CJK JP' font-weight='bold'>不在票</text>"
                    "<path d='M 70 166 h 70 M 70 182 h 70 M 70 198 h 44' stroke='#999' stroke-width='4'/></g>" % LN) + \
            "<circle cx='120' cy='208' r='27' fill='%s' %s stroke-width='3.5'/>" % (c["skin"], LN)
    if pose == "wallet":       # holding up a small black wallet (frost when it came out of the freezer)
        a = arm(c, (150, 230), (215, 330), (125, 205))
        return a + ("<g transform='rotate(-8 112 160)'><rect x='57' y='118' width='112' height='80' rx='12' fill='#22242c' %s stroke-width='4'/>"
                    "<path d='M 57 142 h 112' stroke='#4a4e5c' stroke-width='5'/><circle cx='148' cy='160' r='9' fill='#f2c200'/>"
                    "<path d='M 64 118 q 14 16 28 2 q 14 18 30 2 q 16 14 40 0' stroke='#dff4ff' stroke-width='9' fill='none' stroke-linecap='round'/></g>" % LN) + \
            "<circle cx='125' cy='208' r='27' fill='%s' %s stroke-width='3.5'/>" % (c["skin"], LN)
    if pose == "juice":        # a melted, dripping ice cream cup
        a = arm(c, (150, 230), (215, 330), (125, 215))
        d = (t * 90) % 90
        return a + ("<path d='M 82 130 h 88 l -12 84 h -64 z' fill='#fdfaf4' %s stroke-width='4'/>"
                    "<ellipse cx='126' cy='130' rx='46' ry='12' fill='#ffc2d4' %s stroke-width='3'/>"
                    "<path d='M 90 132 q 4 46 12 4 M 150 134 q 6 62 14 0' fill='#ffc2d4' stroke='#e58aa6' stroke-width='3'/>"
                    "<ellipse cx='162' cy='%.0f' rx='7' ry='11' fill='#ffc2d4'/>" % (LN, LN, 190 + d)) + \
            "<circle cx='125' cy='215' r='27' fill='%s' %s stroke-width='3.5'/>" % (c["skin"], LN)
    if pose == "box":          # holding a parcel with both hands
        a = arm(c, (-150, 230), (-210, 290), (-95, 220)) + arm(c, (150, 230), (210, 290), (95, 220))
        return a + ("<rect x='-100' y='130' width='200' height='140' rx='8' fill='#c99a62' %s stroke-width='4'/>"
                    "<rect x='-18' y='130' width='36' height='140' fill='#e6c79a'/>"
                    "<rect x='30' y='220' width='54' height='34' fill='#fffdf4' %s stroke-width='2'/>" % (LN, LN)) + \
            "".join("<circle cx='%d' cy='220' r='27' fill='%s' %s stroke-width='3.5'/>" % (x, c["skin"], LN) for x in (-100, 100))
    if pose == "shh":          # index finger on the lips
        a = arm(c, (150, 230), (150, 230), (24, 150))
        return a + "<rect x='14' y='62' width='16' height='70' rx='8' fill='%s' %s stroke-width='3'/>" % (c["skin"], LN)
    if pose == "phone_out":    # phone held up in front (panicking)
        o2 = math.sin(t * 30) * 4
        a = arm(c, (150, 230), (190, 330), (80 + o2, 190))
        return a + "<rect x='%d' y='120' width='46' height='82' rx='9' fill='#ff7aa8' %s stroke-width='3'/>" % (58 + o2, LN) + \
            "<circle cx='%d' cy='190' r='27' fill='%s' %s stroke-width='3.5'/>" % (80 + o2, c["skin"], LN)
    if pose in ("bag", "bags"):   # garbage bag(s) in the right hand
        a = arm(c, (150, 230), (225, 200), (190, 150))
        bg = lambda x, y, col: ("<path d='M %d %d c -46 -4 -62 70 -42 110 c 18 30 84 30 100 0 c 20 -40 2 -108 -38 -112 l 6 -22 l -22 8 l 6 16 Z' fill='%s' fill-opacity='.85' %s stroke-width='3'/>" % (x, y, col, LN))
        out = a + bg(190, 165, "#e9ecf4")
        if pose == "bags":
            out = bg(130, 185, "#f4e9a8") + out + bg(250, 190, "#a9c6ee")
        return out + "<circle cx='190' cy='150' r='27' fill='%s' %s stroke-width='3.5'/>" % (c["skin"], LN)
    if pose == "belly":        # both hands on the tummy
        o3 = math.sin(t * 8) * 6
        return arm(c, (-150, 230), (-170, 340), (-55, 330 + o3)) + arm(c, (150, 230), (170, 340), (55, 330 - o3))
    if pose == "haul":         # salad in one hand, a pile of junk food in the other
        a = arm(c, (-150, 230), (-230, 320), (-200, 200)) + arm(c, (150, 230), (230, 320), (200, 200))
        sal = ("<path d='M -262 150 h 124 l -12 50 h -100 z' fill='#fdfdf8' %s stroke-width='3'/>"
               "<ellipse cx='-200' cy='150' rx='64' ry='16' fill='#dff0c8' opacity='.9' %s stroke-width='3'/>"
               "<circle cx='-225' cy='145' r='14' fill='#7cc24a'/><circle cx='-195' cy='140' r='15' fill='#5fae3a'/>"
               "<circle cx='-170' cy='146' r='12' fill='#e8463c'/>") % (LN, LN)
        junk = (drum(170, 120, -20) + drum(225, 135, 25) +
                "<rect x='150' y='160' width='70' height='44' rx='6' fill='#fff' %s stroke-width='3'/>"
                "<path d='M 150 175 h 70' stroke='#f29bb5' stroke-width='9'/><circle cx='185' cy='166' r='7' fill='#e8463c'/>"
                "<rect x='222' y='110' width='34' height='92' rx='8' fill='#ff8a3d' %s stroke-width='3'/>"
                "<rect x='222' y='130' width='34' height='22' fill='#fff' opacity='.8'/>") % (LN, LN)
        return a + sal + junk + "<circle cx='-200' cy='200' r='27' fill='%s' %s stroke-width='3.5'/><circle cx='200' cy='200' r='27' fill='%s' %s stroke-width='3.5'/>" % (c["skin"], LN, c["skin"], LN)
    if pose == "chicken":      # munching fried chicken
        o4 = abs(math.sin(t * 7)) * 18
        a = arm(c, (150, 230), (210, 300), (70, 160 - o4))
        return a + drum(52, 110 - o4, -35) + "<circle cx='70' cy='%d' r='27' fill='%s' %s stroke-width='3.5'/>" % (160 - o4, c["skin"], LN)
    if pose == "hide":         # hiding the chicken behind the back
        return drum(205, 300, 30)
    if pose == "clap":
        g = abs(math.sin(t * 12)) * 26
        return arm(c, (-150, 230), (-190, 300), (-24 - g, 150)) + arm(c, (150, 230), (190, 300), (24 + g, 150))
    return ""

DEF = dict(tears=0, shut=0, mouth=0, wide=.5, smile=.4, eye=1, happy=0, look=0, lookup=0, brow=0, worry=0, blush=0, nod=0, tilt=0,
           sweat=0, wavy=0, droop=0, pale=0, bounce=0, shake=0, bow=0, spark=0, spin=0, hearts=0)


# ---- small additions to the puppet drawing: look up, wavy panic mouth, droop ----
_eye, _mouth = P.eye, P.mouth
def eye(x, side, c, openv, happy, look, lookup=0, shut=0):
    if shut:     # > <  tightly shut (shy / embarrassed)
        d = 1 if side < 0 else -1
        return ("<path d='M %d -12 L %d 2 L %d 14' stroke='#2a1a14' stroke-width='7' fill='none' stroke-linecap='round' stroke-linejoin='round'/>"
                % (x - 22 * d, x + 18 * d, x - 22 * d))
    s = _eye(x, side, c, openv, happy, look)
    return s if not lookup or happy > .5 else s.replace("cy='3' rx='19'", "cy='%.1f' rx='19'" % (3 - 9 * lookup)).replace(
        "cy='5' rx='8'", "cy='%.1f' rx='8'" % (5 - 9 * lookup))
def mouth(openv, wide, smile, c, wavy=0):
    if wavy and openv < .1:
        return "<path d='M -20 0 q 5 -6 10 0 t 10 0 t 10 0 t 10 0' stroke='#7a3b32' stroke-width='5' fill='none' stroke-linecap='round'/>"
    return _mouth(openv, wide, smile, c)


def head(c, p):
    if c.get("gran") or c.get("girl"):     # not Mio's long hair
        c = dict(c, kind="rio")
    s = P.head(c, p)
    if c.get("girl"):    # black bob with two low pigtails, red ties, eyelashes
        s = ("<path d='M -118 -40 C -150 40 -150 120 -128 190 C -112 196 -100 170 -104 130 L -104 10 Z' fill='%s' stroke='#3b2a24' stroke-width='3.5'/>"
             "<path d='M 118 -40 C 150 40 150 120 128 190 C 112 196 100 170 104 130 L 104 10 Z' fill='%s' stroke='#3b2a24' stroke-width='3.5'/>"
             "<circle cx='-112' cy='60' r='11' fill='#e0405a' stroke='#8a2030' stroke-width='3'/><circle cx='112' cy='60' r='11' fill='#e0405a' stroke='#8a2030' stroke-width='3'/>") % (c["hair"], c["hair"]) + s
    if c.get("gran"):
        s = ("<circle cx='0' cy='-140' r='40' fill='%s' stroke='#3b2a24' stroke-width='3.5'/>"
             "<path d='M -22 -150 q 22 -14 44 0 M -26 -132 q 26 -14 52 0' stroke='#9a9aa4' stroke-width='3' fill='none'/>"
             "<rect x='-30' y='-112' width='60' height='9' rx='4' fill='#b54a62'/>") % c["hair"] + s
    # re-draw eyes with look-up, and mouth variants, by replacing the generated pieces
    s = s.replace(_eye(-50, -1, c, p["eye"], p["happy"], p["look"]), eye(-50, -1, c, p["eye"], p["happy"], p["look"], p["lookup"], p.get("shut", 0)))
    s = s.replace(_eye(50, 1, c, p["eye"], p["happy"], p["look"]), eye(50, 1, c, p["eye"], p["happy"], p["look"], p["lookup"], p.get("shut", 0)))
    s = s.replace(_mouth(p["mouth"], p["wide"], p["smile"], c), mouth(p["mouth"], p["wide"], p["smile"], c, p["wavy"]))
    if FULL and FULL.get(c["kind"]) == "myanmar" and c["kind"] == "mio" and not c.get("gran") and not c.get("girl"):
        s += FB.padauk(-88, -96)
    if c.get("girl"):
        s += ("<path d='M -80 -14 l -12 -8 M -76 -2 l -14 -2 M 80 -14 l 12 -8 M 76 -2 l 14 -2' stroke='#26222e' stroke-width='4' stroke-linecap='round'/>"
              "<path d='M -30 -128 q 30 -20 60 0' stroke='#e0405a' stroke-width='9' fill='none' stroke-linecap='round'/>")
    if p.get("tears"):
        s += "".join("<path d='M %d 24 q -10 40 0 70 q 10 -30 0 -70 Z' fill='#8fd0ff' stroke='#4a9ad8' stroke-width='3' opacity='.9'/>" % x for x in (-62, 62))
    if c.get("gran"):   # wrinkles, soft cheeks, small round glasses
        s += ("<path d='M -86 -6 q -10 8 0 16 M 86 -6 q 10 8 0 16 M -70 70 q 8 6 18 2 M 70 70 q -8 6 -18 2' stroke='#b58f7c' stroke-width='3.5' fill='none' stroke-linecap='round'/>"
              "<circle cx='-50' cy='4' r='30' fill='none' stroke='#7a6a60' stroke-width='4'/><circle cx='50' cy='4' r='30' fill='none' stroke='#7a6a60' stroke-width='4'/>"
              "<path d='M -20 2 Q 0 -4 20 2' stroke='#7a6a60' stroke-width='4' fill='none'/>")
    if c.get("dad"):    # glasses, moustache, a few wrinkles
        s += ("<circle cx='-50' cy='4' r='34' fill='#cfe6ff' fill-opacity='.18' stroke='#2a2a30' stroke-width='6'/>"
              "<circle cx='50' cy='4' r='34' fill='#cfe6ff' fill-opacity='.18' stroke='#2a2a30' stroke-width='6'/>"
              "<path d='M -16 0 Q 0 -8 16 0 M -84 0 L -104 -6 M 84 0 L 104 -6' stroke='#2a2a30' stroke-width='6' fill='none' stroke-linecap='round'/>"
              "<path d='M -38 -12 l 14 -10' stroke='#fff' stroke-width='5' opacity='.8' stroke-linecap='round'/>"
              "<path d='M -40 64 Q -20 52 0 60 Q 20 52 40 64 Q 20 72 0 66 Q -20 72 -40 64 Z' fill='%s' stroke='#3b2a24' stroke-width='2.5'/>"
) % c["hair"]
    if p.get("pale"):   # face drains of colour
        s += "<path d='M -104 -40 C -106 -128 106 -128 104 -40 L 100 30 C 92 92 42 126 0 134 C -42 126 -92 92 -100 30 Z' fill='#cfe0ff' opacity='%.2f'/>" % (.55 * p["pale"])
        s += "".join("<line x1='%d' y1='-70' x2='%d' y2='-30' stroke='#5b6aa8' stroke-width='5' opacity='.8'/>" % (x, x) for x in (-80, -62, -44, -26, 26, 44, 62, 80))
    if p["droop"]:      # gloomy vertical lines on the forehead
        s += "".join("<line x1='%d' y1='-50' x2='%d' y2='-26' stroke='#5b6aa8' stroke-width='4' opacity='.7'/>" % (x, x) for x in (-70, -56, -42, 42, 56, 70))
    return s


def char(c, x, y, sc, p, t, pose=""):
    bob = math.sin(t * 2.1 + x) * 2.5 + p["bounce"] * abs(math.sin(t * 9)) * 7
    sx = p["shake"] * math.sin(t * 60) * 4
    rot = p["tilt"] + math.sin(t * .9 + x) * 1.2
    bow = p.get("bow", 0)
    s = "<g transform='translate(%.1f %.1f) scale(%.3f)'>" % (x + sx, y + bob + bow * 70, sc)
    s += "<g transform='rotate(%.2f 0 460)'>" % (bow * 8)
    if p.get("spin"):                      # twirl: squash horizontally through a half turn
        s += "<g transform='scale(%.3f 1)'>" % (math.cos(p["spin"] * math.pi * 2))
    if FULL:
        st = c.get("style") or FULL[c["kind"]]
        walk = p.get("walk", 0)
        s += FB.outfit(c, st, t + walk, arms=(pose not in LEFT_ARM, pose not in RIGHT_ARM))
    else:
        s += P.body(c)
    if c.get("cape"):      # salon cutting cape
        s += "<path d='M -52 148 Q 0 178 52 148 C 150 190 240 320 262 520 L -262 520 C -240 320 -150 190 -52 148 Z' fill='#dfe9f5' %s stroke-width='4'/><path d='M -90 230 L -130 500 M 90 230 L 130 500' stroke='#b9c9dd' stroke-width='6' fill='none'/>" % LN
        pose = ""
    s += "<g transform='rotate(%.2f 0 120) translate(0 %.1f)'>%s</g>" % (rot + bow * 4, p["nod"] + bow * 45, head(c, p))
    s += arms(c, pose, t)
    if p.get("spin"):
        s += "</g>"
    if p.get("hearts"):
        for k, hx in enumerate((-150, 150, -110)):
            hy = -150 - ((t * 60 + k * 50) % 120)
            s += ("<path d='M %d %d c -14 -18 -40 -2 -20 18 l 20 18 l 20 -18 c 20 -20 -6 -36 -20 -18 Z' fill='#ff7d9c' opacity='.85' %s stroke-width='2'/>"
                  % (hx, hy, LN))
    if p.get("spark"):
        for k, (sx2, sy2) in enumerate(((-170, -120), (175, -90), (-150, 40), (160, 60))):
            a2 = .5 + .5 * math.sin(t * 8 + k * 1.7)
            s += ("<path d='M %d %d l 6 -16 l 6 16 l 16 6 l -16 6 l -6 16 l -6 -16 l -16 -6 Z' fill='#ffe066' opacity='%.2f'/>"
                  % (sx2, sy2, .35 + .65 * a2))
    return s + "</g></g>"


def rio_c(ev):
    c = RIO_DATE if ev.get("date") else P.RIO
    return dict(c, buzz=ev.get("buzz"), cape=ev.get("cape")) if ev.get("buzz") or ev.get("cape") else c


def lerp(a, b, k):
    return {key: a.get(key, 0) + (b.get(key, a.get(key, 0)) - a.get(key, 0)) * k for key in set(a) | set(b)}


def ruby(s):
    s = re.sub(r"([一-龯々]+)《(.+?)》", r"<ruby>\1<rt>\2</rt></ruby>", s)
    return re.sub(r"\[(.+?)\]", r"<span class='pill'>\1</span>", s)


def _dur(path):
    w = wave.open(path); return w.getnframes() / w.getframerate()


def env_of(path, n):
    e, x, sr = P.rms_env(path, n)
    return e, x


def plan():
    t, evs, rec = 0.2, [], None
    for L in EP:
        if L.get("outro") and rec is None:
            rec = dict(shot="recap", st=t, d=5.5); evs.append(rec); t += 5.5
        d = L.get("dur") or (_dur(os.path.join(V, L["v"] + ".wav")) + L.get("gap", 0.45))
        d += L.get("post", 0)
        evs.append(dict(L, st=t, d=d)); t += d
    if rec is None:
        rec = dict(shot="recap", st=t, d=5.5); evs.append(rec); t += 5.5
    return evs, t + .2


def params(ev, who, t, env, i):
    lt = t - ev["st"]; k = min(1, lt / max(ev["d"], .1))
    base = dict(DEF); base["smile"] = .45 if who == "rio" else .6
    ex = ev.get("ex", {}).get(who, {}); en = ev.get("end", {}).get(who)
    base.update(lerp(ex, en, k) if en else ex)
    talking = ev.get("who") == who and not ev.get("inner")
    if talking:
        base["mouth"] = env[who][i]
        if base["mouth"] > .6: base["nod"] = base["nod"] + 3
        base["wide"] = .5 + .5 * math.sin(i * .9)
    if base.get("happy"): base["mouth"] = max(base["mouth"], .3)
    blink = (t + (0 if who == "rio" else 1.3)) % 3.6
    if blink < .14 and base["eye"] > .3:
        base["eye"] *= abs(blink - .07) / .07
    if ev.get("shot") == "two" and who != ev.get("who"):
        base["look"] = base.get("look", 0)   # listener keeps eye contact
    return base


def frame(evs, t, env, bgs):
    ev = next((e for e in reversed(evs) if e["st"] <= t + 1e-9), evs[0])
    lt = t - ev["st"]; i = int(round(t * FPS))
    F = os.path.join(ROOT, "fonts")
    css = """@font-face{font-family:Round;src:url('file://%s/MPLUSRounded1c-Bold.ttf')}
@font-face{font-family:My;src:url('file://%s/NotoSansMyanmar.ttf')}
body{margin:0;width:1080px;height:1920px;background:#111;overflow:hidden}
.band{position:absolute;top:560px;left:0;width:1080px;height:608px;overflow:hidden}
.band img{position:absolute;left:0;top:0;width:1080px;height:608px;object-fit:cover}
.band svg{position:absolute;left:0;top:0}
.hook{position:absolute;top:190px;left:40px;right:40px;text-align:center;font-family:My,Round;color:#fff;font-size:46px;line-height:1.5}
.ep{display:inline-block;background:#e0607e;color:#fff;border-radius:14px;padding:2px 18px;font-family:Round;font-size:34px;margin-bottom:10px}
.ej{position:absolute;left:70px;right:90px;top:1218px;text-align:center}
.m2{font-family:My;font-size:42px;color:#fff;line-height:1.6;text-shadow:0 0 6px #000,2px 2px 0 #000}
.j2{font-family:Round,My;color:#fff;line-height:1.45;margin-top:18px;-webkit-text-stroke:10px #000;paint-order:stroke fill}
.j2 rt{font-size:.45em;color:#ffe08a;-webkit-text-stroke:5px #000}
.pill{background:#3fbf7f;border-radius:14px;padding:0 10px;white-space:nowrap}
.cap{position:absolute;left:26px;top:22px;background:rgba(20,20,20,.75);color:#fff;border-radius:16px;padding:10px 24px;font-family:My;font-size:36px}
.recap{position:absolute;left:50px;right:50px;top:440px;background:#fff;border-radius:40px;padding:40px 46px}
.recap h2{margin:0 0 26px;font-family:Round;font-size:54px;color:#2a9d5f}
.ri{border-bottom:2px dashed #e5e5e5;padding:16px 0}.ri .j{font-family:Round;font-size:48px;color:#222}.ri .j rt{font-size:.5em;color:#888}
.ri .m{font-family:My;font-size:34px;color:#555;margin-top:4px}
""" % (F, F)
    if BIG:
        css += """.band{top:320px;height:760px}.big{position:absolute;left:0;top:76px;width:1080px;height:608px;transform:scale(1.25)}
.hook{top:120px;left:50px;right:50px;font-size:60px;line-height:1.5}.ep,.ep+br{display:none}
.ej{left:50px;right:120px;top:1105px}.m2{font-size:48px;line-height:1.5}.j2{margin-top:10px;line-height:1.35}
.j2 rt{font-size:.56em}.pill{white-space:normal;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.recap{top:340px}.ri .j{font-size:56px}.ri .j rt{font-size:.6em;color:#d9480f}.ri .m{font-size:42px}
"""
    body = "<div class='hook'><div class='ep'>Rio &amp; Mio</div><br>%s</div>" % HOOK
    if ev["shot"] == "recap":
        e = P.c01 if hasattr(P, "c01") else None
        a = min(1, lt / .4)
        body += "<div class='recap' style='opacity:%.2f'><h2>%s</h2>" % (a, ruby(RECAP[0]))
        for kk, (j, m) in enumerate(RECAP[1]):
            body += "<div class='ri' style='opacity:%.2f'><div class='j'>%s</div><div class='m'>%s</div></div>" % (
                max(0, min(1, (lt - .4 - kk * .5) / .3)), ruby(j), m)
        return "<html><head><meta charset='utf-8'><style>%s</style></head><body>%s</div></body></html>" % (css, body)
    zoom = 1 + .025 * lt
    if ev.get("zoom"):
        z0, z1 = ev["zoom"]; k2 = min(1, lt / .35)
        zoom = z0 + (z1 - z0) * (1 - (1 - k2) ** 3)
    sway = math.sin(t * 1.9) * 5 if ev.get("sway", SWAY) else 0
    if ev.get("quake"):         # camera shake that dies out
        sway += ev["quake"] * 26 * math.sin(t * 70) * math.exp(-lt * 3.5)
    if ev["shot"] == "run":
        body += "<div class='band'>%s</div>" % run_scene(ev, lt, t, params(ev, "rio", t, env, i), bgs[ev["bg"] + "_raw"])
    elif ev["shot"] == "moon":
        body += "<div class='band'><img src='file://%s' style='transform:scale(%.3f)'><div class='cap'>%s</div></div>" % (bgs["moon"], 1 + .04 * lt, ev["mm"])
    else:
        if ev["shot"] in ("two", "two_up"):
            po = ev.get("pose", {})
            pr, pm = params(ev, "rio", t, env, i), params(ev, "mio", t, env, i)
            if FULL:
                xs = {"rio": 350, "mio": 730}; ys, sc = ev.get("fit", FULL_FIT)
                xs.update(ev.get("pos", {}))
                for who, en in ev.get("enter", {}).items():     # walk from x0 (after an optional delay)
                    x0, dur0, dl = (tuple(en) + (0,))[:3]
                    k3 = max(0, min(1, (lt - dl) / dur0)); xs[who] = x0 + (xs[who] - x0) * (1 - (1 - k3) ** 2)
                    if 0 < k3 < 1:
                        (pr if who == "rio" else pm)["bounce"] = .6
                for who, (t0, d0) in ev.get("twirl", {}).items():
                    k4 = (lt - t0) / d0
                    if 0 <= k4 <= 1:
                        (pr if who == "rio" else pm)["spin"] = k4
                dep = 0
                if ev.get("depart"):
                    d0, d1 = ev["depart"]; k5 = max(0, min(1, (lt - d0) / d1)); dep = k5 * k5 * (3 - 2 * k5)
                second = ""
                if ev.get("staff"):
                    second = char(STAFF, xs["mio"], ys + 6, sc * .97, pm, t, po.get("mio", "")) + ("" if ev.get("nocap") else cap_svg(xs["mio"], ys + 6, sc * .97))
                elif not ev.get("nomio"):
                    second = char(GIRL if ev.get("girl") else P.MIO, xs["mio"], ys + 6, sc * .97, pm, t, po.get("mio", ""))
                chars = (char(rio_c(ev), xs["rio"], ys, sc, pr, t, po.get("rio", "")) if not ev.get("norio") else "") + second
                if ev.get("win"):      # Mio inside the train window (moves off with the train)
                    wx, wy, ww, wh, wsc = ev["win"]; wx += dep * 1300
                    chars += ("<clipPath id='win'><rect x='%.1f' y='%d' width='%d' height='%d'/></clipPath><rect x='%.1f' y='%d' width='%d' height='%d' fill='#9fd3ee' stroke='#3b2a24' stroke-width='4'/>"
                              "<g clip-path='url(#win)'>%s</g>" % (wx, wy, ww, wh, wx, wy, ww, wh, char(GIRL, wx + ww / 2, wy + wh * .52, wsc, pm, t, po.get("mio", ""))))
                if ev.get("card"):
                    chars += card_svg(lt)
                if ev.get("notes"):
                    for kk, (nx, ny) in enumerate(((70, 250), (130, 200), (730, 210), (1000, 250))):
                        chars += "<text x='%d' y='%.0f' font-size='54' fill='#ffb703' stroke='#3b2a24' stroke-width='2' opacity='%.2f' font-family='Noto Sans CJK JP'>♪</text>" % (nx, ny - 14 * abs(math.sin(t * 5 + kk)), .6 + .4 * math.sin(t * 6 + kk))
            else:
                chars = char(P.RIO, 330, 250, .95, pr, t, po.get("rio", "")) + char(P.MIO, 750, 262, .92, pm, t, po.get("mio", ""))
        elif ev["shot"] == "gran":
            chars = char(GRAN, 540, 300, 1.3, params(ev, "gran", t, env, i), t, ev.get("pose", {}).get("gran", ""))
        elif ev["shot"] == "dad":
            chars = char(DAD, 540, 300, 1.3, params(ev, "dad", t, env, i), t, ev.get("pose", {}).get("dad", ""))
        elif ev["shot"] == "rio":
            chars = char(rio_c(ev), 540, 300, 1.3, params(ev, "rio", t, env, i), t, ev.get("pose", {}).get("rio", ""))
        else:
            chars = char(GIRL if ev.get("girl") else P.MIO, 540, 305, 1.27, params(ev, "mio", t, env, i), t, ev.get("pose", {}).get("mio", ""))
        if ev.get("svg"):      # per-episode props drawn by the script: svg(lt, t) -> SVG string
            chars += ev["svg"](lt, t)
        if TABLE:
            tb = ("<rect x='-60' y='520' width='1200' height='120' fill='#b9875a' stroke='#3b2a24' stroke-width='4'/>"
                  "<rect x='-60' y='512' width='1200' height='16' fill='#d6a674' stroke='#3b2a24' stroke-width='3'/>")
            if ev["shot"] in ("two", "two_up") and TABLE == "cups":
                for bx in (360, 720):
                    tb += ("<path d='M %d 470 l 8 50 h 64 l 8 -50 z' fill='#fdfaf4' stroke='#3b2a24' stroke-width='3'/>"
                           "<path d='M %d 482 q 26 4 22 22 q -4 12 -18 10' fill='none' stroke='#3b2a24' stroke-width='5'/>"
                           "<ellipse cx='%d' cy='471' rx='40' ry='8' fill='#7a4a2a' stroke='#3b2a24' stroke-width='3'/>"
                           "<ellipse cx='%d' cy='521' rx='58' ry='9' fill='#f3efe6' stroke='#3b2a24' stroke-width='3'/>" % (bx - 40, bx + 38, bx, bx))
            elif ev["shot"] in ("two", "two_up"):
                for bx in (330, 750):
                    tb += ("<ellipse cx='%d' cy='520' rx='86' ry='22' fill='#f3efe6' stroke='#3b2a24' stroke-width='3'/>"
                           "<path d='M %d 520 q 86 70 172 0' fill='#e9e2d2' stroke='#3b2a24' stroke-width='3'/>"
                           "<ellipse cx='%d' cy='516' rx='70' ry='14' fill='#e0a640'/>" % (bx, bx - 86, bx))
            chars += tb
        svg = ("<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='608' viewBox='0 0 1080 608'>%s"
               "<g transform='translate(%.1f 0) translate(540 304) scale(%.4f) translate(-540 -304)'>%s</g></svg>" % (P.DEFS + FB.PAT, sway, zoom, chars))
        gone = ""
        if ev.get("depart"):
            d0, d1 = ev["depart"]; k5 = max(0, min(1, (lt - d0) / d1)); k5 = k5 * k5 * (3 - 2 * k5)
            gone = "<img src='file://%s' style='position:absolute;left:0;top:0;width:1080px;height:608px;clip-path:inset(255px %.0fpx 216px 0)'>" % (bgs["gone_raw"], max(0, 1080 - k5 * 1300))
        body += "<div class='band'><img src='file://%s' style='transform:translate(%.1fpx,0) scale(1.02)'>%s%s%s</div>" % (bgs[(ev["bg"] + "_" if ev.get("bg") else "") + ("two" if ev["shot"] in ("two", "two_up") else "cu")], sway * .6, gone, svg,
            "<div style='position:absolute;inset:0;background:#0a1238;opacity:%.2f'></div>" % ev["dark"] if ev.get("dark") else "")
    if BIG and "<div class='band'>" in body:
        i0 = body.index("<div class='band'>") + len("<div class='band'>")
        body = body[:i0] + "<div class='big'>" + body[i0:] + "</div>"
    if ev.get("follow"):
        pz = 1 + .06 * abs(math.sin(t * 5))
        body += ("<div style='position:absolute;left:0;right:0;top:1470px;text-align:center'><span style='display:inline-block;transform:scale(%.3f);"
                 "background:#fe2c55;color:#fff;border-radius:60px;padding:22px 56px;font-family:Round;font-size:58px;box-shadow:0 8px 0 #b81e3d'>"
                 "＋ Follow　Learn with Rio ♡</span><div style='font-size:90px;margin-top:-10px;transform:translate(%dpx,%dpx)'>👆</div></div>") % (
            pz, 170, int(-14 * abs(math.sin(t * 5))))
    if ev.get("jp") and lt <= ev["d"]:
        n = len(re.sub(r"《.+?》|[\[\]]", "", ev["jp"]))
        px = 66 if n <= 15 else max(int(66 * 15 / n), 42)
        if BIG:
            n = len(re.sub(r"《.+?》|<br>|[\[\]]", "", ev["jp"])); px = 76 if n <= 14 else max(int(76 * 14 / n), 58)
        body += "<div class='ej'><div class='m2'>%s</div><div class='j2' style='font-size:%dpx'>%s</div></div>" % (ev["mm"], px, ruby(ev["jp"]))
    elif ev.get("mm") and ev["shot"] != "moon":     # silent beat: show the Burmese narration
        body += "<div class='ej'><div class='m2'>%s</div></div>" % ev["mm"]
    return "<html><head><meta charset='utf-8'><style>%s</style></head><body>%s</body></html>" % (css, body)


def sfx(kind):
    n = int(SR * 1.6); t = np.arange(n) / SR; x = np.zeros(n, np.float32)
    if kind == "don":
        x += (np.sin(2 * np.pi * 55 * t) * np.exp(-t * 5) * .8 + np.sin(2 * np.pi * np.cumsum(520 * np.exp(-t * 2.2)) / SR) * np.exp(-t * 3) * .25).astype(np.float32)
    elif kind == "gata":    # something knocks over in the dark: thump + rattle
        x += (np.sin(2 * np.pi * 70 * t) * np.exp(-t * 9) * .9).astype(np.float32)
        rng = np.random.default_rng(9)
        for k in range(6):
            st2 = .05 + k * .045 + rng.random() * .02; m = t >= st2; tt = t[m] - st2
            x[m] += (rng.standard_normal(m.sum()) * np.exp(-tt * 60) * .35).astype(np.float32)
    elif kind == "boing":   # comic spring
        f = 180 + 120 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 3)
        x += (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.5) * .35).astype(np.float32)
    elif kind == "twinkle":
        for k, f in enumerate((1568, 2093, 2637, 3136)):
            m = t >= k * .12; tt = t[m] - k * .12
            x[m] += (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 4) * .12).astype(np.float32)
    elif kind == "fall":    # comic descending slide whistle
        f = 900 * np.exp(-t * 1.4)
        x += (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.2) * .18).astype(np.float32)
    elif kind == "heart":    # soft "kyun" bell
        for k, f in enumerate((1319, 1760)):
            m = t >= k * .09; tt = t[m] - k * .09
            x[m] += (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 3) * .16).astype(np.float32)
    elif kind == "ring":     # simple phone ring (marimba-like)
        for k in range(6):
            for j2, f in enumerate((880, 1175)):
                st2 = k * .26 + j2 * .12; m = t >= st2; tt = t[m] - st2
                x[m] += (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 9) * .22).astype(np.float32)
    elif kind == "ring2":    # loud silly ringtone
        notes = (784, 988, 1175, 1568, 1175, 988, 784, 1568)
        for k, f in enumerate(notes):
            st2 = k * .16; m = (t >= st2) & (t < st2 + .15); tt = t[m] - st2
            x[m] += (np.sign(np.sin(2 * np.pi * f * tt)) * .1).astype(np.float32)
    elif kind == "beep":     # IC card ピッ
        m = t < .12; x[m] += (np.sin(2 * np.pi * 2000 * t[m]) * .35).astype(np.float32)
    elif kind == "buzz":     # gate closed: ピンポーン + red flap
        for st2, f in ((0, 1100), (.22, 1100)):
            m = (t >= st2) & (t < st2 + .18); tt = t[m] - st2
            x[m] += (np.sign(np.sin(2 * np.pi * f * tt)) * .16 + np.sin(2 * np.pi * f * 1.5 * tt) * .1).astype(np.float32)
    elif kind == "chime":    # ding-dong
        for st2, f in ((0, 880), (.5, 659)):
            m = t >= st2; tt = t[m] - st2
            x[m] += (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 3.2) * .3).astype(np.float32)
    elif kind == "melody":   # 発車メロディ (original short jingle)
        n2 = int(SR * 3.2); t = np.arange(n2) / SR; x = np.zeros(n2, np.float32)
        for k, f in enumerate((784, 988, 1175, 988, 1319, 1175, 988, 1175, 1568, 1319, 1175, 988)):
            st2 = k * .24; m = (t >= st2) & (t < st2 + .6); tt = t[m] - st2
            x[m] += ((np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * 2 * f * tt)) * np.exp(-tt * 5) * .16).astype(np.float32)
    elif kind == "doors":    # プシュー + close thud
        rng = np.random.default_rng(4); n2 = int(SR * 1.6); t = np.arange(n2) / SR; x = np.zeros(n2, np.float32)
        nz = rng.standard_normal(n2); nz = np.convolve(nz, np.ones(6) / 6, "same")
        x += (nz * np.exp(-t * 2.5) * .22).astype(np.float32); m = t > .9
        x[m] += (np.sin(2 * np.pi * 80 * (t[m] - .9)) * np.exp(-(t[m] - .9) * 14) * .6).astype(np.float32)
    elif kind == "leave":    # train rumbling away
        rng = np.random.default_rng(6); n2 = int(SR * 3.5); t = np.arange(n2) / SR
        nz = np.convolve(rng.standard_normal(n2), np.ones(40) / 40, "same")
        x = (nz * np.minimum(1, t * 2) * np.exp(-np.maximum(0, t - 1.2) * 1.1) * .9 + np.sin(2 * np.pi * (60 + 25 * t) * t) * np.exp(-np.maximum(0, t - 1) * 1.2) * .2).astype(np.float32)
    elif kind == "arrive":   # train arriving: rising rumble + hiss
        rng = np.random.default_rng(8); n2 = int(SR * 3.5); t = np.arange(n2) / SR
        nz = np.convolve(rng.standard_normal(n2), np.ones(30) / 30, "same")
        x = (nz * np.minimum(1, t / 2.5) * np.exp(-np.maximum(0, t - 2.8) * 3) * .8).astype(np.float32)
    elif kind == "runsteps":   # footsteps while running toward the camera, then panting
        n2 = int(SR * 5.0); x = np.zeros(n2, np.float32); rng = np.random.default_rng(2)
        for st2 in np.arange(.15, 3.6, .256):
            k = np.arange(int(.12 * SR)) / SR; th = np.sin(2 * math.pi * 95 * k) * np.exp(-k * 38) * .5 + rng.standard_normal(len(k)) * np.exp(-k * 90) * .08
            s0 = int(st2 * SR); x[s0:s0 + len(th)] += th.astype(np.float32)
        for k0 in np.arange(4.1, 4.8, .85):
            L = int(.4 * SR); env = np.sin(np.linspace(0, math.pi, L)) ** 2; nz = np.convolve(rng.standard_normal(L), np.ones(8) / 8, "same")
            s0 = int(k0 * SR); x[s0:s0 + L] += (nz * env * .18).astype(np.float32)
    elif kind == "clipper":    # electric hair clipper buzz
        n2 = int(SR * 1.8); t = np.arange(n2) / SR
        x = (np.sign(np.sin(2 * np.pi * 110 * t)) * (.5 + .5 * np.sin(2 * np.pi * 7 * t)) * np.minimum(1, t * 8) * np.minimum(1, (1.8 - t) * 5) * .07).astype(np.float32)
    elif kind == "step":
        m = t < .1; x[m] += (np.sin(2 * np.pi * 110 * t[m]) * np.exp(-t[m] * 40) * .5).astype(np.float32)
    return x


def train_amb(n):
    rng = np.random.default_rng(3); t = np.arange(n) / SR
    rum = np.convolve(rng.standard_normal(n).astype(np.float32), np.ones(400) / 400, "same") * 2.5
    clack = np.zeros(n, np.float32)
    for k in np.arange(0.3, n / SR, 1.15):
        for d2 in (0, .14):
            i2 = int((k + d2) * SR); m = min(int(.05 * SR), n - i2)
            if m > 0:
                clack[i2:i2 + m] += rng.standard_normal(m).astype(np.float32) * np.exp(-np.arange(m) / 300) * .25
    return (rum + clack) * .35


async def shoot(evs, total, env, bgs, tmp):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        f = os.path.join(tmp, "f.html")
        for i in range(int(total * FPS)):
            open(f, "w", encoding="utf-8").write(frame(evs, i / FPS, env, bgs))
            await pg.goto("file://" + f)
            if i == 0:
                await pg.evaluate("document.fonts.ready")
            await pg.screenshot(path=os.path.join(tmp, "%05d.jpg" % i), type="jpeg", quality=90)
        await b.close()


def main():
    evs, total = plan()
    n = int(total * FPS) + 2
    env = {"rio": np.zeros(n), "mio": np.zeros(n), "dad": np.zeros(n), "gran": np.zeros(n)}
    y = np.zeros(int(total * SR) + SR, np.float32); vm = np.zeros_like(y)
    for e in evs:
        if e.get("v"):
            path = os.path.join(V, e["v"] + ".wav")
            en, x = env_of(path, int(e["d"] * FPS) + 2)
            a = int((e["st"] + .15) * FPS); env[e["who"]][a:a + len(en)] = en[:max(0, n - a)]
            s = int((e["st"] + .15) * SR); m = min(len(x), len(y) - s)
            y[s:s + m] += x[:m] * e.get("gain", 1.0) * (.85 if e.get("inner") else 1.0); vm[s:s + m] = 1
        if e.get("sfx"):
            z = sfx(e["sfx"]) * e.get("sfxv", 1); s = int((e["st"] + e.get("sfxat", 0)) * SR); m = min(len(z), len(y) - s); y[s:s + m] += z[:m]
    if AMB == "wind":           # night wind outside the window
        rng = np.random.default_rng(5); wn = rng.standard_normal(len(y)).astype(np.float32)
        wn = np.convolve(wn, np.ones(60) / 60, "same")
        tt = np.arange(len(y)) / SR
        y += wn * (.5 + .5 * np.sin(tt * .7) * np.sin(tt * .23 + 1)) * .5
    if AMB == "train":
        y += train_amb(len(y)) * .5
    # no music for puppet episodes from EP18 on (MUSIC = None): Content ID blocked Shorts > 1 min
    mus = np.zeros(int(total * SR), np.float32).tobytes() if not MUSIC else subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(ROOT, MUSIC), "-t", "%.2f" % total,
                          "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    mus = np.frombuffer(mus, np.float32).copy()[:len(y)]
    gate = np.ones(len(mus), np.float32)
    for e in evs:
        if e.get("musicoff"):
            a0, a1 = int(e["st"] * SR), int((e["st"] + e["musicoff"]) * SR)
            gate[a0:a1] = 0
    gate = np.convolve(gate, np.ones(int(.06 * SR)) / int(.06 * SR), "same").astype(np.float32)
    mus = mus * gate
    duck = 1 - .55 * np.convolve(vm[:len(mus)], np.ones(SR // 4) / (SR // 4), "same")
    fade = np.minimum(1, np.arange(len(mus)) / SR) * np.minimum(1, (len(mus) - np.arange(len(mus))) / (1.5 * SR))
    y[:len(mus)] += mus * .09 * duck * fade
    tmp = tempfile.mkdtemp()
    bgs = {}
    im = Image.open(os.path.join(A, BG["two"][0])).convert("RGB").resize((1080, 608))
    im.filter(ImageFilter.GaussianBlur(BG["two"][1])).save(os.path.join(tmp, "two.jpg")); bgs["two"] = os.path.join(tmp, "two.jpg")
    im = Image.open(os.path.join(A, BG["cu"][0])).convert("RGB").resize((1080, 608))
    im.crop((180, 60, 900, 465)).resize((1080, 608)).filter(ImageFilter.GaussianBlur(BG["cu"][1])).save(os.path.join(tmp, "cu.jpg")); bgs["cu"] = os.path.join(tmp, "cu.jpg")
    for nm, f in BG.get("scenes", {}).items():
        im = Image.open(os.path.join(A, f)).convert("RGB").resize((1080, 608))
        im.save(os.path.join(tmp, nm + "_raw.jpg")); bgs[nm + "_raw"] = os.path.join(tmp, nm + "_raw.jpg")
        im.filter(ImageFilter.GaussianBlur(BG["two"][1])).save(os.path.join(tmp, nm + "_two.jpg")); bgs[nm + "_two"] = os.path.join(tmp, nm + "_two.jpg")
        im.crop((180, 60, 900, 465)).resize((1080, 608)).filter(ImageFilter.GaussianBlur(BG["cu"][1])).save(os.path.join(tmp, nm + "_cu.jpg")); bgs[nm + "_cu"] = os.path.join(tmp, nm + "_cu.jpg")
    if BG.get("moon"):
        Image.open(os.path.join(A, BG["moon"])).convert("RGB").resize((1080, 608)).save(os.path.join(tmp, "moon.jpg")); bgs["moon"] = os.path.join(tmp, "moon.jpg")
    asyncio.run(shoot(evs, total, env, bgs, tmp))
    wv = os.path.join(tmp, "a.wav")
    with wave.open(wv, "wb") as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    out = os.path.join(HERE, "out", OUT); os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(tmp, "%05d.jpg"), "-i", wv,
                    "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "48000",
                    "-c:a", "aac", "-shortest", "-movflags", "+faststart", out], check=True)
    print(out, "%.1fs" % total)


if __name__ == "__main__":
    import sys, importlib
    if len(sys.argv) > 1:          # python ep.py script_ep2  -> use EP/RECAP/HOOK/BG/OUT/MUSIC from that module
        m = importlib.import_module(sys.argv[1])
        for k in ("EP", "RECAP", "HOOK", "BG", "OUT", "MUSIC", "SWAY", "AMB", "FULL", "TABLE", "FULL_FIT", "BIG"):
            if hasattr(m, k):
                globals()[k] = getattr(m, k)
    main()
