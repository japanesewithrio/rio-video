"""Chibi mini-game EP.1 — コンビニで困らない！ Voices: AivisSpeech にせ(Rio) / コハク(Mio) / 阿井田 茂(clerk)."""
OUT = "chibi_k1.mp4"
MUSIC = "n3/snd/out/bgm_wholesome.mp3"
TITLE = "コンビニの冒険"
WORDS = 4
ICONS = {"bag": "🛍️", "bento": "🍱", "hashi": "🥢", "q": "❓", "heart": "♡"}
RECAP = [("お願いします", "လိုတယ်၊ ပေးပါ"), ("だいじょうぶです", "မလိုပါဘူး"), ("ふくろ", "အိတ်"), ("あたためる", "အပူပေးမယ်"), ("おはし", "တူ")]
OK1, OK2 = "<span style='background:#3fbf7f;border-radius:14px;padding:0 14px'>お{願|ねが}いします</span>", "<span style='background:#3fbf7f;border-radius:14px;padding:0 14px'>だいじょうぶです</span>"
import re
def ruby(s): return re.sub(r"\{(.+?)\|(.+?)\}", r"<ruby>\1<rt style='font-size:24px;color:#ffe08a'>\2</rt></ruby>", s)
def L(n, who, jp, mm, **k):
    plain = re.sub(r"\{(.+?)\|.+?\}", r"\1", re.sub(r"<[^>]+>", "", jp))
    return dict(v="k1_%02d" % n, who=who, jp=ruby(jp), mm=mm, n=len(plain), **k)
def hl(t): return "<span style='background:#3fbf7f;border-radius:14px;padding:0 12px'>" + t + "</span>"
EP = [
    L(1, "rio", "コンビニで、これ{言|い}える？", "ကွန်ဗီနီမှာ ဒါကို ပြောတတ်လား?"),
    L(2, "mio", "えっ、なに？", "ဟင်၊ ဘာလဲ?", emo="q"),
    L(3, "clerk", "{袋|ふくろ}は、いりますか？", "အိတ် လိုလား?", enter=1, icon="bag"),
    L(4, "mio", "えっと……？", "အင်း…?", emo="q"),
    L(5, "rio", "いるなら" + hl("お{願|ねが}いします") + "、<br>いらないなら" + hl("だいじょうぶです") + "！", "လိုရင် お願いします၊ မလိုရင် だいじょうぶです!"),
    L(6, "mio", hl("だいじょうぶです") + "！", "မလိုပါဘူး!"),
    L(7, "clerk", "お{弁当|べんとう}、{温|あたた}めますか？", "ထမင်းဘူး အပူပေးမလား?", icon="bento"),
    L(8, "rio", "{温|あたた}めるなら" + hl("お{願|ねが}いします") + "！", "အပူပေးချင်ရင် お願いします!"),
    L(9, "mio", hl("お{願|ねが}いします") + "！", "ပေးပါ!", emo="heart"),
    L(10, "clerk", "お{箸|はし}は、つけますか？", "တူ ထည့်ပေးမလား?", icon="hashi"),
    L(11, "mio", "はい、" + hl("お{願|ねが}いします") + "。", "ဟုတ်၊ ပေးပါ။"),
    L(12, "rio", "ほら、{全部|ぜんぶ}" + hl("お{願|ねが}いします") + "と<br>" + hl("だいじょうぶです") + "でOK！", "ကြည့်လေ၊ ဒီနှစ်လုံးနဲ့ အကုန်ရတယ်!"),
    L(13, "rio", "{日本|にほん}の{生活|せいかつ}で{使|つか}える{言葉|ことば}、<br>Rioをフォローしてね！", "ဂျပန်မှာ သုံးလို့ရတဲ့ စကားတွေ၊ Rio ကို Follow လုပ်ပါနော်!", recap_before=1, follow=1),
    L(14, "mio", "バイバーイ！", "ဘိုင်ဘိုင်!", emo="heart"),
]
