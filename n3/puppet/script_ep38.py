"""Puppet EP.38 — 傘を間違えて大失敗！？ (Claude's script in Ye's style). Rio takes someone else's clear vinyl umbrella from the stand; twist: Tanaka-san took his too; lesson: write your name. Cold open; in-person scenes only. AivisSpeech にせ / コハク / 阿井田 茂. MUSIC=None."""
import os, wave
import numpy as np
OUT = "puppet_ep38.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "sh": "kb_bg_in.png", "nt": "pp_bg_room_night.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန်မှာ ဈေးဝယ်ပြီး ပြန်ထွက်တော့<br>ထီးမှားယူလာမိတဲ့ Rio!? ☔😱"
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

def _umb(fill="#cfe9f7"):
    s = "<path d='M-150 10 A150 150 0 0 1 150 10 Z' fill='%s' fill-opacity='.8' %s/>" % (fill, LN)
    s += "".join("<line x1='0' y1='-140' x2='%d' y2='10' stroke='#7aa7c0' stroke-width='4'/>" % x for x in (-100, -50, 50, 100))
    s += "<path d='M0 10 L0 150 Q0 185 -35 185' fill='none' stroke='#3b2a24' stroke-width='12' stroke-linecap='round'/>"
    return s
def umbrella(lt, t):
    return _pop(lt, 890, 300) + _umb() + "</g>"
def tag(lt, t):
    s = _pop(lt, 890, 300) + _umb()
    s += "<rect x='-30' y='60' width='150' height='70' rx='8' fill='#fffdf4' %s/><text x='45' y='110' font-size='40' fill='#d8362a' %s>たなか</text>" % (LN, JF)
    return s + "</g>"
def bigname(lt, t):
    s = _pop(lt, 890, 300) + _umb("#ffe0e8")
    s += "<text y='-35' font-size='96' fill='#d8362a' %s>リオ</text>" % JF
    return s + "</g>"
