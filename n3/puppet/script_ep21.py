"""Puppet EP.21 — 不在票と再配達！？ (Claude's script in Ye's style). Rio misses a delivery; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave
import numpy as np
OUT = "puppet_ep21.mp4"
MUSIC = None
BG = {"two": ("pp_bg_cafe.png", 3), "cu": ("pp_bg_cafe.png", 8), "scenes": {"st": "pp_bg_street_autumn.png", "rm": "pp_bg_room.png", "nt": "pp_bg_room_night.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန်မှာ ဒီစာရွက်လေး တွေ့ရင်<br>လွှင့်မပစ်နဲ့နော်! 😱📮"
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
    return dict(who=who, v="t21_" + n, gain=G("t21_" + n), **k)
EP = [
    dict(V("01", R, shot="rio", jp="ただいま〜。あれ？ ポストに、[紙《かみ》]がある。", mm="ပြန်ရောက်ပြီ~။ ဟင်? စာတိုက်ပုံးထဲမှာ စာရွက်တစ်ရွက်။", bg="st", ex={R: dict(smile=.7, brow=.4, look=.5)}, pose={R: "slip"})),
    dict(V("02", R, shot="rio", jp="「ご[不在《ふざい》]連絡票《れんらくひょう》」……？ 不在《ふざい》……不合格《ふごうかく》！？", mm="「ご不在連絡票」…? 不在… စာမေးပွဲကျတာလား!?", bg="st", ex={R: dict(SHOCK)}, pose={R: "slip"}, sfx="don")),
    dict(dur=1.7, shot="rio", jp="", mm="Rio က Mio ကို ဖုန်းဆက်တယ်။", bg="rm", ex={R: dict(droop=.6, worry=.6, smile=0)}, pose={R: "phone_ear"}, sfx="ring"),
    dict(V("03", R, shot="rio", jp="ミオ！ 大変《たいへん》！ ポストに、こわい紙《かみ》が入《はい》ってた！", mm="Mio ရေ! ဒုက္ခပဲ! စာတိုက်ပုံးထဲ ကြောက်စရာစာရွက် ရောက်နေတယ်!", bg="rm", ex={R: dict(SHOCK)}, pose={R: "phone_ear"})),
    dict(V("04", M, shot="mio", jp="こわい紙《かみ》？ なんて、書《か》いてある？", mm="ကြောက်စရာ စာရွက်? ဘာရေးထားလဲ?", bg="nt", ex={M: dict(smile=.4, brow=.6, tilt=4)}, pose={M: "phone_ear"})),
    dict(V("05", R, shot="rio", jp="「ご不在《ふざい》連絡票《れんらくひょう》」。ぼく、何《なに》か悪《わる》いこと、した？", mm="「ご不在連絡票」တဲ့။ ငါ ဘာအမှားလုပ်မိလို့လဲ?", bg="rm", ex={R: dict(SAD, mouth=.2)}, pose={R: "phone_ear"})),
    dict(V("06", M, shot="mio", jp="ちがうよ！ それは[不在票《ふざいひょう》]。荷物《にもつ》が来《き》たけど、リオがいなかったの。", mm="မဟုတ်ပါဘူး! ဒါက 不在票။ ပစ္စည်းလာပို့တာ Rio မရှိလို့ ထားခဲ့တာ။", bg="nt", ex={M: dict(smile=.8, brow=.5, tilt=-3)}, pose={M: "phone_ear"})),
    dict(V("07", R, shot="rio", jp="荷物《にもつ》！ じゃあ、もう、もらえないの？", mm="ပစ္စည်း! ဒါဆို မရတော့ဘူးလား?", bg="rm", ex={R: dict(eye=1.2, brow=.8, worry=.8, smile=0)}, pose={R: "phone_ear"})),
    dict(V("08", M, shot="mio", jp="大丈夫《だいじょうぶ》。電話《でんわ》かネットで、[再配達《さいはいたつ》]をお願《ねが》いできるよ。", mm="ရပါတယ်။ ဖုန်း ဒါမှမဟုတ် အင်တာနက်ကနေ ပြန်ပို့ပေးဖို့ တောင်းလို့ရတယ်။", bg="nt", ex={M: dict(happy=1, smile=1, tilt=4)}, pose={M: "phone_ear"})),
    dict(dur=1.7, shot="rio", jp="", mm="Rio က ပို့ဆောင်ရေးကုမ္ပဏီကို ဖုန်းဆက်တယ်။", bg="rm", ex={R: dict(smile=.5, brow=.7)}, pose={R: "phone_ear"}, sfx="ring"),
    dict(V("09", R, shot="rio", jp="すみません！ [再配達《さいはいたつ》]を、お願《ねが》いします！", mm="တစ်ဆိတ်လောက်! ပစ္စည်း ပြန်ပို့ပေးပါခင်ဗျာ!", bg="rm", ex={R: dict(smile=.8, brow=.6, nod=3)}, pose={R: "phone_ear"})),
    dict(V("10", M, shot="mio", jp="はい。何時《なんじ》ごろが、よろしいですか？", mm="ဟုတ်ကဲ့။ ဘယ်အချိန်လောက် အဆင်ပြေပါသလဲ?", bg="nt", ex={M: dict(smile=.8, tilt=3)}, pose={M: "phone_ear"}, girl=True)),
    dict(V("11", R, shot="rio", jp="[午前中《ごぜんちゅう》]で、お願《ねが》いします！", mm="မနက်ပိုင်းမှာ ပို့ပေးပါ!", bg="rm", ex={R: dict(HAP)}, pose={R: "phone_ear"})),
    dict(dur=2.0, shot="rio", jp="", mm="နောက်တစ်နေ့ မနက် ၈ နာရီကတည်းက Rio စောင့်နေတယ်…", bg="rm", ex={R: dict(smile=.7, spark=.6, look=.5)}),
    dict(V("12", R, shot="rio", jp="まだかな〜。まだかな〜。……ちょっとだけ、コンビニに行《い》こう。", mm="မလာသေးဘူးလား~။ …ကွန်ဗီနီ ခဏလေး သွားလိုက်ဦးမယ်။", bg="rm", ex={R: dict(smile=.5, look=.6, brow=.3)}, end={R: dict(smile=1, look=0, spark=.6)})),
    dict(dur=1.7, shot="rio", jp="", mm="၅ မိနစ်ပဲ ကြာပြီး ပြန်လာတော့…", bg="st", ex={R: dict(smile=.9, happy=1)}),
    dict(V("13", R, shot="rio", jp="えーっ！ また、[不在票《ふざいひょう》]！？", mm="ဟာ! နောက်ထပ် 不在票!?", bg="st", ex={R: dict(SHOCK)}, pose={R: "slip"}, sfx="fall")),
    dict(dur=1.7, shot="rio", jp="", mm="Mio ဆီ ထပ်ဖုန်းဆက်ရပြန်ပြီ။", bg="rm", ex={R: dict(droop=1, smile=0, worry=.8)}, pose={R: "phone_ear"}, sfx="ring"),
    dict(V("14", R, shot="rio", jp="ミオ……。五分《ごふん》だけ出《で》たら、来《き》ちゃった……。", mm="Mio… ၅ မိနစ်လေး ထွက်လိုက်တာ လာသွားတယ်…", bg="rm", ex={R: dict(SAD, mouth=.2)}, pose={R: "phone_ear"})),
    dict(V("15", M, shot="mio", jp="時間《じかん》を決《き》めたら、家《いえ》で[待《ま》たなきゃダメ]！", mm="အချိန်ချိန်းထားရင် အိမ်မှာ စောင့်ရမယ်လေ!", bg="nt", ex={M: dict(eye=1.2, brow=.8, smile=.3, tilt=4)}, pose={M: "phone_ear"})),
    dict(V("16", R, shot="rio", jp="はい……。今度《こんど》は、トイレも、行《い》きません！", mm="ဟုတ်ကဲ့… ဒီတစ်ခါ အိမ်သာတောင် မသွားတော့ဘူး!", bg="rm", ex={R: dict(smile=.4, brow=.9, eye=1.1)}, pose={R: "phone_ear"})),
    dict(V("17", M, shot="mio", jp="トイレは、行《い》ってください。", mm="အိမ်သာတော့ သွားပါဦး။", bg="nt", ex={M: dict(smile=.2, brow=.5, tilt=-6, look=-.3)}, pose={M: "phone_ear"})),
    dict(dur=2.2, shot="rio", jp="", mm="တတိယအကြိမ်… Rio တံခါးဝမှာ ထိုင်စောင့်နေတယ်။", bg="rm", ex={R: dict(eye=1.25, brow=.8, smile=.1)}, sfx="chime"),
    dict(V("18", R, shot="rio", jp="来《き》たーーっ！！", mm="လာပြီဟေ့!!", bg="rm", ex={R: dict(HAP, bounce=1, mouth=.6)})),
    dict(V("19", M, shot="two", jp="お届《とど》け物《もの》です。ここに、[サイン]をお願《ねが》いします。", mm="ပစ္စည်းလာပို့ပါတယ်။ ဒီမှာ လက်မှတ်ထိုးပေးပါ။", bg="st", staff=True, ex={R: dict(smile=.9, spark=.5), M: dict(smile=.8, tilt=2)})),
    dict(V("20", R, shot="two", jp="はい！ ずっと、会《あ》いたかったです！", mm="ဟုတ်ကဲ့! တွေ့ချင်နေတာ ကြာပါပြီ!", bg="st", staff=True, ex={R: dict(shut=1, smile=1, blush=1.1, spark=1), M: dict(smile=0, brow=.6, look=-.4)})),
    dict(V("21", M, shot="two", jp="……荷物《にもつ》に、ですよね？", mm="…ပစ္စည်းကို ပြောတာနော်?", bg="st", staff=True, ex={R: dict(smile=.6, sweat=.8), M: dict(smile=0, brow=.9, worry=.7, tilt=-5)})),
    dict(dur=1.7, shot="rio", jp="", mm="Mio ကို သတင်းကောင်း ပြောမယ်။", bg="rm", ex={R: dict(smile=1, happy=1)}, pose={R: "phone_ear"}, sfx="ring"),
    dict(V("22", R, shot="rio", jp="ミオ！ やっと、荷物《にもつ》を[受《う》け取《と》った]よ！", mm="Mio! နောက်ဆုံးတော့ ပစ္စည်း လက်ခံရပြီ!", bg="rm", ex={R: dict(HAP)}, pose={R: "phone_ear"})),
    dict(V("23", M, shot="mio", jp="よかったね！ で、何《なに》を、買《か》ったの？", mm="တော်သေးတာပေါ့! ဒါနဲ့ ဘာဝယ်ထားတာလဲ?", bg="nt", ex={M: dict(smile=.9, brow=.6, tilt=5)}, pose={M: "phone_ear"})),
    dict(V("24", R, shot="rio", jp="すごく大《おお》きい音《おと》の、チャイム！", mm="အသံ အရမ်းကျယ်တဲ့ လူခေါ်ခေါင်းလောင်း!", bg="rm", ex={R: dict(smile=1, spark=1, brow=.6, nod=4)}, pose={R: "box"})),
    dict(V("25", R, shot="rio", jp="いつも寝《ね》ていて、チャイムが聞《き》こえないから！", mm="အမြဲ အိပ်ပျော်နေပြီး ခေါင်းလောင်းသံ မကြားလို့လေ!", bg="rm", ex={R: dict(happy=1, smile=1, nod=3)}, pose={R: "box"})),
    dict(V("26", M, shot="mio", jp="……じゃあ、一回目《いっかいめ》は、寝《ね》てたんだ？", mm="…ဒါဆို ပထမအကြိမ်တုန်းက အိပ်နေတာပေါ့?", bg="nt", ex={M: dict(smile=.2, brow=.9, tilt=-6, look=-.3)}, pose={M: "phone_ear"})),
    dict(V("27", R, shot="rio", jp="……ばれた。", mm="…ပေါ်သွားပြီ။", bg="rm", ex={R: dict(smile=.3, sweat=1, look=.7, blush=.8)}, pose={R: "phone_ear"}, post=.4)),
    dict(dur=2.0, shot="rio", jp="", mm="ခေါင်းလောင်းအသစ် တပ်ပြီးတော့… ညသန်းခေါင်မှာ", bg="nt", ex={R: dict(shut=1, smile=.5, droop=.3)}, sfx="ring2"),
    dict(V("28", R, shot="rio", jp="うるさーーい！！", mm="ဆူလိုက်တာဗျာ!!", bg="nt", ex={R: dict(SHOCK, shake=1, mouth=.8)}, sfx="don", post=.6)),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="Learn with Rio ♡ ကို Follow လုပ်ထားနော်!",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("荷物《にもつ》を受《う》け取《と》る言葉《ことば》！",
         [("不在票《ふざいひょう》", "အိမ်မရှိလို့ ထားခဲ့တဲ့ ပစ္စည်းပို့စာရွက်"),
          ("再配達《さいはいたつ》をお願《ねが》いします", "ပြန်ပို့ပေးပါ"),
          ("午前中《ごぜんちゅう》でお願《ねが》いします", "မနက်ပိုင်းမှာ ပို့ပေးပါ"),
          ("ここにサインをお願《ねが》いします", "ဒီမှာ လက်မှတ်ထိုးပေးပါ")])
