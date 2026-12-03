"""Puppet EP.19 — 携帯ショップで契約！？ (Claude's script in Ye's style). Rio at the phone shop; phone call = separate close-ups. AivisSpeech にせ / コハク."""
import os, wave
import numpy as np
OUT = "puppet_ep19.mp4"
MUSIC = "n3/snd/out/bgm_wholesome.mp3"
BG = {"two": ("pp_bg_cafe.png", 3), "cu": ("pp_bg_cafe.png", 8), "scenes": {"st": "pp_bg_street_autumn.png", "rm": "pp_bg_room.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန်မှာ ဖုန်းလိုင်း ဝယ်ရင်<br>ဘာလိုလဲ သိလား? 📱"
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
    return dict(who=who, v="t19_" + n, gain=G("t19_" + n), **k)
EP = [
    dict(V("01", R, shot="rio", bg="st", jp="スマホ、高《たか》い！ [携帯《けいたい》ショップ]で、安《やす》くしてもらおう！", mm="ဖုန်းကြေး ဈေးကြီးတယ်! ဖုန်းဆိုင်မှာ ဈေးသက်သာအောင် လုပ်မယ်!", ex={R: dict(smile=.6, brow=.6, worry=.3, spark=.5)}, pose={R: "point_self"})),
    dict(dur=1.5, shot="rio", jp="", mm="Rio က ဖုန်းဆိုင်ထဲ ဝင်တယ်။", ex={R: dict(smile=.7, spark=.6)}),
    dict(V("02", M, shot="mio", jp="いらっしゃいませ。今日《きょう》は、どうされましたか？", mm="ကြိုဆိုပါတယ်။ ဒီနေ့ ဘာကိစ္စပါလဲ?", ex={M: dict(smile=.8, tilt=3)}, girl=True)),
    dict(V("03", R, shot="rio", jp="スマホの[料金《りょうきん》]を、安《やす》くしたいです！", mm="ဖုန်းကြေးကို ဈေးသက်သာအောင် လုပ်ချင်ပါတယ်!", ex={R: dict(smile=.9, brow=.5, nod=3)})),
    dict(V("04", M, shot="mio", jp="では、[契約《けいやく》]しますね。[在留《ざいりゅう》カード]は、お持《も》ちですか？", mm="ဒါဆို စာချုပ်ချုပ်ပေးမယ်နော်။ နေထိုင်ခွင့်ကတ် ပါသလား?", ex={M: dict(smile=.7, brow=.3, tilt=3)}, girl=True)),
    dict(V("05", R, shot="rio", jp="はい！ これです！", mm="ပါတယ်! ဒီမှာ!", ex={R: dict(smile=1, brow=.6, nod=5, spark=.5)}, pose={R: "thumb"})),
    dict(V("06", M, shot="mio", jp="……これは、[学生証《がくせいしょう》]ですね。在留《ざいりゅう》カードが、[必要《ひつよう》]です。", mm="…ဒါက ကျောင်းသားကတ်ပါ။ နေထိုင်ခွင့်ကတ် လိုပါတယ်။", ex={M: dict(smile=.3, brow=.6, tilt=-4, look=-.2)}, girl=True)),
    dict(V("07", R, shot="rio", jp="えっ！ 在留《ざいりゅう》カードは、家《いえ》に、あります……。", mm="ဟင်! နေထိုင်ခွင့်ကတ်က အိမ်မှာ ကျန်ခဲ့တယ်…", ex={R: dict(SHOCK)}, sfx="fall")),
    dict(V("08", M, shot="mio", jp="では、お[支払《しはら》い]は、どうしますか？ [口座《こうざ》]ですか？ カードですか？", mm="ဒါဆို ငွေပေးချေမှုက ဘယ်လိုလဲ? ဘဏ်အကောင့်လား? ကတ်လား?", ex={M: dict(smile=.6, brow=.4, tilt=3)}, girl=True)),
    dict(V("09", R, shot="rio", jp="[大丈夫《だいじょうぶ》です]！", mm="OK ပါ! (ရတယ်!)", ex={R: dict(smile=1, brow=.5, nod=5, spark=.5)})),
    dict(V("10", M, shot="mio", jp="……え？ 口座《こうざ》ですか？ カードですか？", mm="…ဟင်? အကောင့်လား? ကတ်လား?", ex={M: dict(smile=.3, brow=.6, tilt=-5, worry=.3)}, girl=True)),
    dict(V("11", R, shot="rio", jp="大丈夫《だいじょうぶ》です！", mm="OK ပါ!", ex={R: dict(smile=1, brow=.5, nod=5)})),
    dict(V("12", M, shot="mio", jp="……あの、「大丈夫《だいじょうぶ》」では、わかりません……。", mm="…ဟို၊ 「大丈夫」ဆိုတာနဲ့ နားမလည်ပါဘူး…", ex={M: dict(smile=.2, brow=.8, tilt=-6, look=-.3, worry=.4)}, girl=True)),
    dict(V("13", R, shot="rio", jp="……また、来《き》ます……。", mm="…နောက်မှ ပြန်လာပါ့မယ်…", ex={R: dict(SAD, mouth=.3)}, end={R: dict(SAD, droop=1, nod=8)}, post=.4)),
    dict(dur=1.5, shot="rio", bg="rm", jp="", mm="Rio က Mio ကို ဖုန်းဆက်တယ်။", ex={R: dict(droop=.6, worry=.6, smile=0)}, pose={R: "phone_ear"}, sfx="ring"),
    dict(V("14", R, shot="rio", bg="rm", jp="ミオ、携帯《けいたい》ショップで、契約《けいやく》できなかった！", mm="Mio ရေ၊ ဖုန်းဆိုင်မှာ စာချုပ် မချုပ်နိုင်ဘူး!", ex={R: dict(eye=1.2, brow=1, worry=1, sweat=1, smile=0, wavy=1, shake=.4)}, pose={R: "phone_ear"})),
    dict(V("15", M, shot="mio", bg="nt", jp="えっ！？ どうして？", mm="ဟင်!? ဘာလို့လဲ?", ex={M: dict(eye=1.25, brow=.9, smile=.2, tilt=5)}, pose={M: "phone_ear"})),
    dict(V("16", R, shot="rio", bg="rm", jp="在留《ざいりゅう》カードを、忘《わす》れた！ それに、「口座《こうざ》ですか？ カードですか？」って聞《き》かれて、「大丈夫《だいじょうぶ》です」って、言《い》った！", mm="နေထိုင်ခွင့်ကတ် မေ့ခဲ့တယ်! ပြီးတော့ 「အကောင့်လား ကတ်လား」မေးတာကို 「大丈夫です」လို့ ဖြေမိတယ်!", ex={R: dict(eye=1.3, brow=1, worry=.8, sweat=1, smile=0)}, pose={R: "phone_ear"})),
    dict(V("17", M, shot="mio", bg="nt", jp="また、それ！？ 「口座《こうざ》です」か、「カードです」で、[答《こた》える]んだよ！", mm="ထပ်ပြီး အဲ့ဒါလား!? 「口座です」ဒါမှမဟုတ် 「カードです」လို့ ဖြေရတာပါ!", ex={M: dict(eye=1.2, brow=.8, smile=.3, tilt=4)}, pose={M: "phone_ear"})),
    dict(V("18", R, shot="rio", bg="rm", jp="口座《こうざ》って、銀行《ぎんこう》のこと？", mm="口座ဆိုတာ ဘဏ်အကောင့်လား?", ex={R: dict(eye=1.15, brow=.8, worry=.5, smile=0, look=.5)}, pose={R: "phone_ear"})),
    dict(V("19", M, shot="mio", bg="nt", jp="そう！ 銀行《ぎんこう》のカードが、あれば、口座《こうざ》で、できるよ！", mm="ဟုတ်တယ်! ဘဏ်ကတ် ရှိရင် 口座နဲ့ လုပ်လို့ရတယ်!", ex={M: dict(happy=1, smile=1, tilt=4, spark=.5)}, pose={M: "phone_ear"})),
    dict(V("20", R, shot="rio", bg="rm", jp="わかった！ 明日《あした》、在留《ざいりゅう》カードと、銀行《ぎんこう》のカードを、持《も》っていく！", mm="သိပြီ! မနက်ဖြန် နေထိုင်ခွင့်ကတ်နဲ့ ဘဏ်ကတ်ယူသွားမယ်!", ex={R: dict(HAP)}, pose={R: "phone_ear"})),
    dict(dur=1.6, shot="rio", jp="", mm="နောက်တစ်နေ့ ဖုန်းဆိုင်မှာ…", ex={R: dict(smile=.8, brow=.5, spark=.5)}),
    dict(V("21", M, shot="mio", jp="いらっしゃいませ。", mm="ကြိုဆိုပါတယ်။", ex={M: dict(smile=.8, tilt=3)}, girl=True)),
    dict(V("22", R, shot="rio", jp="[契約《けいやく》]、お願《ねが》いします！ 在留《ざいりゅう》カードです！", mm="စာချုပ်ချုပ်ပေးပါ! နေထိုင်ခွင့်ကတ် ဒီမှာ!", ex={R: dict(HAP)}, pose={R: "thumb"})),
    dict(V("23", M, shot="mio", jp="はい。お支払《しはら》いは、どうしますか？", mm="ဟုတ်ကဲ့။ ငွေပေးချေမှုက ဘယ်လိုလဲ?", ex={M: dict(smile=.7, brow=.3, tilt=3)}, girl=True)),
    dict(V("24", R, shot="rio", jp="[口座《こうざ》]です！ 銀行《ぎんこう》のカードも、あります！", mm="အကောင့်ပါ! ဘဏ်ကတ်လည်း ပါတယ်!", ex={R: dict(shut=1, smile=1, spark=1, nod=5, brow=.7, bounce=.6)}, pose={R: "thumb"})),
    dict(V("25", M, shot="mio", jp="ありがとうございます。……お待《ま》たせしました。電話番号《でんわばんごう》は、これです。", mm="ကျေးဇူးတင်ပါတယ်။ …စောင့်ရတာ ကြာသွားပါတယ်။ ဖုန်းနံပါတ်က ဒါပါ။", ex={M: dict(happy=1, smile=1, tilt=3)}, girl=True)),
    dict(V("26", R, shot="rio", jp="やった！ ありがとうございます！", mm="ရပြီ! ကျေးဇူးတင်ပါတယ်!", ex={R: dict(happy=1, smile=1, spark=1, bounce=.8, brow=.6)})),
    dict(V("27", M, shot="mio", jp="最後《さいご》に、アンケートに、ご[協力《きょうりょく》]ください。", mm="နောက်ဆုံးအနေနဲ့ စစ်တမ်းလေး ဖြေပေးပါဦး။", ex={M: dict(smile=.7, brow=.4, tilt=3)}, girl=True)),
    dict(V("28", R, shot="rio", jp="[大丈夫《だいじょうぶ》です]！", mm="မလိုပါဘူး!", ex={R: dict(smile=.8, brow=.5, nod=4, sweat=.5)})),
    dict(V("29", M, shot="mio", jp="はい、わかりました。ありがとうございました。", mm="ဟုတ်ကဲ့၊ နားလည်ပါပြီ။ ကျေးဇူးတင်ပါတယ်။", ex={M: dict(smile=1, tilt=3)}, girl=True)),
    dict(V("30", R, shot="rio", jp="あ、[通《つう》じた]！ 今《いま》のは、正《ただ》しい！", mm="အာ၊ ရပြီ! အခုဟာ မှန်တယ်!", ex={R: dict(shut=1, smile=1, spark=1, bounce=.8, blush=.4)}, pose={R: "thumb"}, post=.5)),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("携帯《けいたい》ショップで使《つか》う言葉《ことば》！",
         [("契約《けいやく》したいです", "စာချုပ်ချုပ်ချင်ပါတယ်"),
          ("在留《ざいりゅう》カードは、お持《も》ちですか", "နေထိုင်ခွင့်ကတ် ပါသလား"),
          ("お支払《しはら》いは、どうしますか", "ငွေပေးချေမှု ဘယ်လိုလဲ"),
          ("口座《こうざ》です / カードです", "ဘဏ်အကောင့်ပါ / ကတ်ပါ")])
