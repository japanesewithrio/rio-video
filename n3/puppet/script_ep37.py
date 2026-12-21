"""Puppet EP.37 — 半額シールで大失敗！？ (Claude's script in Ye's style). Rio waits for the half-price sticker and buys 10 bento; twist: they expire today and cost more than one normal bento. Cold open; in-person scenes only. AivisSpeech にせ / コハク / 阿井田 茂. MUSIC=None."""
import os, wave
import numpy as np
OUT = "puppet_ep37.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "sh": "kb_bg_in.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန် စူပါမားကက်မှာ 半額 sticker စောင့်ပြီး<br>ထမင်းဘူး ၁၀ ဘူး ဝယ်မိတာ!? 😱🍱"
R, M, D = "rio", "mio", "dad"
_V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gv", "out")
def _rms(n):
    w = wave.open(os.path.join(_V, n + ".wav")); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = x[np.abs(x) > .01]; return float(np.sqrt((x ** 2).mean())) if len(x) else 1e-3
def G(n):
    return round(min(3, .26 * _rms("a9_20") / _rms(n)), 2)
SHOCK = dict(eye=1.3, brow=1, worry=.8, sweat=1, smile=0, wavy=1, shake=.5, pale=.3)
SAD = dict(droop=1, eye=.85, worry=1, sweat=1, smile=0, pale=.4, brow=.3)
HAP = dict(shut=1, smile=1, spark=1, nod=5, brow=.6)
LN = "stroke='#3b2a24' stroke-width='4' stroke-linejoin='round'"
JF = "font-family='Noto Sans CJK JP,Round' font-weight='bold' text-anchor='middle'"
def math_sin(v):
    return float(np.sin(v))
def _pop(lt, x=890, y=290):
    return "<g transform='translate(%d %d) scale(%.2f)'>" % (x, y, .5 + .5 * min(1, lt / .3))
def sticker(lt, t, txt="半額", col="#d8362a"):
    s = _pop(lt, 890, 300) + "<circle r='130' fill='#fff3b0' %s/><circle r='108' fill='none' stroke='%s' stroke-width='6' stroke-dasharray='10 8'/>" % (LN, col)
    s += "<text y='22' font-size='84' fill='%s' %s>%s</text>" % (col, JF, txt)
    return s + "</g>"
def bento(lt, t):
    s = _pop(lt, 890, 300)
    for i, y in enumerate((70, 0, -70)):
        s += "<rect x='-150' y='%d' width='300' height='62' rx='12' fill='#fffdf4' %s/><rect x='-150' y='%d' width='300' height='20' rx='10' fill='#d8362a' %s/>" % (y, LN, y, LN)
        s += "<circle cx='-70' cy='%d' r='9' fill='#fff'/>" % (y + 10)
    s += "<text y='-120' font-size='54' fill='#d8362a' %s>弁当×10</text>" % JF
    return s + "</g>"
