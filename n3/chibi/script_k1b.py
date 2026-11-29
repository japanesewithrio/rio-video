"""Chibi story EP.1 v2 — コンビニで困らない！ (walk to the shop, pick a bento, talk to the clerk, walk out)."""
import re
OUT = "chibi_k1b.mp4"; MUSIC = "n3/snd/out/bgm_wholesome.mp3"; TITLE = "コンビニの冒険"; WORDS = 4
ICONS = {"bag": "🛍️", "bento": "🍱", "hashi": "🥢", "q": "❓", "heart": "♡", "chin": "<span style='font-size:50px;color:#e8453c'>チン!</span>"}
ITEMS = {"bento": "🍱", "bag": "🛍️"}
RECAP = [("お願いします", "လိုတယ်၊ ပေးပါ"), ("だいじょうぶです", "မလိုပါဘူး"), ("ふくろ", "အိတ်"), ("あたためる", "အပူပေးမယ်"), ("おはし", "တူ")]
def ruby(s): return re.sub(r"\{(.+?)\|(.+?)\}", r"<ruby>\1<rt style='font-size:24px;color:#ffe08a'>\2</rt></ruby>", s)
def hl(t): return "<span style='background:#3fbf7f;border-radius:14px;padding:0 12px'>" + t + "</span>"
def L(n, who, jp, mm, **k):
    plain = re.sub(r"\{(.+?)\|.+?\}", r"\1", re.sub(r"<[^>]+>", "", jp))
    return dict(v="k1_%02d" % n, who=who, jp=ruby(jp), mm=mm, n=len(plain), **k)
def B(i, d): return dict(id=i, d=d)
EP = [
    L(1, "rio", "コンビニで、これ{言|い}える？", "ကွန်ဗီနီမှာ ဒါကို ပြောတတ်လား?"),
    L(2, "mio", "えっ、なに？", "ဟင်၊ ဘာလဲ?", emo="q"),
    B("B_door", 1.5), B("B_in", 2.2), B("B_pick", 1.1), B("B_walk", 1.5),
    L(3, "clerk", "{袋|ふくろ}は、いりますか？", "အိတ် လိုလား?", icon="bag"),
    L(4, "mio", "えっと……？", "အင်း…?", emo="q"),
    L(5, "rio", "いるなら" + hl("お{願|ねが}いします") + "、<br>いらないなら" + hl("だいじょうぶです") + "！", "လိုရင် お願いします၊ မလိုရင် だいじょうぶです!"),
    L(6, "mio", hl("だいじょうぶです") + "！", "မလိုပါဘူး!"),
    L(7, "clerk", "お{弁当|べんとう}、{温|あたた}めますか？", "ထမင်းဘူး အပူပေးမလား?", icon="bento"),
    L(8, "rio", "{温|あたた}めるなら" + hl("お{願|ねが}いします") + "！", "အပူပေးချင်ရင် お願いします!"),
    L(9, "mio", hl("お{願|ねが}いします") + "！", "ပေးပါ!", emo="heart"),
    B("B_micro", 2.2),
    L(10, "clerk", "お{箸|はし}は、つけますか？", "တူ ထည့်ပေးမလား?", icon="hashi"),
    L(11, "mio", "はい、" + hl("お{願|ねが}いします") + "。", "ဟုတ်၊ ပေးပါ။"),
    B("B_bag", 1.3),
    L(12, "rio", "ほら、{全部|ぜんぶ}" + hl("お{願|ねが}いします") + "と<br>" + hl("だいじょうぶです") + "でOK！", "ကြည့်လေ၊ ဒီနှစ်လုံးနဲ့ အကုန်ရတယ်!"),
    L(13, "rio", "{日本|にほん}の{生活|せいかつ}で{使|つか}える{言葉|ことば}、<br>Rioをフォローしてね！", "ဂျပန်မှာ သုံးလို့ရတဲ့ စကားတွေ၊ Rio ကို Follow လုပ်ပါနော်!", recap_before=1, follow=1),
    L(14, "mio", "バイバーイ！", "ဘိုင်ဘိုင်!", emo="heart"),
    B("B_out", 2.0),
]
SWITCH = "B_door.s+0.8"
TRACKS = {
    "out": {"rio": [("0", -230), ("L1.e+0.2", 330), ("B_door.s", 330), ("B_door.s+0.8", 470)],
            "mio": [("0", -430), ("L2.s", 600), ("B_door.s", 600), ("B_door.s+0.8", 505)]},
    "in": {"rio": [("0", -230), ("B_in.s", -230), ("B_in.s+1.8", 330), ("B_pick.e", 330), ("B_walk.e", 190), ("B_out.s", 190), ("B_out.e", -300)],
           "mio": [("0", -400), ("B_in.s", -400), ("B_in.s+1.9", 450), ("B_pick.e", 450), ("B_walk.e", 480), ("B_out.s", 480), ("B_out.e", -250)],
           "clerk": [("0", 925)]},
}
HAND = ("mio", 125, 190)
ITEMS_ANIM = [
    dict(img="bento", scene="in", show=("B_pick.s", "B_bag.s+0.9"),
         kf=[("B_pick.s", ("abs", 470, 600)), ("B_pick.s+0.8", HAND), ("L7.s+0.1", HAND), ("L7.s+0.8", ("abs", 830, 930)),
             ("B_micro.s", ("abs", 830, 930)), ("B_micro.s+0.5", ("abs", 700, 930)), ("B_micro.s+1.5", ("abs", 700, 930)), ("B_micro.s+2.0", ("abs", 830, 930)), ("B_bag.s", ("abs", 830, 930))]),
    dict(img="bag", scene="in", show=("B_bag.s", "99999"),
         kf=[("B_bag.s", ("abs", 830, 930)), ("B_bag.s+1.0", HAND)]),
]
FX = [("B_micro.s+1.55", 0.9, "chin", 706, 480)]
SFX = [("B_door.s+0.5", "chime"), ("B_in.s", "chime"), ("B_micro.s+0.7", "beep"), ("B_micro.s+0.95", "beep"), ("B_micro.s+1.2", "beep"), ("B_micro.s+1.55", "ding"), ("B_bag.s+0.8", "pop")]
