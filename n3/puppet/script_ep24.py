"""Puppet EP.24 — 財布を落とした！？ 交番 (Claude's script in Ye's style). Rio loses his wallet; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave
import numpy as np
OUT = "puppet_ep24.mp4"
MUSIC = None
BG = {"two": ("pp_bg_cafe.png", 3), "cu": ("pp_bg_cafe.png", 8), "scenes": {"kb": "kb_bg_in.png", "kv": "of_bg_office.png", "st": "pp_bg_street_autumn.png", "pk": "pp_bg_park_autumn.png", "rm": "pp_bg_room.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန်မှာ ပိုက်ဆံအိတ် ပျောက်ရင်<br>ဘယ်ကို သွားပြောရမလဲ? 😱👛"
R, M = "rio", "mio"
_V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gv", "out")
def _rms(n):
    w = wave.open(os.path.join(_V, n + ".wav")); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = x[np.abs(x) > .01]; return float(np.sqrt((x ** 2).mean())) if len(x) else 1e-3
def G(n):
    return round(min(3, .26 * _rms("a9_20") / _rms(n)), 2)
SHOCK = dict(eye=1.3, brow=1, worry=.8, sweat=1, smile=0, wavy=1, shake=.5, pale=.3)
SAD = dict(droop=1, eye=.85, worry=1, sweat=1, smile=0, pale=.4, brow=.3)
HAP = dict(shut=1, smile=1, spark=1, nod=5, brow=.6)
def V(n, who, **k):
    return dict(who=who, v="t24_" + n, gain=G("t24_" + n), **k)
def PH(n, who, jp, mm, ex, **k):     # phone call: one person per close-up
    return V(n, who, shot=who, jp=jp, mm=mm, bg="nt" if who == M else k.pop("rbg", "st"), ex={who: ex}, pose={who: "phone_ear"}, **k)
def KB(n, who, jp, mm, r, p, **k):   # at the koban: Rio + officer
    return V(n, who, shot="two", jp=jp, mm=mm, bg="kv", staff=True, ex={R: r, M: p}, **k)
EP = [
    dict(V("01", R, shot="rio", jp="アイスも買《か》ったし、帰《かえ》ろう！ ……あれ？ [財布《さいふ》]がない！", mm="ရေခဲမုန့်လည်း ဝယ်ပြီးပြီ၊ ပြန်မယ်! …ဟင်? ပိုက်ဆံအိတ် မရှိတော့ဘူး!", bg="st", ex={R: dict(smile=1, spark=.6, nod=3)}, end={R: dict(SHOCK)})),
    dict(dur=1.7, shot="rio", jp="", mm="Rio က Mio ကို ဖုန်းဆက်တယ်။", bg="st", ex={R: dict(SHOCK)}, pose={R: "phone_ear"}, sfx="ring"),
    PH("02", R, "ミオ！ 大変《たいへん》！ 財布《さいふ》を、落《お》とした！", "Mio! ဒုက္ခပဲ! ပိုက်ဆံအိတ် ပျောက်သွားပြီ!", dict(SHOCK)),
    PH("03", M, "えっ！ すぐ[交番《こうばん》]に行《い》って！", "ဟင်! ရဲကင်းကို ချက်ချင်းသွား!", dict(eye=1.2, brow=.9, smile=.2, tilt=4)),
    PH("04", R, "こうばん……？ こんばんは？", "ကိုးဘန်း…? ကွန်ဘန်ဝ (မင်္ဂလာညပါ) လား?", dict(smile=.3, brow=.8, worry=.4, look=.5)),
    PH("05", M, "ちがうよ！ 小《ちい》さい、おまわりさんの建物《たてもの》！", "မဟုတ်ဘူး! ရဲတွေရှိတဲ့ အဆောက်အအုံ အသေးလေး!", dict(eye=1.15, brow=.8, smile=.2, tilt=-5), sfx="don"),
    dict(dur=2.0, shot="rio", jp="", mm="Rio က 交番 (ရဲကင်း) ကို ပြေးသွားတယ်!", bg="st", ex={R: dict(eye=1.2, worry=.8, sweat=1, smile=0)}, sfx="step"),
    KB("06", R, "すみません！ [財布《さいふ》を落《お》としました]！", "တစ်ဆိတ်လောက်! ပိုက်ဆံအိတ် ပျောက်သွားလို့ပါ!", dict(SHOCK, mouth=.6), dict(smile=.4, brow=.6, tilt=3)),
    KB("07", M, "落《お》ち着《つ》いてください。[どんな財布《さいふ》ですか]？", "စိတ်အေးအေးထားပါ။ ဘယ်လို ပိုက်ဆံအိတ်မျိုးလဲ?", dict(worry=.8, sweat=1, smile=.1), dict(smile=.6, tilt=-2)),
    KB("08", R, "黒《くろ》くて、小《ちい》さくて、かわいいです！", "အမည်းရောင်၊ သေးသေးလေး၊ ချစ်စရာလေးပါ!", dict(smile=.8, spark=.7, blush=.5), dict(smile=.2, brow=.6, tilt=3)),
    KB("09", M, "中《なか》に、何《なに》が入《はい》っていますか？", "အထဲမှာ ဘာတွေ ပါလဲ?", dict(smile=.4, look=.4), dict(smile=.5, brow=.4)),
    KB("10", R, "千円《せんえん》と、[在留《ざいりゅう》カード]と……ポイントカードが二十枚《にじゅうまい》！", "ယန်း ၁၀၀၀၊ နေထိုင်ခွင့်ကတ်၊ ပြီးတော့… point card အချပ် ၂၀!", dict(smile=.7, brow=.7, nod=3), dict(smile=.2, brow=.8, tilt=-4)),
    KB("11", M, "二十枚《にじゅうまい》……。どこで、落《お》としましたか？", "အချပ် ၂၀တဲ့လား…။ ဘယ်မှာ ပျောက်တာလဲ?", dict(smile=.5, sweat=.5), dict(smile=.1, brow=.7, worry=.4, tilt=3)),
    KB("12", R, "それが分《わ》かったら、落《お》としません！", "အဲဒါ သိရင် ပျောက်မလားဗျာ!", dict(eye=1.2, brow=.9, smile=.2, mouth=.6), dict(smile=0, brow=.9, look=-.4), sfx="don"),
    KB("13", M, "……たしかに。では、[遺失届《いしつとどけ》]を書《か》いてください。", "…ဟုတ်သားပဲ။ ဒါဆို ပစ္စည်းပျောက်တိုင်စာ ရေးပေးပါ။", dict(smile=.5, brow=.4), dict(smile=.4, nod=4, tilt=3)),
    KB("14", R, "いしつ……？", "အိရှိစု…?", dict(smile=.2, brow=.9, worry=.5, look=.5, tilt=7), dict(smile=.5, tilt=-2)),
    KB("15", M, "落《お》とし物《もの》の、届《とど》けです。見《み》つかったら、電話《でんわ》します。", "ပစ္စည်းပျောက်ကြောင်း တိုင်တဲ့စာပါ။ တွေ့ရင် ဖုန်းဆက်ပါမယ်။", dict(smile=.6, nod=4), dict(smile=.8, tilt=2)),
    dict(dur=1.7, shot="rio", jp="", mm="Mio ဆီ ထပ်ဖုန်းဆက်တယ်။", bg="st", ex={R: dict(droop=.7, worry=.7, smile=0)}, pose={R: "phone_ear"}, sfx="ring"),
    PH("16", R, "ミオ……。在留《ざいりゅう》カードも、入《はい》ってた……。", "Mio… နေထိုင်ခွင့်ကတ်ပါ ပါသွားတယ်…", dict(SAD, mouth=.2)),
    PH("17", M, "大事《だいじ》なやつじゃん！ 今日《きょう》行《い》った所《ところ》を、全部《ぜんぶ》さがして！", "အဲဒါ အရေးကြီးတာလေ! ဒီနေ့ ရောက်ခဲ့သမျှနေရာ အကုန်ရှာ!", dict(eye=1.2, brow=.9, smile=.2, tilt=4), sfx="don"),
    dict(dur=2.0, shot="rio", jp="", mm="Rio က လိုက်ရှာတယ်…", bg="kb", ex={R: dict(eye=1.2, worry=.8, sweat=1, smile=0, look=.7)}, end={R: dict(eye=1.2, worry=.8, sweat=1, smile=0, look=-.7)}, sfx="step"),
    dict(V("18", R, shot="rio", jp="コンビニにも、ない！ 公園《こうえん》にも、ない！", mm="コンビニ မှာလည်း မရှိဘူး! ပန်းခြံမှာလည်း မရှိဘူး!", bg="pk", ex={R: dict(SHOCK, mouth=.6)})),
    dict(V("19", R, shot="rio", jp="もうだめだ……。ミャンマーに帰《かえ》れない……。", mm="သွားပါပြီ…။ မြန်မာတောင် ပြန်လို့ရတော့မှာ မဟုတ်ဘူး…", bg="pk", ex={R: dict(SAD, tears=1, mouth=.2)}, sfx="fall")),
    dict(dur=1.8, shot="rio", jp="", mm="မောမောနဲ့ အိမ်ပြန်ရောက်တော့…", bg="rm", ex={R: dict(droop=1, smile=0, eye=.7)}, sfx="doors"),
    dict(V("20", R, shot="rio", jp="つかれた……。アイスでも、食《た》べよう。", mm="မောလိုက်တာ…။ ရေခဲမုန့်လေးပဲ စားတော့မယ်။", bg="rm", ex={R: dict(droop=.6, smile=.2, eye=.8)})),
    dict(V("21", R, shot="rio", jp="ん？ [冷凍庫《れいとうこ》]の中《なか》に、黒《くろ》いのが……。", mm="ဟင်? ရေခဲခန်းထဲမှာ အမည်းလေး တစ်ခု…", bg="rm", ex={R: dict(smile=.2, brow=.9, eye=1.2, look=.6)}, sfx="twinkle")),
    dict(V("22", R, shot="rio", jp="財布《さいふ》だーー！！ カチカチだー！！", mm="ပိုက်ဆံအိတ်ဟေ့!! ခဲပြီး မာတောင့်နေပြီ!!", bg="rm", ex={R: dict(eye=1.3, brow=1, smile=1, mouth=.8, shake=.6, spark=1)}, pose={R: "wallet"}, sfx="don")),
    dict(dur=1.8, shot="rio", jp="", mm="တွေ့ရင်လည်း 交番 ကို ပြန်အကြောင်းကြားရတယ်။", bg="st", ex={R: dict(smile=.9, happy=1)}, pose={R: "wallet"}),
    KB("23", R, "おまわりさん！ 財布《さいふ》、[見《み》つかりました]！", "ရဲကြီး! ပိုက်ဆံအိတ် ပြန်တွေ့ပါပြီ!", dict(HAP), dict(smile=.7, tilt=2), pose={R: "wallet"}),
    KB("24", M, "よかったですね。知《し》らせてくれて、ありがとう。", "ကောင်းတာပေါ့။ လာအကြောင်းကြားပေးတာ ကျေးဇူးပါ။", dict(smile=.9, happy=1), dict(smile=.9, nod=4, tilt=2), pose={R: "wallet"}),
    KB("25", M, "それで、どこに、ありましたか？", "ဒါနဲ့ ဘယ်မှာ ပြန်တွေ့တာလဲ?", dict(smile=.4, sweat=.8, look=.5), dict(smile=.5, brow=.6, tilt=4), pose={R: "wallet"}),
    KB("26", R, "……うちの、冷凍庫《れいとうこ》です。", "…ကျွန်တော့်အိမ်က ရေခဲခန်းထဲမှာပါ။", dict(smile=.2, blush=1, sweat=1, look=-.6), dict(smile=0, brow=.8, tilt=-4), pose={R: "wallet"}),
    KB("27", M, "……じゃあ、アイスは、どこですか？", "…ဒါဆို ရေခဲမုန့်ကရော ဘယ်မှာလဲ?", dict(smile=.4, brow=.5), dict(smile=.2, brow=.9, tilt=5), pose={R: "wallet"}),
    KB("28", R, "アイス……？ あっ！！ かばんの中《なか》！！", "ရေခဲမုန့်…? ဟာ!! လွယ်အိတ်ထဲမှာ!!", dict(SHOCK, shake=1, mouth=.7), dict(smile=0, brow=.7, worry=.6), sfx="don"),
    dict(dur=1.8, shot="rio", jp="", mm="အိမ်ပြန်ပြီး လွယ်အိတ်ဖွင့်ကြည့်တော့…", bg="rm", ex={R: dict(SAD)}, pose={R: "juice"}, sfx="fall"),
    dict(V("29", R, shot="rio", jp="ミオ……。財布《さいふ》は冷《つめ》たくて、アイスは、ジュースになった……。", mm="Mio… ပိုက်ဆံအိတ်က အေးစက်နေပြီး ရေခဲမုန့်က ဖျော်ရည် ဖြစ်သွားပြီ…", bg="rm", ex={R: dict(SAD, mouth=.2)}, pose={R: "phone_ear"})),
    PH("30", M, "……次《つぎ》は、アイスの届《とど》けも、出《だ》す？", "…နောက်တစ်ခါ ရေခဲမုန့်အတွက်ပါ တိုင်စာ တင်မလား?", dict(smile=.7, brow=.6, tilt=-6, look=-.3)),
    dict(PH("31", R, "出《だ》しません！！", "မတင်ပါဘူး!!", dict(eye=1.2, brow=.9, smile=.1, mouth=.8, blush=.8), rbg="rm"), sfx="don", post=.5),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("財布《さいふ》を落《お》とした時《とき》！",
         [("財布《さいふ》を落《お》としました", "ပိုက်ဆံအိတ် ပျောက်သွားပါတယ်"),
          ("どんな財布《さいふ》ですか", "ဘယ်လို ပိုက်ဆံအိတ်မျိုးလဲ"),
          ("遺失届《いしつとどけ》", "ပစ္စည်းပျောက်တိုင်စာ"),
          ("見《み》つかりました", "ပြန်တွေ့ပါပြီ")])