def expire(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-170' y='-120' width='340' height='240' rx='14' fill='#fffdf4' %s/>" % LN
    s += "<text y='-52' font-size='46' fill='#555' %s>消費期限</text><text y='46' font-size='68' fill='#d8362a' %s>今日まで</text>" % (JF, JF)
    s += "<text y='104' font-size='34' fill='#555' %s>きょうじゅうに！</text>" % JF
    return s + "</g>"
def receipt(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-130' y='-170' width='260' height='340' rx='8' fill='#fffdf4' %s/>" % LN
    s += "".join("<rect x='-95' y='%d' width='%d' height='10' fill='#bbb'/>" % (-130 + i * 28, 190 - (i % 2) * 60) for i in range(5))
    s += "<text y='60' font-size='40' fill='#555' %s>ごうけい</text><text y='125' font-size='64' fill='#d8362a' %s>¥2,500</text>" % (JF, JF)
    return s + "</g>"
def time8(lt, t):
    s = _pop(lt, 890, 300) + "<circle r='140' fill='#fffdf4' %s/>" % LN
    s += "".join("<rect x='-3' y='-128' width='6' height='16' fill='#3b2a24' transform='rotate(%d)'/>" % (i * 30) for i in range(12))
    s += "<line x1='0' y1='0' x2='0' y2='-90' stroke='#3b2a24' stroke-width='8' stroke-linecap='round'/><line x1='0' y1='0' x2='-69' y2='40' stroke='#d8362a' stroke-width='10' stroke-linecap='round'/>"
    s += "<text y='-165' font-size='50' fill='#d8362a' %s>8:00</text>" % JF
    return s + "</g>"
def V(n, who, **k):
    return dict(who=who, v="t37_" + n, gain=G("t37_" + n), **k)
def RC(n, jp, mm, ex, prop=None, bg="rm", **k):
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def ST(n, jp, mm, ex, prop=None, bg="sh", **k):
    if prop: k["svg"] = prop
    return V(n, D, shot="dad", jp=jp, mm=mm, bg=bg, ex={D: ex}, **k)
def NR(mm, bg, ex, dur=1.7, **k):
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, bg="rm", **k):
    return V(n, who, shot="two", jp=jp, mm=mm, bg=bg, ex={R: r, M: m}, **k)
EP = [
    RC("00", "えええ〜！？ お弁当《べんとう》が、十個《じゅっこ》〜！？", "ဟာာ~!? ထမင်းဘူး ၁၀ ဘူးတောင်~!?", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=bento, sfx="buzz", zoom=(1.35, 1.05)),
    NR("လကုန်ခါနီး… Rio မှာ ပိုက်ဆံ မရှိတော့ဘူး 💸", "rm", dict(SAD, look=.6, smile=.2), svg=sticker, sfx="fall"),
    RC("01", "今月《こんげつ》は、お金《かね》が ぜんぜん ないよ。", "ဒီလ ပိုက်ဆံ လုံးဝ မရှိဘူး။", dict(SAD, mouth=.5, look=.6, smile=.3)),
    two("02", M, "スーパーの 夜《よる》は、安《やす》くなるよ。", "စူပါမားကက် ညဘက်ကျရင် ဈေးပေါလာတယ်။", dict(smile=.5, look=.6), dict(smile=.8, look=-.6, tilt=-3)),
    two("02a", R, "えっ、ほんと？ 何時《なんじ》から？", "ဟင်၊ တကယ်လား? ဘယ်နှစ်နာရီကစလဲ?", dict(smile=1, brow=.7, look=.6, nod=3), dict(smile=.5, look=-.6), sfx="chime"),
    two("03", M, "八時《はちじ》ごろ、半額《はんがく》シールが つくよ。", "၈ နာရီလောက် 半額 (ဈေးတစ်ဝက်) sticker ကပ်တယ်။", dict(smile=.5, look=.6), dict(smile=.8, look=-.6, tilt=-4), svg=sticker),
    two("04", R, "半額《はんがく》！？ 行《い》く、行《い》く！", "ဈေးတစ်ဝက်!? သွားမယ် သွားမယ်!", dict(HAP, shut=0, mouth=.6, look=.6), dict(smile=.7, look=-.6), svg=sticker, sfx="twinkle"),
    NR("ညနေ ၇ နာရီ… စူပါမားကက်ကို ရောက်ပြီ 🛒", "sh", dict(smile=.8, look=.7), svg=time8, sfx="step"),
    RC("05", "すみません。 半額《はんがく》シールは、何時《なんじ》からですか？", "ဆောရီးပါ။ 半額 sticker က ဘယ်နှစ်နာရီကစလဲ?", dict(smile=.8, brow=.6, nod=3), bg="sh"),
    ST("06", "八時《はちじ》からです。", "၈ နာရီကပါ။", dict(smile=.5, nod=3), prop=time8),
    RC("07", "あと、一時間《いちじかん》も ある……。", "နောက် တစ်နာရီတောင် ကျန်သေးတယ်…", dict(SAD, mouth=.5, look=.6, smile=.3), bg="sh", prop=time8, sfx="fall"),
    NR("တစ်နာရီကြာတော့… ⏰ ၈ နာရီ ထိုးပြီ!", "sh", dict(smile=.9, brow=.8, look=.7), svg=time8, sfx="chime", dur=1.5),
    ST("08", "半額《はんがく》シール、はりまーす。", "半額 sticker တွေ ကပ်ပါမယ်။", dict(smile=.8, nod=4), prop=sticker, sfx="twinkle"),
    RC("09", "安《やす》い！ ぜんぶ、買《か》います！", "ဈေးပေါတယ်! အကုန် ဝယ်မယ်!", dict(HAP, shut=0, mouth=.6, look=.6), bg="sh", prop=bento, pose={R: "box"}, sfx="boing"),
    ST("10", "お弁当《べんとう》、十個《じゅっこ》ですか？", "ထမင်းဘူး ၁၀ ဘူးလား?", dict(smile=.4, brow=.6, tilt=-3), prop=bento),
    RC("11", "はい！ 大丈夫《だいじょうぶ》です！", "ဟုတ်ကဲ့! ရပါတယ်!", dict(smile=1, brow=.6, nod=4), bg="sh", pose={R: "thumb"}),
    ST("12", "消費期限《しょうひきげん》は、今日《きょう》までです。 今日中《きょうじゅう》に、食《た》べてくださいね。", "消費期限 က ဒီနေ့အထိပါ။ ဒီနေ့ထဲ စားပါနော်။", dict(smile=.5, nod=3), prop=expire, sfx="chime"),
    RC("13", "はーい、はーい。", "ဟုတ်ကဲ့၊ ဟုတ်ကဲ့။", dict(smile=1, look=-.6, nod=4), bg="sh", pose={R: "box"}),
    NR("အိမ်ပြန်ရောက်တယ်… 🏠🍱🍱🍱", "rm", dict(smile=.8, look=.7), svg=bento, sfx="step"),
    two("14", M, "リオ、ほんとに 十個《じゅっこ》 買《か》ったの！？", "Rio၊ တကယ် ၁၀ ဘူး ဝယ်လာတာလား!?", dict(smile=.8, look=.6), dict(eye=1.15, brow=.9, smile=.2, look=-.6, tilt=-4), svg=bento),
    two("15", R, "うん！ ぜんぶ 半額《はんがく》だよ！ ぼく、頭《あたま》いい！", "အင်း! အကုန် ဈေးတစ်ဝက်! ငါ ဉာဏ်ကောင်းတယ်!", dict(smile=1, brow=.7, look=.6, nod=4), dict(smile=.4, look=-.6), svg=sticker),
    two("16", M, "消費期限《しょうひきげん》は、いつ？", "消費期限 က ဘယ်တော့လဲ?", dict(smile=.5, look=.6), dict(smile=.4, brow=.6, look=-.6, tilt=-4), svg=expire),
    two("17", R, "えっと……今日《きょう》まで。", "အဲ့…ဒီနေ့အထိ။", dict(SHOCK, mouth=.4, look=.6), dict(smile=.3, look=-.6), svg=expire, sfx="don"),
    two("18", M, "今日中《きょうじゅう》に、十個《じゅっこ》 食《た》べるの！？", "ဒီနေ့ထဲ ၁၀ ဘူးလုံး စားမှာလား!?", dict(SAD, look=.6), dict(eye=1.2, brow=1, smile=.2, look=-.6, tilt=-6, shake=.4), sfx="buzz"),
    two("19", R, "むり〜！", "မရဘူး~!", dict(SHOCK, mouth=.9, shake=1, tears=1), dict(smile=.3, look=-.6, tilt=-3), sfx="don"),
    NR("ထမင်းဘူး ၃ ဘူးမြောက်… 😵🍱", "nt", dict(SAD, droop=1, look=.6, tears=1), svg=bento, sfx="fall"),
    RC("20", "もう、食《た》べられない……。 おなかが いたい……。", "မစားနိုင်တော့ဘူး… ဗိုက်ကိုက်တယ်…", dict(SAD, mouth=.5, look=.6, smile=0, tears=1), bg="nt"),
    two("21", M, "ぜんぶで、いくらだった？", "စုစုပေါင်း ဘယ်လောက်ကျလဲ?", dict(SAD, look=.6), dict(smile=.5, brow=.4, look=-.6, tilt=-3), bg="nt"),
    two("22", R, "二千五百円《にせんごひゃくえん》……。", "၂,၅၀၀ ယန်း…။", dict(SAD, mouth=.5, look=.6), dict(smile=.3, look=-.6), bg="nt", svg=receipt),
    two("23", M, "ふつうの お弁当《べんとう》は、一個《いっこ》 五百円《ごひゃくえん》だよ。", "ပုံမှန် ထမင်းဘူးက တစ်ဘူး ၅၀၀ ယန်းပဲလေ။", dict(SAD, look=.6), dict(smile=.5, brow=.6, look=-.6, tilt=-4), bg="nt"),
    two("24", R, "ひとつだけ、買《か》えばよかった……。", "တစ်ဘူးပဲ ဝယ်ရင် ကောင်းမှာ…", dict(SAD, mouth=.5, look=.6, tears=1), dict(smile=.3, look=-.6), bg="nt", sfx="fall"),
    two("25", M, "「安《やす》い」と「いる」は、ちがうよ。", "“ဈေးပေါတယ်” နဲ့ “လိုတယ်” က မတူဘူးနော်။", dict(SAD, look=.6), dict(smile=.7, brow=.5, look=-.6, tilt=-3, nod=3), bg="nt", sfx="chime"),
    dict(RC("26", "（心《こころ》の声《こえ》）……半額《はんがく》でも、十個《じゅっこ》は 高《たか》い……。", "(စိတ်ထဲက) …ဈေးတစ်ဝက်ဆိုတောင် ၁၀ ဘူးဆိုတော့ ဈေးကြီးတယ်…", dict(SAD), bg="nt", prop=receipt), inner=1, sfx="fall", post=.7),
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းရော 半額 sticker စောင့်ဝယ်ဖူးလား? 👇<br>1 = ဝယ်ဖူးတယ်　2 = မဝယ်ဖူးသေးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("半額《はんがく》シールで使《つか》う言葉《ことば》！",
         [("半額《はんがく》シール", "ဈေးတစ်ဝက် sticker 🏷️"),
          ("消費期限《しょうひきげん》", "သုံးစွဲရန်ကန့်သတ်ရက် 📅"),
          ("今日中《きょうじゅう》に食《た》べる", "ဒီနေ့ထဲ စားပါ 🍱"),
          ("何時《なんじ》からですか？", "ဘယ်နှစ်နာရီကစလဲ? ⏰")])
