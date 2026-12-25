"""Puppet EP.41 — 年末のごみ出し (Ye topic list 12/23, shorter format). Rio puts trash out on 12/31 but year-end collection is off (Nakano city page checked 12/25: 12/31-1/3 no burnable collection; differs by ward). AivisSpeech にせ / コハク / 阿井田 茂. MUSIC=None."""
import os, wave
import numpy as np
OUT = "puppet_ep41.mp4"
MUSIC = None
BG = {"two": ("pp_bg_room.png", 3), "cu": ("pp_bg_room.png", 7), "scenes": {"rm": "pp_bg_room.png", "of": "of_bg_office.png", "nt": "pp_bg_room_night.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "၁၂ လ ၃၁ မှာ အမှိုက်ထုတ်လိုက်တာ… 😱"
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


LNX = LN
def bags(lt, t):
    s = _pop(lt, 890, 300)
    for i, (x, y) in enumerate(((-70, 40), (60, 50), (-5, -50))):
        s += "<ellipse cx='%d' cy='%d' rx='72' ry='80' fill='#3a3f4a' %s/><path d='M%d %d q10 -40 20 0' fill='none' stroke='#3a3f4a' stroke-width='10'/>" % (x, y, LN, x - 10, y - 78)
    return s + "<text y='-135' font-size='40' fill='#3b2a24' %s>🗑 燃やすごみ</text></g>" % JF
def truck(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-150' y='-70' width='200' height='130' rx='12' fill='#f0f4f7' %s/><path d='M50 -40 h70 l30 50 v50 h-100 z' fill='#7fa6c9' %s/>" % (LN, LN)
    s += "<circle cx='-80' cy='70' r='28' fill='#3b2a24'/><circle cx='100' cy='70' r='28' fill='#3b2a24'/>"
    s += "<rect x='-120' y='-140' width='240' height='60' rx='10' fill='#ffffff' %s/><text y='-98' font-size='38' fill='#d8362a' %s>収集お休み</text>" % (LN, JF)
    return s + "</g>"
def calendar(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-140' y='-140' width='280' height='270' rx='16' fill='#ffffff' %s/><rect x='-140' y='-140' width='280' height='60' rx='16' fill='#d8362a' %s/>" % (LN, LN)
    s += "<text y='-98' font-size='38' fill='#ffffff' %s>12月</text>" % JF
    for i, d in enumerate(("30", "31", "1", "2")):
        c = "#d8362a" if d != "30" else "#3b2a24"
        s += "<text x='%d' y='%d' font-size='44' fill='%s' %s>%s</text>" % (-90 + (i % 2) * 180, -20 + (i // 2) * 90, c, JF, d)
    s += "<text x='90' y='-20' font-size='24' fill='#d8362a' %s>休</text><circle cx='90' cy='-35' r='42' fill='none' stroke='#d8362a' stroke-width='6'/>" % JF
    return s + "</g>"
def web(lt, t):
    s = _pop(lt, 890, 300) + "<rect x='-130' y='-140' width='260' height='280' rx='22' fill='#2b2f38' %s/><rect x='-112' y='-115' width='224' height='230' rx='8' fill='#ffffff'/>" % LN
    s += "<rect x='-112' y='-115' width='224' height='40' fill='#2f7de1'/><text y='-87' font-size='24' fill='#ffffff' %s>区のホームページ</text>" % JF
    s += "<text y='-30' font-size='28' fill='#3b2a24' %s>年末年始の</text><text y='10' font-size='28' fill='#3b2a24' %s>ごみ収集</text><text y='62' font-size='30' fill='#d8362a' %s>12/31〜1/3 休み</text>" % (JF, JF, JF)
    return s + "</g>"
def V(n, who, **k):
    return dict(who=who, v="t41_" + n, gain=G("t41_" + n), **k)
def RC(n, jp, mm, ex, prop=None, bg="rm", **k):
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg=bg, ex={R: ex}, **k)
def ST(n, jp, mm, ex, prop=None, bg="st", **k):
    if prop: k["svg"] = prop
    return V(n, D, shot="dad", jp=jp, mm=mm, bg=bg, ex={D: ex}, **k)
def NR(mm, bg, ex, dur=1.0, **k):
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, bg="rm", **k):
    return V(n, who, shot="two", jp=jp, mm=mm, bg=bg, ex={R: r, M: m}, **k)
EP = [
    dict(RC("00", "えええ〜！？ ごみが、のこってる〜！？", "ဟာာ~!? အမှိုက်တွေ ကျန်နေတယ်~!?", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=bags, sfx="buzz", zoom=(1.35, 1.05), bg="st")),
    two("01", M, "リオ、[ごみ収集《しゅうしゅう》は、お休《やす》みだよ]。 年末年始《ねんまつねんし》だから。", "Rio ရေ၊ အမှိုက်ကား မလာဘူးနော်။ နှစ်ကုန် နှစ်သစ်ကူး ပိတ်ရက်လေ။", dict(SAD, look=.6, mouth=.3), dict(smile=.4, brow=.8, look=-.6, tilt=-4), bg="st", svg=truck, sfx="don"),
    NR("Rio ဘာမှားသွားလဲ? အဆုံးထိ ကြည့် 👀", "rm", dict(smile=.8, look=.7), svg=bags, sfx="step"),
    NR("၁၂ လ ၃၀ ရက် ည… 🌙", "nt", dict(smile=.8, look=.7), svg=calendar, sfx="step"),
    RC("02", "今日《きょう》は 大掃除《おおそうじ》！ ごみが いっぱい！ あした 朝《あさ》、出《だ》そう！", "ဒီနေ့ အိမ်ကြီးတစ်ခုလုံး သန့်ရှင်းရေးလုပ်ပြီ! အမှိုက်တွေ အများကြီးပဲ! မနက်ဖြန်မနက် ထုတ်မယ်!", dict(HAP, shut=0, mouth=.6, look=.6), bg="nt", prop=bags, sfx="twinkle"),
    NR("၁၂ လ ၃၁ ရက် မနက်… 🗑️", "st", dict(smile=.8, look=.7), svg=bags, sfx="step"),
    RC("03", "ごみ、出《だ》したよ！ ……あれ？ ほかの ごみが、ぜんぜん ない。", "အမှိုက်ထုတ်ပြီးပြီ! …ဟင်? တခြားအမှိုက်တွေ လုံးဝ မတွေ့ဘူး။", dict(smile=.5, brow=.6, look=.6, worry=.4), bg="st", prop=bags),
    NR("တစ်နာရီလောက် စောင့်တယ်… 🕗", "st", dict(smile=.3, look=.7, worry=.3), svg=truck, sfx="step"),
    RC("04", "ごみの 車《くるま》、おそいな……。", "အမှိုက်ကားက နောက်ကျလိုက်တာ…", dict(SAD, mouth=.4, look=.6, smile=.2), bg="st", prop=truck),
    ST("05", "おはようございます。 今日《きょう》は、ごみ収集《しゅうしゅう》は ありませんよ。 [区《く》の ホームページ]を 見《み》てくださいね。", "မင်္ဂလာပါခင်ဗျာ။ ဒီနေ့ အမှိုက်ကား မလာပါဘူး။ 区 ရဲ့ ဝက်ဘ်ဆိုက်မှာ ကြည့်ပါဦးနော်။", dict(smile=.4, tilt=-3), prop=web),
    RC("06", "えっ！？ じゃあ、この ごみは どうするんですか！？", "ဟင်!? ဒါဆို ဒီအမှိုက်တွေ ဘာလုပ်ရမလဲ!?", dict(SHOCK, mouth=.9, shake=1), bg="st", prop=bags, sfx="buzz"),
    ST("07", "カラスが 来《き》ますよ。 家《いえ》に 持《も》って 帰《かえ》ってください。", "ကျီးကန်းတွေ လာပါလိမ့်မယ်။ အိမ်ပြန်ယူသွားပါခင်ဗျာ။", dict(smile=.4, nod=3), prop=bags),
    RC("08", "はい……。 すみません……。", "ဟုတ်ကဲ့… တောင်းပန်ပါတယ်…", dict(SAD, mouth=.4, look=.6, smile=.2), bg="st", prop=bags, sfx="fall"),
    NR("အမှိုက်အိတ် ၅ လုံး ပြန်ထမ်းလာတယ်… 😮‍💨", "rm", dict(SAD, look=.7), svg=bags, sfx="step"),
    two("09", M, "リオ、ごみ、まだ あるの？ ちょっと におうよ。", "Rio၊ အမှိုက်တွေ ရှိနေသေးလား? နည်းနည်း အနံ့ထွက်နေပြီနော်။", dict(SAD, look=.6), dict(smile=.4, brow=.6, look=-.6, tilt=-3), svg=bags),
    two("10", R, "ホームページに、[一月《いちがつ》三日《みっか》まで お休《やす》み]って 書《か》いてあった……。", "ဝက်ဘ်ဆိုက်မှာ ဇန်နဝါရီ ၃ ရက်အထိ ပိတ်တယ်လို့ ရေးထားတယ်…", dict(SAD, mouth=.4, look=.6, smile=.2), dict(smile=.3, look=-.6), svg=web),
    two("11", M, "年末《ねんまつ》の ごみは、先《さき》に カレンダーを 見《み》ようね。 区《く》に よって ちがうよ。", "နှစ်ကုန်အမှိုက်ကတော့ ကြိုပြီး ပြက္ခဒိန် ကြည့်ထားနော်။ 区 အလိုက် မတူဘူးနော်။", dict(SAD, look=.6, smile=.2), dict(smile=.5, brow=.8, look=-.6, nod=3), svg=calendar),
    dict(RC("12", "（心《こころ》の声《こえ》）……お正月《しょうがつ》まで、ごみと いっしょ……。", "(စိတ်ထဲက) …နှစ်သစ်ကူးထိ အမှိုက်နဲ့ အတူတူနေရတော့မယ်…", dict(SAD, mouth=.4, look=.6, smile=.2), bg="rm", prop=bags), inner=1, sfx="fall", post=.7),
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="📌 save ထားပါ<br>မင်းရော နှစ်ကုန်မှာ အမှိုက်ပစ်ရက် မှားဖူးလား? 👇<br>1 = မှားဖူးတယ်　2 = မမှားဖူးဘူး", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("年末《ねんまつ》の ごみ！",
         [("ごみ収集《しゅうしゅう》", "အမှိုက်ကား/အမှိုက်သိမ်းခြင်း 🚛"),
          ("お休《やす》みです", "ပိတ်ပါတယ် 🚪"),
          ("持《も》って 帰《かえ》る", "ပြန်ယူသွားတယ် 🏠"),
          ("区《く》の ホームページ", "区 ရဲ့ ဝက်ဘ်ဆိုက် 💻")])
