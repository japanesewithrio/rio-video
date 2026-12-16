"""Puppet EP.32 — セルフレジで大失敗！？ (Claude's script in Ye's style). Rio begs an apple to beep and buys 50 of them; twist: he comes home with only the receipt. Cold open; phone calls = separate close-ups. AivisSpeech にせ / コハク / 阿井田 茂."""
import os, wave
import numpy as np
OUT = "puppet_ep32.mp4"
MUSIC = None
BG = {"two": ("kb_bg_in.png", 3), "cu": ("kb_bg_in.png", 7), "scenes": {"sh": "kb_bg_in.png", "rm": "pp_bg_room.png", "st": "pp_bg_street_autumn.png"}}
FULL = {"rio": "myanmar", "mio": "myanmar"}
FULL_FIT = (128, .44)
SWAY = 0
HOOK = "ဂျပန် self-checkout မှာ<br>ပန်းသီး ၁ လုံးဝယ်တာ… အလုံး ၅၀!? 😱🍎"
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
def screen(*rows, head="セルフレジ", col="#2a9d5f"):
    """the self-checkout machine; rows = (text, fill) buttons on its screen"""
    def draw(lt, t):
        s = _pop(lt) + "<rect x='-155' y='-200' width='310' height='390' rx='22' fill='#e9ecf2' %s/>" % LN
        s += "<rect x='-135' y='-180' width='270' height='300' rx='10' fill='#fff' %s/><rect x='-135' y='-180' width='270' height='56' rx='10' fill='%s'/>" % (LN, col)
        s += "<text x='0' y='-140' font-size='34' fill='#fff' %s>%s</text>" % (JF, head)
        for i, (tx, c) in enumerate(rows):
            y = -108 + i * 72
            s += "<rect x='-116' y='%d' width='232' height='58' rx='12' fill='%s' %s/><text x='0' y='%d' font-size='31' fill='#222' %s>%s</text>" % (y, c, LN, y + 41, JF, tx)
        on = .35 + .65 * abs(math_sin(t * 5))
        return s + "<rect x='-70' y='144' width='140' height='20' rx='9' fill='#e8463c' opacity='%.2f'/></g>" % on
    return draw
def math_sin(v):
    return float(np.sin(v))
def apple(lt, t):
    s = _pop(lt, 890, 310) + "<path d='M 0 -70 C -130 -140 -170 90 -40 120 C -15 108 15 108 40 120 C 170 90 130 -140 0 -70 Z' fill='#e8463c' %s/>" % LN
    s += "<path d='M 0 -70 q -6 -50 22 -76' stroke='#6b4226' stroke-width='12' fill='none' stroke-linecap='round'/><ellipse cx='58' cy='-116' rx='48' ry='21' fill='#5fae3a' %s transform='rotate(-18 58 -116)'/>" % LN
    s += "<text x='0' y='190' font-size='48' fill='#222' stroke='#fff' stroke-width='9' paint-order='stroke' %s>……シーン</text>" % JF
    return s + "</g>"
def receipt(lt, t):
    s = _pop(lt, 540, 300) + "<g transform='rotate(-6)'><rect x='-105' y='-185' width='210' height='370' rx='8' fill='#fffdf4' %s/>" % LN
    s += "<text x='0' y='-125' font-size='36' fill='#222' %s>レシート</text>" % JF
    s += "<text x='0' y='-40' font-size='31' fill='#333' %s>たまご　250円</text><text x='0' y='15' font-size='31' fill='#333' %s>りんご　180円</text>" % (JF, JF)
    s += "<path d='M -80 55 H 80' stroke='#999' stroke-width='4' stroke-dasharray='10 8'/><text x='0' y='120' font-size='36' fill='#d8362a' %s>合計 430円</text></g>" % JF
    return s + "</g>"
