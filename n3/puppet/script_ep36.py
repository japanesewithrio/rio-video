"""Puppet EP.36 — 年賀状で大失敗！？ (Claude's script in Ye's style). Rio posts his nengajo too late (after 25 Dec), next year posts on time; twist: all 20 cards are addressed to his own house. Cold open; in-person scenes only. AivisSpeech にせ / コハク / 阿井田 茂. MUSIC=None."""
import os, wave
import numpy as np
OUT = "puppet_ep36.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "st": "pp_bg_street_autumn.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန် 年賀状 ၂၀ ရွက် ရေးပြီး ပို့တာ<br>ဘာကြောင့် ကိုယ့်ဆီပဲ ပြန်ရောက်လာတာလဲ!? 😱💌"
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
def nenga(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-160' y='-110' width='320' height='220' rx='14' fill='#fffdf4' %s/>" % LN
    s += "".join("<rect x='%d' y='-92' width='30' height='36' fill='none' stroke='#d8362a' stroke-width='3'/>" % (30 + i * 36) for i in range(3))
    s += "<text x='-55' y='5' font-size='72' fill='#d8362a' %s>年賀</text><text x='-55' y='85' font-size='44' fill='#222' %s>あけおめ</text>" % (JF, JF)
    return s + "</g>"
def cal25(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-150' y='-150' width='300' height='300' rx='22' fill='#fffdf4' %s/><rect x='-150' y='-150' width='300' height='80' rx='22' fill='#d8362a' %s/>" % (LN, LN)
    s += "<text y='-92' font-size='56' fill='#fff' %s>12月</text><text y='30' font-size='130' fill='#222' %s>25</text><text y='115' font-size='52' fill='#d8362a' %s>まで！</text>" % (JF, JF, JF)
    return s + "</g>"
def cal28(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-150' y='-150' width='300' height='300' rx='22' fill='#fffdf4' %s/><rect x='-150' y='-150' width='300' height='80' rx='22' fill='#d8362a' %s/>" % (LN, LN)
    s += "<text y='-92' font-size='56' fill='#fff' %s>12月</text><text y='30' font-size='130' fill='#222' %s>28</text><text y='115' font-size='52' fill='#2a7de1' %s>おそい…</text>" % (JF, JF, JF)
    return s + "</g>"
def jan1(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-150' y='-150' width='300' height='300' rx='22' fill='#fffdf4' %s/><rect x='-150' y='-150' width='300' height='80' rx='22' fill='#d8362a' %s/>" % (LN, LN)
    s += "<text y='-92' font-size='56' fill='#fff' %s>1月</text><text y='30' font-size='130' fill='#222' %s>1</text><text y='115' font-size='52' fill='#d8362a' %s>元日</text>" % (JF, JF, JF)
    return s + "</g>"
def post(lt, t):
    s = _pop(lt, 890, 310) + "<rect x='-90' y='-130' width='180' height='290' rx='40' fill='#d8362a' %s/><rect x='-60' y='-70' width='120' height='18' rx='9' fill='#3b2a24'/>" % LN
    s += "<text y='40' font-size='64' fill='#fff' %s>〒</text><rect x='-14' y='160' width='28' height='30' fill='#3b2a24'/>" % JF
    return s + "</g>"
def selfaddr(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-170' y='-120' width='340' height='240' rx='14' fill='#fffdf4' %s/>" % LN
    s += "<text y='-40' font-size='46' fill='#555' %s>あて先</text><text y='50' font-size='74' fill='#d8362a' %s>ぼくの家</text>" % (JF, JF)
    s += "<text y='105' font-size='40' fill='#555' %s>×20まい</text>" % JF
    return s + "</g>"
def V(n, who, **k):
    return dict(who=who, v="t36_" + n, gain=G("t36_" + n), **k)
def RC(n, jp, mm, ex, prop=None, bg="rm", **k):
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def ST(n, jp, mm, ex, prop=None, bg="st", **k):
    if prop: k["svg"] = prop
    return V(n, D, shot="dad", jp=jp, mm=mm, bg=bg, ex={D: ex}, **k)
def NR(mm, bg, ex, dur=1.7, **k):
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, bg="rm", **k):
    return V(n, who, shot="two", jp=jp, mm=mm, bg=bg, ex={R: r, M: m}, **k)
EP = [
    RC("00", "えええ〜！？ これ、ぼくの年賀状《ねんがじょう》〜！？", "ဟာာ~!? ဒါ ငါ့ 年賀状 တွေပါလား~!?", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=selfaddr, sfx="buzz", zoom=(1.35, 1.05)),
    NR("ဒီဇင်ဘာလ… Rio က 年賀状 ရေးနေတယ် ✍️", "rm", dict(smile=.8, look=.6), svg=nenga, sfx="chime"),
    two("01", M, "年賀状《ねんがじょう》、もう書《か》いた？", "年賀状 ရေးပြီးပြီလား?", dict(smile=.8, look=.6), dict(smile=.8, look=-.6)),
    two("02", R, "うん！ 二十枚《にじゅうまい》、買《か》ったよ。", "အင်း! ၂၀ ရွက် ဝယ်ထားတယ်။", dict(smile=1, brow=.5, look=.6), dict(smile=.6, look=-.6), svg=nenga),
    two("02a", M, "年賀状《ねんがじょう》は、「今年《ことし》も、よろしく」のカードだよ。", "年賀状 ဆိုတာ “ဒီနှစ်လည်း ကောင်းကောင်းနေကြရအောင်” ဆိုတဲ့ ကတ်ပါ။", dict(smile=.8, look=.6), dict(smile=.8, look=-.6, tilt=-3), svg=nenga),
    two("02b", R, "いいね！ 友《とも》だち、みんなに書《か》く！", "ကောင်းတာပေါ့! သူငယ်ချင်းအားလုံးကို ရေးမယ်!", dict(smile=1, brow=.6, look=.6, nod=4), dict(smile=.6, look=-.6)),
    two("03", M, "二十五日《にじゅうごにち》までに、出《だ》してね。", "၂၅ ရက်နေ့မတိုင်ခင် ပို့နော်။", dict(smile=.5, look=.6), dict(smile=.7, look=-.6, tilt=-4), svg=cal25),
    two("04", R, "はーい、はーい。", "ဟုတ်ကဲ့၊ ဟုတ်ကဲ့။", dict(smile=1, look=-.6, nod=4), dict(smile=.3, brow=.7, look=-.6, tilt=-5)),
    NR("ဒီဇင်ဘာ ၂၈ ရက်… စာတိုက်ကို သွားတယ် 📮", "st", dict(smile=.7, look=.7), svg=post, sfx="step"),
    RC("05", "年賀状《ねんがじょう》、お願《ねが》いします！", "年賀状 ပို့ပေးပါ!", dict(smile=1, brow=.6, nod=3), bg="st", pose={R: "box"}),
    ST("06", "二十五日《にじゅうごにち》までに 出《だ》すと、元日《がんじつ》に 届《とど》きます。", "၂၅ ရက်မတိုင်ခင် ပို့ရင် ဇန်နဝါရီ ၁ ရက်မှာ ရောက်ပါတယ်။", dict(smile=.5, nod=3), prop=cal25, sfx="chime"),
    ST("07", "今日《きょう》は、二十八日《にじゅうはちにち》です。 おそくなります。", "ဒီနေ့က ၂၈ ရက်ပါ။ နောက်ကျပါလိမ့်မယ်။", dict(smile=.3, brow=.6, tilt=-4), prop=cal28),
    RC("08", "えっ！？ いつ 届《とど》きますか？", "ဟင်!? ဘယ်တော့ ရောက်မလဲ?", dict(SHOCK, mouth=.5, look=.6), bg="st", prop=cal28, sfx="don"),
    ST("09", "たぶん、一月《いちがつ》三日《みっか》ごろです。", "ဇန်နဝါရီ ၃ ရက်လောက်ပေါ့။", dict(smile=.4, brow=.5, tilt=-3)),
    RC("10", "お正月《しょうがつ》が、終《お》わっちゃう〜！", "နှစ်သစ်ကူးကာလ ပြီးသွားတော့မှာပဲ~!", dict(SAD, mouth=.6, look=.6, tears=1), bg="st", sfx="fall"),
    ST("10a", "来年《らいねん》は、早《はや》めに 出《だ》してくださいね。", "နောက်နှစ်တော့ စောစောလေး ပို့ပါနော်။", dict(smile=.8, nod=3), bg="st"),
    RC("10b", "はい！ 来年《らいねん》は、ぜったい！", "ဟုတ်ကဲ့! နောက်နှစ်တော့ သေချာပေါက်!", dict(smile=.8, brow=.6, nod=4), bg="st", pose={R: "thumb"}),
    NR("နောက်တစ်နှစ်… ဒီတစ်ခါတော့ ကြိုပြင်တယ် ⏰", "rm", dict(smile=1, brow=.6), svg=nenga, dur=1.5),
    RC("11", "今年《ことし》は、二十四日《にじゅうよっか》に 出《だ》した！ えらい！", "ဒီနှစ်တော့ ၂၄ ရက်မှာ ပို့လိုက်တယ်! တော်တယ်!", dict(HAP, shut=0), prop=cal25, pose={R: "thumb"}, sfx="twinkle"),
    two("12", M, "いいね！ 住所《じゅうしょ》も、ちゃんと書《か》いた？", "တော်တယ်! လိပ်စာလည်း မှန်မှန်ရေးခဲ့လား?", dict(smile=.8, look=.6), dict(smile=.7, brow=.6, look=-.6, tilt=-3)),
    two("13", R, "もちろん！ 全部《ぜんぶ》、書《か》いたよ。", "ဟုတ်တာပေါ့! အကုန် ရေးထားတယ်။", dict(smile=1, brow=.6, look=.6, nod=3), dict(smile=.4, look=-.6)),
    RC("13a", "二十枚《にじゅうまい》、書《か》くのは、大変《たいへん》だった。 手《て》がいたい。", "၂၀ ရွက် ရေးရတာ ပင်ပန်းတယ်။ လက်ကိုက်တယ်။", dict(SAD, mouth=.5, look=.6, smile=.3), prop=selfaddr),
    two("13b", M, "おつかれさま！ 楽《たの》しみだね。", "ပင်ပန်းသွားပြီနော်! မျှော်လင့်ချက်ကြီးပဲနော်။", dict(smile=.7, look=.6), dict(smile=.9, look=-.6)),
    NR("ဇန်နဝါရီ ၁ ရက်မနက်… စာပို့သမား လာတယ် 📬", "st", dict(smile=.9, look=.7), svg=jan1, sfx="ring"),
    ST("14", "年賀状《ねんがじょう》です。 どうぞ。", "年賀状 ပါ။ ယူပါ။", dict(smile=.8, nod=3), prop=nenga, sfx="chime"),
    RC("15", "わあ、いっぱい来《き》た！ ……あれ？", "ဝူး အများကြီး ရောက်လာတယ်! …ဟင်?", dict(HAP, shut=0, worry=.4), bg="st", prop=nenga),
    RC("16", "全部《ぜんぶ》、ぼくの名前《なまえ》だ……。", "အကုန် ငါ့နာမည်ချည်းပဲ…။", dict(SHOCK, mouth=.5, look=.6), bg="st", prop=selfaddr, sfx="don"),
    ST("17", "あて先《さき》が、全部《ぜんぶ》、このうちでした。", "လိပ်စာက အကုန် ဒီအိမ်ချည်းပါ။", dict(smile=.4, brow=.6, tilt=-4), prop=selfaddr),
    RC("18", "二十枚《にじゅうまい》、ぜんぶ、ぼくに！？", "၂၀ ရွက်လုံး ငါ့ဆီပဲ!?", dict(SHOCK, mouth=.9, shake=1, tears=1), bg="st", prop=selfaddr, sfx="buzz", zoom=(1.3, 1.05)),
    two("19", M, "私《わたし》のは？", "ငါ့ဟာကော?", dict(SAD, look=.6), dict(eye=1.2, brow=1, smile=.2, look=-.6, tilt=-6, shake=.4), bg="st", sfx="don"),
    two("20", R, "来年《らいねん》は、ちゃんと書《か》く……。", "နောက်နှစ်တော့ မှန်အောင် ရေးမယ်…။", dict(SAD, mouth=.5, look=.6), dict(smile=.5, look=-.6), bg="st"),
    ST("20a", "来年《らいねん》は、あて先《さき》を、よく見《み》てくださいね。", "နောက်နှစ်တော့ လိပ်စာကို သေချာကြည့်ပါနော်။", dict(smile=.8, nod=3), prop=selfaddr),
    dict(RC("21", "（心《こころ》の声《こえ》）……ぼくに「よろしく」って、書《か》いた……。", "(စိတ်ထဲက) …ကိုယ့်ကိုယ်ကို “ကျေးဇူးပြု၍” လို့ ရေးမိတာပဲ…", dict(SAD), prop=nenga), inner=1, sfx="fall", post=.7),
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းရော 年賀状 ရေးဖူးလား? 👇<br>1 = ရေးဖူးတယ်　2 = မရေးဖူးသေးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("年賀状《ねんがじょう》で使《つか》う言葉《ことば》！",
         [("年賀状《ねんがじょう》を出《だ》す", "年賀状 ပို့မယ် 💌"),
          ("二十五日《にじゅうごにち》までに出《だ》す", "၂၅ ရက်မတိုင်ခင် ပို့ပါ 📮"),
          ("元日《がんじつ》に届《とど》く", "ဇန်နဝါရီ ၁ ရက်မှာ ရောက်မယ် 🎍"),
          ("住所《じゅうしょ》を書《か》く", "လိပ်စာ ရေးပါ ✍️")])
