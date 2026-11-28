"""Puppet EP.7 — 行かない？ (rising vs falling ない). Full body, AivisSpeech にせ / コハク. python ep.py script_ep7"""
OUT = "puppet_ep7.mp4"
MUSIC = "n3/snd/out/bgm_wholesome.mp3"
BG = {"two": ("pp_bg_park_autumn.png", 3), "cu": ("pp_bg_park_autumn.png", 8)}
FULL = {"rio": "casual", "mio": "casual"}
FULL_FIT = (128, .44)   # whole body, head to shoes, inside the picture
HOOK = "ဂျပန်မလေးကို ချိန်းတွေ့ဖို့ ဖိတ်တာ<br>အသံ တစ်ခု မှားသွားလို့… 🍁😳"

EP = [
    dict(who="rio", v="a7_01", gain=0.27, shot="two", jp="ミオ！ 今週末《こんしゅうまつ》、紅葉《こうよう》、見《み》に行《い》かない。", mm="Mio! ဒီစနေတနင်္ဂနွေ ရွက်နီ… သွားမကြည့်ဘူး။",
         enter={"rio": (-300, 1.2)}, ex={"rio": dict(smile=.7, look=.6, eye=1.05), "mio": dict(look=-.6, smile=.6)}, pose={"rio": "wave"}),
    dict(who="mio", v="a7_02", gain=0.25, shot="two", jp="え……行《い》かないの？", mm="ဟင်… မသွားဘူးလား?", sfx="fall",
         ex={"mio": dict(droop=1, worry=1, eye=.85, lookup=-.5, smile=0, look=-.5), "rio": dict(look=.6, smile=.5)}, post=.3),
    dict(who="rio", v="a7_03", gain=0.36, shot="rio", jp="ちがう、ちがう！ [一緒《いっしょ》に行《い》きたい]の！", mm="မဟုတ်ဘူး မဟုတ်ဘူး! အတူတူ သွားချင်တာ!",
         ex={"rio": dict(eye=1.2, brow=.8, worry=.6, sweat=1, shake=1, blush=.6)}, pose={"rio": "scratch"}),
    dict(who="mio", v="a7_04", gain=0.23, shot="two", jp="じゃあ、「行《い》かない？」って、[上《あ》げて]言《い》って。", mm="ဒါဆို「行かない？」ကို အသံ အတက်နဲ့ ပြောကြည့်။ ↗",
         ex={"mio": dict(smile=.7, brow=.3, tilt=5, look=-.6), "rio": dict(look=.6, worry=.4, smile=.2)}, pose={"mio": "point"}),
    dict(who="rio", v="a7_05", gain=0.23, shot="two", jp="い……行《い》かない……？", mm="သ… သွားကြမလား…?",
         ex={"rio": dict(blush=1.2, worry=.7, eye=.9, lookup=-.4, look=.4, smile=.2), "mio": dict(look=-.6, smile=.5)}, pose={"rio": "point_self"}),
    dict(who="mio", v="a7_06", gain=0.25, shot="mio", jp="もっと元気《げんき》に！", mm="ပိုပြီး အားရှိရှိ!",
         ex={"mio": dict(smile=1, eye=1.1, brow=.4, bounce=.6)}, pose={"mio": "clap"}),
    dict(who="rio", v="a7_07", gain=0.20, shot="two", jp="紅葉《こうよう》、[見《み》に行《い》かない]？！", mm="ရွက်နီ သွားကြည့်ကြမလား?! 🍁", sfx="twinkle", zoom=[1.0, 1.08],
         ex={"rio": dict(smile=1, eye=1.15, spark=1, blush=.6, look=.6), "mio": dict(look=-.6, eye=1.1, blush=.6, smile=.7)}, pose={"rio": "thumb"}),
    dict(who="mio", v="a7_08", gain=0.23, shot="mio", jp="うん、行《い》く！", mm="အင်း၊ သွားမယ်!", sfx="heart",
         ex={"mio": dict(happy=1, smile=1, blush=1.2)}, end={"mio": dict(happy=1, smile=1, blush=1.3, hearts=1)}),
    dict(who="rio", v="a7_09", gain=0.22, shot="two", jp="やったー！", mm="ဟေး… ရပြီ!",
         ex={"rio": dict(happy=1, smile=1, bounce=1, blush=.8, look=.6), "mio": dict(smile=1, blush=.8, look=-.6)}, pose={"rio": "clap"}),
    dict(who="mio", v="a7_10", gain=0.26, shot="two", jp="でも、リオくんの[おごり]ね。", mm="ဒါပေမဲ့… Rio ဒကာခံနော်။ 😏",
         ex={"mio": dict(smile=.8, shut=.6, tilt=-6, look=-.6, blush=.4), "rio": dict(look=.6, happy=.6, smile=.8)}, pose={"mio": "shh"}),
    dict(who="rio", v="a7_11", gain=0.26, shot="two", jp="……はい。", mm="…ဟုတ်ကဲ့။", sfx="fall",
         ex={"rio": dict(droop=1, sweat=1, eye=.8, smile=.2, wavy=1, look=.6), "mio": dict(happy=1, smile=1, look=-.6)}, post=.5),
    dict(shot="two_up", dur=2.4, mm="", ex={"rio": dict(happy=1, smile=1, blush=.6, look=.6), "mio": dict(happy=1, smile=1, blush=.8, look=-.6)},
         pose={"rio": "wave", "mio": "wave"}),
]
RECAP = ("行《い》かない？",
         [("行《い》かない？ ↗", "သွားကြမလား? (ဖိတ်ခေါ်တာ)"),
          ("行《い》かない。 ↘", "မသွားဘူး"),
          ("一緒《いっしょ》に〜たい", "အတူတူ …ချင်တယ်"),
          ("おごり", "ဒကာခံတာ / ပိုက်ဆံ ရှင်းပေးတာ")])