def bag(lt, t):
    s = _pop(lt, 890, 310) + "<path d='M -110 -60 h 220 l -18 210 h -184 z' fill='#a8d5a2' %s/><path d='M -55 -60 q 0 -100 55 -100 q 55 0 55 100' fill='none' stroke='#3b2a24' stroke-width='9'/>" % LN
    return s + "<text x='0' y='60' font-size='42' fill='#222' %s>エコバッグ</text></g>" % JF
S_SCAN = screen(("バーコードを", "#fff3a0"), ("かざしてください", "#fff3a0"))
S_ERR = screen(("エラーです", "#ffc7c2"), ("係員を呼んでいます", "#ffc7c2"), head="！！！", col="#d8362a")
S_FRUIT = screen(("くだもの", "#ffc7c2"), ("やさい", "#cdeec0"), ("パン", "#ffe2b0"), head="バーコードなし")
S_50 = screen(("りんご × 50", "#ffc7c2"), ("9,000円", "#fff3a0"), head="合計", col="#d8362a")
S_CANCEL = screen(("りんご × 50", "#eee"), ("取り消し", "#9fd0ff"), head="間違えたら")
S_OK = screen(("りんご × 1", "#cdeec0"), ("430円", "#fff3a0"), head="合計")
def V(n, who, **k):
    return dict(who=who, v="t32_" + n, gain=G("t32_" + n), **k)
def PH(n, who, jp, mm, ex, bg=None, **k):     # phone call: one person per close-up
    return V(n, who, shot=who, jp=jp, mm=mm, bg=bg or ("rm" if who == M else "st"), ex={who: ex}, pose={who: "phone_ear"}, **k)
def RC(n, jp, mm, ex, prop=None, **k):   # Rio close-up in the shop
    if prop: k["svg"] = prop
    return V(n, R, shot="rio", jp=jp, mm=mm, bg="sh", ex={R: ex}, **k)
def ST(n, jp, mm, ex, prop=None, **k):   # shop staff
    if prop: k["svg"] = prop
    return V(n, D, shot="dad", jp=jp, mm=mm, bg="sh", ex={D: ex}, **k)
def NR(mm, bg, ex, dur=1.8, **k):      # silent beat with Burmese narration
    return dict(dur=dur, shot="rio", jp="", mm=mm, bg=bg, ex={R: ex}, **k)
def two(n, who, jp, mm, r, m, **k):    # Rio + Mio together, in person only, at home
    return V(n, who, shot="two", jp=jp, mm=mm, bg="rm", ex={R: r, M: m}, **k)
def err(**k):
    return RC("00", "えっ、エラー！？ ぼく、何《なに》もしてないよ〜！", "ဟင် error!? ကျွန်တော် ဘာမှ မလုပ်ရသေးဘူးလေ~!", dict(SHOCK, mouth=.9, shake=1, tears=1), prop=S_ERR, sfx="buzz", zoom=(1.35, 1.05), **k)
