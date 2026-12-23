"""Puppet EP.40 — 年末年始、区役所も銀行もお休み！？ (Claude's script in Ye's style, new topic list from Ye 12/23). Rio waits too long: 区役所 closes 12/29–1/3, bank counters close after 12/30, ATM fee. Cold open on Rio's shock. In-person scenes only. AivisSpeech にせ / コハク / 阿井田 茂. MUSIC=None. Dates checked 12/23: Shinjuku city site (区役所 12/29–1/3), bank counters 12/31–1/3 (銀行法施行令)."""
import os, wave
import numpy as np
OUT = "puppet_ep40b.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "of": "of_bg_office.png", "nt": "pp_bg_room_night.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန် 年末年始 မှာ<br>区役所 ရော ဘဏ်ရော ပိတ်တာ သိလား? 🏢😱"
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
def _pop(lt, x=890, y=290):
    return "<g transform='translate(%d %d) scale(%.2f)'>" % (x, y, .5 + .5 * min(1, lt / .3))

def closed(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-150' y='-150' width='300' height='280' rx='12' fill='#b9c2cc' %s/>" % LN
    for i in range(7):
        s += "<rect x='-140' y='%d' width='280' height='30' fill='#d3dae1' stroke='#8a96a3' stroke-width='3'/>" % (-140 + i * 38)
    s += "<rect x='-120' y='-95' width='240' height='130' rx='10' fill='#ffffff' %s/>" % LN
    s += "<text y='-45' font-size='50' fill='#d8362a' %s>お休み</text><text y='10' font-size='32' fill='#3b2a24' %s>12/29 〜 1/3</text>" % (JF, JF)
    return s + "</g>"
def calendar(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-140' y='-140' width='280' height='270' rx='16' fill='#ffffff' %s/><rect x='-140' y='-140' width='280' height='60' rx='16' fill='#d8362a' %s/>" % (LN, LN)
    s += "<text y='-98' font-size='38' fill='#ffffff' %s>12月</text>" % JF
    for i, d in enumerate(("28", "29", "30", "31")):
        c = "#d8362a" if d != "28" else "#3b2a24"
        s += "<text x='%d' y='%d' font-size='44' fill='%s' %s>%s</text>" % (-90 + (i % 2) * 180, -20 + (i // 2) * 90, c, JF, d)
    s += "<circle cx='-90' cy='-35' r='38' fill='none' stroke='#2f7de1' stroke-width='6'/>"
    return s + "</g>"
def bank(lt, t):
    s = _pop(lt, 890, 300) + "<path d='M-150 -60 L0 -150 L150 -60 Z' fill='#e9e2d0' %s/><rect x='-150' y='-60' width='300' height='22' fill='#e9e2d0' %s/>" % (LN, LN)
    for i in range(4):
        s += "<rect x='%d' y='-38' width='34' height='150' fill='#f5f0e3' %s/>" % (-125 + i * 72, LN)
    s += "<rect x='-160' y='112' width='320' height='28' fill='#e9e2d0' %s/><text y='-80' font-size='36' fill='#3b2a24' %s>銀行</text>" % (LN, JF)
    s += "<rect x='-140' y='0' width='280' height='70' rx='8' fill='#ffffff' %s/><text y='45' font-size='28' fill='#d8362a' %s>12/31〜1/3 休業</text>" % (LN, JF)
    return s + "</g>"
def atm(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-130' y='-150' width='260' height='300' rx='18' fill='#7fa6c9' %s/><rect x='-100' y='-120' width='200' height='130' rx='8' fill='#eaf6ff' %s/>" % (LN, LN)
    s += "<text y='-75' font-size='30' fill='#3b2a24' %s>ATM</text><text y='-25' font-size='34' fill='#d8362a' %s>手数料</text>" % (JF, JF)
    for i in range(6):
        s += "<rect x='%d' y='%d' width='50' height='30' rx='6' fill='#ffffff' stroke='#3b2a24' stroke-width='3'/>" % (-85 + (i % 3) * 60, 35 + (i // 3) * 42)
    return s + "</g>"
def money(lt, t):
    s = _pop(lt, 890, 300)
    for i in range(3):
        s += "<rect x='%d' y='%d' width='220' height='110' rx='8' fill='#cfe3c4' %s/><circle cx='%d' cy='%d' r='30' fill='#a9cf98' stroke='#3b2a24' stroke-width='3'/>" % (-120 + i * 15, -90 + i * 25, LN, -10 + i * 15, -35 + i * 25)
    return s + "<text y='-120' font-size='44' fill='#3b2a24' %s>10000円</text></g>" % JF
def paper(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-100' y='-140' width='200' height='270' rx='8' fill='#ffffff' %s/>" % LN
    s += "<text y='-90' font-size='34' fill='#3b2a24' %s>住民票</text>" % JF
    for i in range(5):
        s += "<rect x='-75' y='%d' width='150' height='10' rx='5' fill='#c9ccd1'/>" % (-55 + i * 34)
    return s + "</g>"
def V(n, who, **k):
    return dict(who=who, v="t40_" + n, gain=G("t40_" + n), **k)
def RC(n, jp, mm, ex, prop=None, bg="rm", **k):
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def ST(n, jp, mm, ex, prop=None, bg="of", **k):
    if prop: k["svg"] = prop
    return V(n, D, shot="dad", jp=jp, mm=mm, bg=bg, ex={D: ex}, **k)
def NR(mm, bg, ex, dur=1.7, **k):
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, bg="rm", **k):
    return V(n, who, shot="two", jp=jp, mm=mm, bg=bg, ex={R: r, M: m}, **k)
EP = [
    dict(RC("00", "えええ〜！？ 区役所《くやくしょ》が、閉《し》まってる〜！？", "ဟာ~!? 区役所 ပိတ်နေပြီ~!?", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=closed, sfx="buzz", zoom=(1.35, 1.05), bg="of")),
    NR("ဒီဇင်ဘာ ၂၈ ရက်… 🏠", "rm", dict(smile=.8, look=.7), svg=calendar, sfx="step"),
    two("01", M, "リオ、住民票《じゅうみんひょう》、もう とった？ バイトの 書類《しょるい》に いるでしょ？", "Rio၊ 住民票 ယူပြီးပြီလား? အလုပ်စာရွက်အတွက် လိုတယ်မလား?", dict(smile=.5, look=.6), dict(smile=.5, brow=.5, look=-.6, tilt=-3), svg=paper),
    two("02", R, "まだ。 あした 行《い》くよ。", "မယူရသေးဘူး။ မနက်ဖြန် သွားမယ်။", dict(smile=.9, look=.6, nod=3), dict(smile=.4, look=-.6)),
    two("03", M, "あしたから、区役所《くやくしょ》は お休《やす》みだよ。 [年末年始《ねんまつねんし》]だから。", "မနက်ဖြန်ကစပြီး 区役所 ပိတ်တယ်နော်။ နှစ်ကုန် နှစ်သစ်ကူး ပိတ်ရက်မို့လို့။", dict(smile=.5, look=.6), dict(smile=.4, brow=.8, look=-.6, tilt=-4), svg=calendar),
    two("04", R, "だいじょうぶ、だいじょうぶ！ 日本《にほん》は、いつも 開《あ》いてるよ！", "ရပါတယ် ရပါတယ်! ဂျပန်မှာ အမြဲ ဖွင့်တာပဲ!", dict(smile=1, brow=.5, look=.6, nod=4), dict(eye=1.1, brow=.8, smile=.2, look=-.6, tilt=-4), sfx="boing"),
    NR("ဒီဇင်ဘာ ၂၉ ရက် မနက်… 区役所 ကို သွားတယ် 🏢", "st", dict(smile=.8, look=.7), svg=paper, sfx="step"),
    RC("05", "すみませーん！ 住民票《じゅうみんひょう》を ください！", "တစ်ဆိတ်လောက်! 住民票 ပေးပါ!", dict(smile=.9, brow=.5, look=.6, nod=3), bg="of", prop=paper),
    ST("06", "すみません。 [十二月《じゅうにがつ》二十九日《にじゅうくにち》から、一月《いちがつ》三日《みっか》まで]、お休《やす》みです。", "တောင်းပန်ပါတယ်ခင်ဗျာ။ ဒီဇင်ဘာ ၂၉ ကနေ ဇန်နဝါရီ ၃ ရက်အထိ ပိတ်ပါတယ်။", dict(smile=.4, tilt=-3), prop=closed, sfx="don"),
    RC("07", "えっ！？ 六日《むいか》も！？", "ဟင်!? ၆ ရက်တောင်!?", dict(SHOCK, mouth=.9, shake=1), bg="of", prop=closed, sfx="buzz"),
    ST("08", "一月《いちがつ》四日《よっか》に、また 来《き》てください。", "ဇန်နဝါရီ ၄ ရက်ကျမှ ပြန်လာခဲ့ပါခင်ဗျာ။", dict(smile=.5, nod=3), prop=calendar),
    RC("09", "ええ〜……。 じゃあ、銀行《ぎんこう》で お金《かね》だけ おろそう。", "ဟာ… ဒါဆို ဘဏ်မှာ ပိုက်ဆံပဲ ထုတ်မယ်။", dict(SAD, mouth=.4, look=.6, smile=.2), bg="st", prop=money),
    NR("Rio က ဂိမ်းဆော့နေရင်း… ၃၁ ရက်ကျမှ ဘဏ်ကို သွားတယ် 🎮", "nt", dict(smile=.9, look=.7), svg=calendar, sfx="step", dur=2.0),
    RC("10", "えっ！？ 銀行《ぎんこう》も、閉《し》まってる〜！？", "ဟင်!? ဘဏ်လည်း ပိတ်နေပြီ~!?", dict(SHOCK, mouth=.9, shake=1, tears=1), bg="st", prop=bank, sfx="buzz"),
    ST("11", "[窓口《まどぐち》]は、十二月《じゅうにがつ》三十日《さんじゅうにち》まででした。 ATMは、使《つか》えますよ。", "ကောင်တာက ဒီဇင်ဘာ ၃၀ ရက်အထိပဲ ဖွင့်တာပါ။ ATM တော့ သုံးလို့ရပါတယ်ခင်ဗျာ။", dict(smile=.4, tilt=-3), prop=bank, bg="st"),
    RC("12", "よかった〜！ 一万円《いちまんえん》、おろします！", "တော်သေးတယ်~! ယန်း ၁ သောင်း ထုတ်မယ်!", dict(HAP, shut=0, mouth=.6, look=.6), bg="st", prop=money, sfx="twinkle"),
    NR("ATM ရဲ့ မျက်နှာပြင်မှာ… 😳", "st", dict(SHOCK, look=.6, shake=.3), svg=atm, sfx="step", dur=1.5),
    RC("13", "えっ？ [手数料《てすうりょう》]が、かかるの！？", "ဟင်? ဝန်ဆောင်ခ ပေးရမှာလား!?", dict(SHOCK, mouth=.8, shake=.8), bg="st", prop=atm, sfx="buzz"),
    NR("အိမ်ပြန်ရောက်တော့… ပင်ပန်းလိုက်တာ 😮‍💨", "rm", dict(SAD, look=.7), svg=paper, sfx="fall", dur=1.6),
    two("14", M, "リオ、住民票《じゅうみんひょう》は？", "Rio၊ 住民票 ရော?", dict(SAD, look=.6), dict(smile=.4, brow=.5, look=-.6, tilt=-3), svg=paper),
    two("15", R, "区役所《くやくしょ》も、銀行《ぎんこう》も、ぜんぶ お休《やす》みだった……。", "区役所 ရော ဘဏ်ရော အကုန် ပိတ်နေတယ်…", dict(SAD, mouth=.4, look=.6), dict(smile=.3, look=-.6), svg=closed),
    two("16", M, "だから、言《い》ったでしょ！ 日本《にほん》の [お正月《しょうがつ》]は、みんな 休《やす》むの。", "ငါပြောသားပဲ! ဂျပန်ရဲ့ နှစ်သစ်ကူးမှာ လူတိုင်း နားကြတယ်။", dict(SAD, look=.6), dict(smile=.4, brow=1, look=-.6, tilt=-5, shake=.3), sfx="don"),
    two("17", R, "でも、コンビニは 開《あ》いてたよ！", "ဒါပေမဲ့ ကွန်ဗီနီတော့ ဖွင့်တယ်လေ!", dict(smile=.8, brow=.6, look=.6), dict(eye=1.1, brow=.8, smile=.2, look=-.6, tilt=-4)),
    two("18", M, "コンビニは 特別《とくべつ》！ 大事《だいじ》な ことは、[早《はや》めに] やらなきゃ だめだよ。", "ကွန်ဗီနီကတော့ သပ်သပ်လေ! အရေးကြီးတာတွေကို စောစော လုပ်ထားရမယ်နော်။", dict(SAD, look=.6, smile=.2), dict(smile=.5, brow=.8, look=-.6, nod=3), svg=calendar),
    two("19", R, "じゃあ、バイトの 書類《しょるい》は……？", "ဒါဆို အလုပ်စာရွက်ကရော…?", dict(SAD, mouth=.4, look=.6), dict(smile=.4, look=-.6), svg=paper),
    two("20", M, "一月《いちがつ》四日《よっか》に、いっしょに 行《い》こう。", "ဇန်နဝါရီ ၄ ရက်မှာ အတူတူ သွားကြရအောင်။", dict(smile=.6, look=.6), dict(smile=.8, look=-.6, nod=3), sfx="chime"),
    dict(RC("21", "（心《こころ》の声《こえ》）……来年《らいねん》は、カレンダーを ちゃんと 見《み》よう……。", "(စိတ်ထဲက) …နောက်နှစ်ကျရင် ပြက္ခဒိန် သေချာ ကြည့်မယ်…", dict(SAD, mouth=.4, look=.6, smile=.2), bg="rm", prop=calendar), inner=1, sfx="fall", post=.7),
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းရော 年末年始 မှာ ရုံးပိတ်လို့ ဒုက္ခရောက်ဖူးလား? 👇<br>1 = ရောက်ဖူးတယ်　2 = မရောက်ဖူးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("年末年始《ねんまつねんし》の言葉《ことば》！",
         [("年末年始《ねんまつねんし》", "နှစ်ကုန် နှစ်သစ်ကူး ပိတ်ရက် 🎍"),
          ("お休《やす》みです", "ပိတ်ပါတယ် 🚪"),
          ("窓口《まどぐち》", "ကောင်တာ 🏦"),
          ("手数料《てすうりょう》", "ဝန်ဆောင်ခ 💴")])