def stand(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-130' y='40' width='260' height='130' rx='14' fill='#9aa3ad' %s/><rect x='-110' y='55' width='220' height='100' rx='8' fill='#6c747d'/>" % LN
    for i, x in enumerate((-80, -30, 20, 70)):
        s += "<path d='M%d 40 L%d -110 Q%d -140 %d -125' fill='none' stroke='#7aa7c0' stroke-width='14' stroke-linecap='round'/>" % (x, x, x, x - 22)
    s += "<text y='-170' font-size='52' fill='#d8362a' %s>傘立て</text>" % JF
    return s + "</g>"
def rain(lt, t):
    s = _pop(lt, 890, 300)
    s += "<path d='M-120 20 Q-150 -30 -100 -50 Q-90 -110 -20 -100 Q40 -140 80 -80 Q140 -70 130 -10 Q150 20 100 30 Z' fill='#b8c4d0' %s/>" % LN
    s += "".join("<line x1='%d' y1='55' x2='%d' y2='%d' stroke='#4a90c8' stroke-width='7' stroke-linecap='round'/>" % (x, x - 12, 100 + (i % 2) * 30) for i, x in enumerate((-90, -45, 0, 45, 90)))
    return s + "</g>"
def V(n, who, **k):
    return dict(who=who, v="t38_" + n, gain=G("t38_" + n), **k)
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
    RC("00", "えええ〜！？ これ、ぼくの 傘《かさ》じゃない〜！？", "ဟာာ~!? ဒါ ငါ့ထီး မဟုတ်ဘူး~!?", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=tag, sfx="buzz", zoom=(1.35, 1.05), bg="rm"),
    NR("မိုးရွာနေတဲ့ နေ့… Rio က ထီးဆောင်းပြီး ထွက်လာတယ် ☔", "st", dict(smile=.8, look=.7), svg=rain, sfx="step"),
    RC("01", "雨《あめ》だ〜。 きのう、ビニール傘《がさ》を 買《か》ったよ。", "မိုးရွာနေပြီ~ မနေ့က ပလပ်စတစ်ထီး ဝယ်ထားတာ။", dict(smile=.8, look=.6, nod=3), bg="st", prop=umbrella),
    two("02", M, "ビニール傘《がさ》は、みんな 同《おな》じに 見《み》えるよ。 気《き》をつけてね。", "ပလပ်စတစ်ထီးတွေက အားလုံး ထပ်တူပဲ။ သတိထားနော်။", dict(smile=.6, look=.6), dict(smile=.5, brow=.6, look=-.6, tilt=-3), bg="st", svg=umbrella),
    two("03", R, "大丈夫《だいじょうぶ》、大丈夫《だいじょうぶ》！ すぐ わかるよ！", "ရပါတယ် ရပါတယ်! ချက်ချင်း သိမှာပေါ့!", dict(smile=1, brow=.6, look=.6, nod=4), dict(smile=.4, brow=.5, look=-.6), bg="st", sfx="chime"),
    NR("စူပါထဲ ရောက်တော့… ထီးကို ထီးထားတဲ့နေရာမှာ ထားခဲ့တယ် 🛒", "sh", dict(smile=.8, look=.7), svg=stand, sfx="step"),
    ST("04", "いらっしゃいませ。 傘《かさ》は、ここに 入《い》れてください。", "ကြိုဆိုပါတယ်။ ထီးကို ဒီမှာ ထည့်ထားပါ။", dict(smile=.6, nod=3), prop=stand),
    RC("05", "はい、わかりました。", "ဟုတ်ကဲ့၊ သိပါပြီ။", dict(smile=.8, nod=3), bg="sh", prop=stand),
    NR("ဈေးဝယ်ပြီးတော့… ထီးယူဖို့ ပြန်လာတယ် 🌧", "sh", dict(smile=.9, brow=.6, look=.7), svg=umbrella, sfx="chime", dur=1.5),
    RC("06", "傘《かさ》、傘《かさ》……あった！ これだ！", "ထီး ထီး… တွေ့ပြီ! ဒါပဲ!", dict(HAP, shut=0, mouth=.6, look=.6), bg="sh", prop=umbrella, pose={R: "box"}, sfx="twinkle"),
    NR("အိမ်ပြန်ရောက်တော့… 🏠", "rm", dict(smile=.8, look=.7), svg=umbrella, sfx="step"),
    two("07", M, "おかえり。 あれ？ その 傘《かさ》、ちょっと へんだよ。", "ပြန်လာပြီလား။ ဟင်? အဲ့ဒီထီး နည်းနည်းထူးဆန်းနေတယ်။", dict(smile=.4, look=.6), dict(smile=.4, brow=.6, look=-.6, tilt=-3), svg=umbrella),
    two("08", R, "へん？ ぼくの 傘《かさ》だよ。", "ထူးဆန်း? ငါ့ထီးပဲဟာ။", dict(smile=.8, look=.6, nod=3), dict(smile=.4, look=-.6), svg=umbrella),
    two("09", M, "ここに、名前《なまえ》が 書《か》いてあるよ。 「たなか」って。", "ဒီမှာ နာမည်ရေးထားတယ်။ “たなか” တဲ့။", dict(smile=.4, look=.6), dict(smile=.3, brow=.7, look=-.6, tilt=-4), svg=tag, sfx="chime"),
    two("10", R, "えっ！？ ぼくの 傘《かさ》じゃない！？", "ဟင်!? ငါ့ထီး မဟုတ်ဘူး!?", dict(SHOCK, mouth=.7, look=.6), dict(smile=.3, look=-.6), svg=tag, sfx="don"),
    two("11", M, "ほかの 人《ひと》の 傘《かさ》を、持《も》って きたの！？", "တခြားလူရဲ့ ထီးကို ယူလာတာလား!?", dict(SHOCK, look=.6), dict(eye=1.2, brow=1, smile=.2, look=-.6, tilt=-6, shake=.4), sfx="buzz"),
    two("12", R, "ちがう、ちがう！ まちがえたの〜！", "မဟုတ်ဘူး မဟုတ်ဘူး! မှားယူမိတာ~!", dict(SHOCK, mouth=.9, shake=1, tears=1), dict(smile=.3, look=-.6, tilt=-3), sfx="don"),
    two("13", M, "たなかさんも、困《こま》っているよ。 すぐ 返《かえ》しに 行《い》こう。", "たなか ကလည်း အခက်အခဲ ရှိနေမှာပေါ့။ ချက်ချင်း သွားပြန်ပေးရအောင်။", dict(SAD, look=.6), dict(smile=.5, brow=.6, look=-.6, tilt=-3, nod=3)),
    NR("ဆိုင်ကို ပြန်ပြေးတယ်… 🏃☔", "sh", dict(SHOCK, look=.6, shake=.5), svg=rain, sfx="step", dur=1.5),
    RC("14", "すみません！ 傘《かさ》を、まちがえました！", "ဆောရီးပါ! ထီးမှားယူမိပါတယ်!", dict(SHOCK, mouth=.8, look=.6, brow=1), bg="sh", prop=tag, sfx="don"),
    ST("15", "ああ、さっきの お客《きゃく》さん。 たなかさんが 来《き》ましたよ。", "အော်၊ ခုနက ဧည့်သည်ပါလား။ たなか ရောက်လာတယ်နော်။", dict(smile=.5, nod=3)),
    RC("16", "えっ！？ それで、たなかさんは？", "ဟင်!? ဒါနဲ့ たなか က?", dict(smile=.4, brow=.8, look=.6), bg="sh"),
    ST("17", "あなたの 傘《かさ》を、持《も》って 帰《かえ》りましたよ。", "မင်းရဲ့ထီးကို ယူသွားပြီ။", dict(smile=.4, tilt=-3), sfx="don"),
    RC("18", "ええっ！？ ぼくの 傘《かさ》〜！？", "ဟာ!? ငါ့ထီး~!?", dict(SHOCK, mouth=.9, shake=1, tears=1), bg="sh", sfx="buzz"),
    ST("19", "たなかさんも、まちがえたと 言《い》って、すぐ 戻《もど》りますよ。", "たなか ကလည်း မှားယူမိတာ သိပြီး ချက်ချင်း ပြန်လာမယ်တဲ့။", dict(smile=.6, nod=4), sfx="chime"),
    NR("ဆယ်မိနစ်အကြာ… နှစ်ယောက်စလုံး ဦးညွှတ်ပြီး ထီးလဲပေးကြတယ် 🙇🙇", "sh", dict(smile=.9, nod=5), svg=umbrella, sfx="twinkle", dur=2.1),
    RC("20", "ふう……。 やっと、ぼくの 傘《かさ》が 戻《もど》った。", "ဟူး… နောက်ဆုံး ငါ့ထီး ပြန်ရပြီ။", dict(smile=.8, look=.6, nod=3), bg="sh", prop=umbrella),
    ST("21", "ビニール傘《がさ》には、名前《なまえ》を 書《か》くと いいですよ。", "ပလပ်စတစ်ထီးတွေမှာ နာမည်ရေးထားရင် ကောင်းတယ်နော်။", dict(smile=.7, nod=4), prop=tag, sfx="chime"),
    NR("နောက်နေ့… မိုးထပ်ရွာတယ် 🌧", "rm", dict(smile=.8, look=.7), svg=rain, sfx="step", dur=1.5),
    two("22", M, "リオ、傘《かさ》に 名前《なまえ》、書《か》いた？", "Rio၊ ထီးမှာ နာမည်ရေးပြီးပြီလား?", dict(smile=.6, look=.6), dict(smile=.7, brow=.4, look=-.6, tilt=-3)),
    two("23", R, "うん！ ばっちり！ 見《み》て！", "အင်း! အပြည့်အဝ! ကြည့်စမ်း!", dict(smile=1, brow=.7, look=.6, nod=4), dict(smile=.4, look=-.6), svg=bigname, sfx="twinkle"),
    two("24", M, "えっ……。 ちょっと 大《おお》きすぎない？", "ဟင်… နည်းနည်း ကြီးလွန်းနေတယ်မလား?", dict(smile=.4, look=.6), dict(eye=1.15, brow=.9, smile=.2, look=-.6, tilt=-4), svg=bigname),
    two("25", R, "大《おお》きい ほうが、まちがえないよ！", "ကြီးတာက မမှားနိုင်ဘူးလေ!", dict(smile=1, brow=.6, look=.6, nod=4), dict(smile=.3, look=-.6), svg=bigname, sfx="boing"),
    dict(RC("26", "（心《こころ》の声《こえ》）……でも、はずかしい……。", "(စိတ်ထဲက) …ဒါပေမဲ့ ရှက်စရာကြီး…", dict(SAD, mouth=.4, look=.6, smile=.2), bg="rm", prop=bigname), inner=1, sfx="fall", post=.7),
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းရော ထီးမှားယူမိဖူးလား? 👇<br>1 = မှားယူဖူးတယ်　2 = မမှားဖူးသေးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("傘《かさ》で使《つか》う言葉《ことば》！",
         [("傘立《かさた》て", "ထီးထားတဲ့ နေရာ ☂️"),
          ("ビニール傘《がさ》", "ပလပ်စတစ်ထီး 🌂"),
          ("まちがえました", "မှားယူမိပါတယ် 🙇"),
          ("名前《なまえ》を 書《か》く", "နာမည်ရေးပါ ✍️")])