EP = [
    # cold open: the trouble first
    err(),
    NR("မိနစ် ၁၀ အရင်က… Mio ဆီက ဖုန်းလာတယ်။", "st", dict(smile=.8), pose={R: "phone_ear"}, sfx="ring"),
    PH("01", M, "リオ、帰《かえ》りに、たまごとりんごを買《か》ってきて。", "Rio၊ ပြန်လာရင်း ကြက်ဥနဲ့ ပန်းသီး ဝယ်ခဲ့ပေးပါ။", dict(smile=.7, tilt=-4)),
    PH("02", M, "セルフレジは、バーコードをピッてするだけだよ。", "Self-checkout က barcode ကို “ပိ” ဆို scan ဖတ်ရုံပဲ။", dict(smile=.9, brow=.5, tilt=3)),
    PH("03", M, "でもね、りんごにはバーコードが……", "ဒါပေမဲ့နော်၊ ပန်းသီးမှာက barcode က…", dict(smile=.3, brow=.8, tilt=-3)),
    PH("04", R, "ピッてするだけね！ 簡単《かんたん》、簡単《かんたん》！", "“ပိ” လုပ်ရုံပဲနော်! လွယ်လွယ်လေး!", dict(smile=1, shut=1, nod=5), post=.1),
    NR("(စကားဆုံးအောင် နားမထောင်ခဲ့ဘူး…)", "st", dict(HAP), sfx="twinkle"),
    RC("05", "まずは、たまご。ピッ！ おお〜！", "အရင်ဆုံး ကြက်ဥ။ ပိ! အိုး~!", dict(HAP, bounce=.5), prop=S_SCAN, sfx="beep"),
    RC("06", "次《つぎ》は、りんご。ピッ！ ……あれ？", "နောက်တစ်ခု ပန်းသီး။ ပိ! …ဟင်?", dict(smile=.3, brow=.7, look=.7, tilt=-6), prop=apple),
    RC("07", "りんごさん、おねがい。ピッて言《い》って。", "ပန်းသီးလေးရေ၊ တောင်းပန်ပါတယ်။ “ပိ” လို့ ပြောပေးပါ။", dict(worry=1, smile=.4, sweat=1, look=.7), prop=apple),
    NR("၃ မိနစ်ကြာ ပန်းသီးကို တောင်းပန်နေတယ်… 🍎", "sh", dict(SAD), sfx="fall", svg=apple),
    err(),
    ST("08", "お客様《きゃくさま》。りんごは、しゃべりませんよ。", "Customer ခင်ဗျ။ ပန်းသီးက စကားမပြောတတ်ပါဘူး။", dict(smile=.6, brow=.6, tilt=-4), prop=apple, sfx="boing"),
    RC("09", "すみません。[バーコードがないときは、どうすればいいですか]？", "Sorry ပါ။ Barcode မပါရင် ဘယ်လိုလုပ်ရမလဲခင်ဗျ?", dict(SAD, look=.6), prop=apple),
    ST("10", "画面《がめん》の「くだもの」を押《お》して、数《かず》を入《い》れてください。", "Screen က “အသီး” ကို နှိပ်ပြီး အရေအတွက် ထည့်ပါ။", dict(smile=.9, nod=3), prop=S_FRUIT),
    RC("11", "くだもの、りんご、数《かず》は……ご、ゼロ。できた！", "အသီး၊ ပန်းသီး၊ အရေအတွက်က… ၅၊ ၀။ ရပြီ!", dict(smile=1, brow=.6, look=.7, nod=4), prop=S_FRUIT, sfx="beep"),
    ST("12", "お客様《きゃくさま》……りんごを、五十個《ごじゅっこ》買《か》うんですか？", "Customer ခင်ဗျ… ပန်းသီး အလုံး ၅၀ ဝယ်မှာလားခင်ဗျ?", dict(eye=1.3, brow=1, worry=.6, smile=0), prop=S_50, sfx="don"),
    RC("13", "えええ！？ [すみません、取《と》り消《け》したいです]！", "ဟာ!? တောင်းပန်ပါတယ်၊ cancel လုပ်ချင်လို့ပါ!", dict(SHOCK, mouth=.7, shake=1), prop=S_50, zoom=(1.3, 1.05)),
    ST("14", "はい。間違《まちが》えたときは、この「取《と》り消《け》し」ボタンです。", "ဟုတ်ကဲ့။ မှားသွားရင် ဒီ “cancel (torikeshi)” ခလုတ်ပါ။", dict(smile=.9, nod=3), prop=S_CANCEL),
    ST("15", "袋《ふくろ》は、いりますか？", "အိတ် လိုပါသလား?", dict(smile=.9, tilt=-3), prop=S_OK),
    RC("16", "[袋《ふくろ》は大丈夫《だいじょうぶ》です]。エコバッグがあります。", "အိတ် မလိုပါဘူး။ Eco bag ပါပါတယ်။", dict(HAP, shut=0), prop=bag),
    RC("17", "お金《かね》も払《はら》ったし、完璧《かんぺき》だ。じゃあ、帰《かえ》ります！", "ပိုက်ဆံလည်း ရှင်းပြီးပြီ၊ perfect ပဲ။ ဒါဆို ပြန်ပြီ!", dict(HAP), prop=S_OK, sfx="twinkle"),
    NR("အိမ်ပြန်ရောက်တော့… 🏠", "rm", dict(smile=1, spark=1), dur=1.5),
    # the twist
    two("18", M, "おかえり〜！ たまごとりんごは？", "ပြန်လာပြီလား~! ကြက်ဥနဲ့ ပန်းသီးရော?", dict(smile=1, look=.6), dict(happy=1, smile=1, look=-.6), sfx="chime"),
    two("19", R, "ちゃんと買《か》ったよ。はい、どうぞ！", "သေချာ ဝယ်လာတယ်။ ရော့!", dict(shut=1, smile=1, spark=1, look=.6), dict(smile=.8, look=-.6, tilt=4)),
    two("20", M, "……リオ。これ、レシートだけど。", "…Rio။ ဒါ ပြေစာပဲလေ။", dict(smile=.6, look=.6), dict(eye=1.1, brow=.8, smile=0, look=-.7, tilt=-6), svg=receipt, sfx="don"),
    two("21", R, "えっ。", "ဟင်။", dict(SHOCK, mouth=.4), dict(smile=0, brow=.6, look=-.7), svg=receipt),
    two("22", M, "たまごは、どこ？ りんごは、どこ？ エコバッグは、どこ？", "ကြက်ဥ ဘယ်မှာလဲ? ပန်းသီး ဘယ်မှာလဲ? Eco bag ရော ဘယ်မှာလဲ?", dict(SAD, look=.6), dict(eye=1.25, brow=1, smile=0, look=-.7, shake=.4)),
    dict(RC("23", "（心《こころ》の声《こえ》）……ぜんぶ、レジに置《お》いてきた。", "(စိတ်ထဲက) …အကုန်လုံး ကောင်တာမှာ ထားခဲ့တယ်။", dict(SAD)), inner=1, bg="rm", sfx="fall"),
    NR("Supermarket ကို ပြန်ပြေးသွားတော့…", "st", dict(SHOCK), dur=1.6, sfx="step"),
    ST("24", "お待《ま》ちしてました。今週《こんしゅう》、三回目《さんかいめ》ですね。", "စောင့်နေတာပါ။ ဒီတစ်ပတ်ထဲ ၃ ခါမြောက်နော်။", dict(smile=.9, brow=.5, tilt=-4), prop=bag, sfx="chime"),
    RC("25", "エラーだったのは、機械《きかい》じゃなくて……ぼくでした。", "Error ဖြစ်တာ စက်မဟုတ်ဘူး… ကျွန်တော်ပါ။", dict(SAD, smile=.3, tears=1), prop=bag, post=.6),
    # outro
    dict(who="rio", v="a9_20", gain=0.26, shot="two_up", outro=True, follow=True, jp="リオをフォローしてね！", mm="မင်းရော self-checkout သုံးတတ်ပြီလား? 👇<br>1 = သုံးတတ်တယ်　2 = ကြောက်သေးတယ်", post=1.2,
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}),
    dict(who="mio", v="a9_21", gain=0.21, shot="two_up", follow=True, jp="バイバーイ！", mm="တာ့တာ! 👋",
         ex={R: dict(happy=1, smile=1, look=.6), M: dict(happy=1, smile=1, look=-.6)}, pose={R: "wave", M: "wave"}, post=1.0),
]
RECAP = ("セルフレジで使《つか》う言葉《ことば》！",
         [("バーコードがないときは、どうすればいいですか", "Barcode မပါရင် ဘယ်လိုလုပ်ရမလဲ 🤔"),
          ("すみません、取《と》り消《け》したいです", "Cancel လုပ်ချင်လို့ပါ 🙏"),
          ("袋《ふくろ》は大丈夫《だいじょうぶ》です", "အိတ် မလိုပါဘူး 🛍️"),
          ("間違《まちが》えたときは", "မှားသွားရင် 🔙")])
