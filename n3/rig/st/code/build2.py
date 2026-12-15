"""timeline + audio for EP.2 long (cinematic). python3 build2.py [--placeholder]"""
import json, os, sys, wave
import numpy as np
SR = 24000; FPS = 30
GV = '/home/claude/rio-video/n3/gv/out'
# (shot, who, wav, jp, mm, extra)   wav None = silent shot (extra['len'])
L = [
 ('hook', None, None, '', '', {'len': 3.0, 'hook': 1}),
 ('milo_phone', 'milo', 'lt_01', 'もしもし、リオ？ 今《いま》どこ？', 'ဟဲလို Rio? အခု ဘယ်ရောက်နေပြီလဲ?', {}),
 ('rio_home', 'rio', 'lt_02', 'ごめん！ 今《いま》から家《いえ》を[出《で》るところ]！', 'ဆောရီး! အခု အိမ်က ထွက်တော့မလို့!', {}),
 ('milo_cu', 'milo', 'lt_03', 'えっ、まだ家《いえ》？ 電車《でんしゃ》、あと十分《じゅっぷん》だよ！', 'ဟင်! အိမ်မှာ ရှိသေးတာလား? ရထား နောက် ၁၀ မိနစ်ဆို လာပြီနော်!', {}),
 ('rio_home_ok', 'rio', 'lt_04', '大丈夫《だいじょうぶ》、大丈夫《だいじょうぶ》！', 'ရတယ် ရတယ်!', {}),
 ('feet', None, None, '', '', {'len': 1.3}),
 ('milo_phone2', 'milo', 'lt_05', 'リオ、今《いま》どこ？', 'Rio၊ အခု ဘယ်ရောက်ပြီလဲ?', {}),
 ('rio_run', 'rio', 'lt_06', '今《いま》、[走《はし》ってるところ]！', 'အခု ပြေးလာနေတုန်း!', {}),
 ('milo_hurry', 'milo', 'lt_07', '早《はや》く〜！ 電車《でんしゃ》、もう見《み》えてるよ！', 'မြန်မြန်~! ရထား မြင်နေရပြီနော်!', {'tail': 0.6, 'train': 1}),
 ('arrive', 'rio', 'lt_08', 'はぁ…はぁ… 電車《でんしゃ》は？', 'ဟူး… ဟူး… ရထားကော?', {'lead': 1.7, 'runIn': 1.3}),
 ('milo_point', 'milo', 'lt_09', '今《いま》、[出《で》たところ]。', 'အခုလေးတင် ထွက်သွားပြီ။', {'tail': 0.9}),
 ('rio_cu', 'rio', 'lt_10', 'うそ〜！', 'ဟာ… မဖြစ်နိုင်ဘူး~!', {'tail': 0.4, 'bubble': ['!!', 820, 560, 0.1]}),
 ('two', 'milo', 'lt_11', '次《つぎ》は三十分後《さんじゅっぷんご》だよ〜。', 'နောက်တစ်စီးက မိနစ် ၃၀ နေမှ လာမယ်~', {'milo': {'mood': 'happy', 'armR': 'chin'}, 'rio': {'mood': 'worried', 'sweat': 0.5}}),
 ('rio_sad', 'rio', 'lt_12', '三十分《さんじゅっぷん》も…。', 'မိနစ် ၃၀ တောင်…', {'tail': 0.5, 'bubble': ['😭', 800, 560, 0.6]}),
 ('two', 'rio', 'lt_13', 'じゃあ、ジュース買《か》おう！', 'ဒါဆို ဖျော်ရည် ဝယ်သောက်ကြမယ်!', {'rio': {'mood': 'happy', 'armR': 'wave', 'handR': 'peace', 'hopBeat': 1}, 'c0': [985, 560, 2.3], 'c1': [985, 588, 2.1]}),
 ('milo_cu2', 'milo', 'lt_14', 'リオのおごりね！', 'Rio ကျွေးနော်!', {'milo': {'mood': 'happy', 'armR': 'fist', 'handR': 'thumb'}}),
 ('vending', 'rio', 'lt_15', 'ボタン[押《お》してるところ]… あれ？ 出《で》てこない！', 'ခလုတ် နှိပ်နေတာ… ဟင်? မထွက်လာဘူး!', {'bubble': ['!?', 300, 640, 1.6]}),
 ('milo_cu2', 'milo', 'lt_16', '…お金《かね》、入《い》れた？', '…ပိုက်ဆံ ထည့်ပြီးပြီလား?', {'milo': {'mood': 'annoyed', 'mouth': 'flat', 'look': -0.3, 'gaze': -1}}),
 ('rio_cu_shy', 'rio', 'lt_17', '…今《いま》から[入《い》れるところ]。', '…အခု ထည့်တော့မလို့။', {'tail': 0.5, 'bubble': ['💦', 820, 620, 0.3]}),
 ('two', 'milo', 'lt_18', 'もう〜、リオらしいね！', 'ကဲပါ~ Rio ဆိုတော့လည်း ဒီလိုပဲပေါ့!', {'milo': {'mood': 'happy', 'armL': 'clasp', 'armR': 'chin', 'hopBeat': 1}, 'rio': {'mood': 'worried', 'blush': 1, 'sweat': 0.4}}),
 ('two', 'rio', 'lt_19', 'はい、どうぞ！', 'ရော့၊ ယူပါ!', {'rio': {'mood': 'happy', 'armR': 'point', 'handR': 'relax'}, 'can': [1022, 712], 'c0': [985, 588, 2.1], 'c1': [985, 600, 2.3]}),
 ('milo_cu2', 'milo', 'lt_20', 'ありがとう！', 'ကျေးဇူးပဲ!', {'milo': {'mood': 'happy', 'armR': 'fist', 'handR': 'fist', 'blush': 1}, 'can': 1, 'tail': 0.5}),
 ('later', None, None, '', '', {'len': 2.4, 'later': 1}),
 ('train', 'milo', 'lt_21', 'あっ、電車《でんしゃ》来《き》た！', 'ဟာ၊ ရထား လာပြီ!', {'lead': 1.4, 'tail': 1.2, 'arrive_sfx': 1}),
 ('rio_go', 'rio', 'lt_22', '今度《こんど》こそ乗《の》るぞ！', 'ဒီတစ်ခါတော့ စီးကို စီးရမယ်!', {}),
 ('dusk2', 'milo', 'lt_23', 'リオ、走《はし》らなくていいよ〜。', 'Rio၊ မပြေးလည်း ရပါတယ်~', {'rio': {'runMark': 1, 'mood': 'normal', 'wide': True}, 'milo': {'mood': 'happy', 'armR': 'chin'}, 'tail': 0.6}),
 ('recap', 'rio', 'lt_24', '', '', {'recap': 1, 'lead': 1.0, 'tail': 3.5}),
 ('recap', 'rio', 'st_12', 'リアルな日本語《にほんご》を話《はな》したいなら、リオとミロをフォローしてね！', 'Japanese အစစ်ကို ပြောချင်ရင် Rio နဲ့ Milo ကို Follow လုပ်ထားနော်!', {'outro': 1, 'tail': 0.1, 'rio': {'armR': 'wave', 'mood': 'happy'}, 'milo': {'armR': 'wave', 'mood': 'happy'}, 'c0': [960, 600, 2.2], 'c1': [960, 520, 1.6]}),
 ('recap', 'milo', 'st_13', 'バイバーイ！', 'တာ့တာ~!', {'outro': 1, 'lead': 0.1, 'tail': 1.6, 'end': 1, 'rio': {'armR': 'wave', 'mood': 'happy'}, 'milo': {'armR': 'wave', 'mood': 'happy', 'hopBeat': 1}, 'c0': [960, 520, 1.6], 'c1': [960, 420, 1.3]}),
]
def load(name):
    p = os.path.join(GV, name + '.wav')
    if not os.path.exists(p): return None
    w = wave.open(p); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    if w.getnchannels() == 2: x = x.reshape(-1, 2).mean(1)
    if sr != SR: x = np.interp(np.arange(0, len(x), sr / SR), np.arange(len(x)), x)
    nz = np.nonzero(np.abs(x) > 0.01)[0]
    if len(nz): x = x[max(0, nz[0] - 600): nz[-1] + 1200]
    return x
def clacks(mix, t0, n, g0, fade_out=True, seed=3):
    rng = np.random.default_rng(seed)
    for j in range(n):
        tt = t0 + j * 0.19 + (0.09 if j % 2 else 0); f = (1 - j / n) if fade_out else (j + 1) / n
        g = g0 * f ** 1.5; L = int(0.07 * SR); i = int(tt * SR)
        if i < 0 or i + L > len(mix): continue
        s = rng.standard_normal(L).astype(np.float32) * np.exp(-np.arange(L) / (0.012 * SR)) + np.sin(2 * np.pi * 70 * np.arange(L) / SR) * np.exp(-np.arange(L) / (0.03 * SR))
        mix[i:i + L] += s * g
def main():
    global L
    ph = '--placeholder' in sys.argv
    if '--run' in sys.argv:   # preview of the running part only, with the voices we already have
        L = [x for x in L if x[0] in ('feet', 'milo_phone2', 'rio_run', 'arrive', 'milo_point')]
        L = [(a, b, {'lt_06': 'st_04', 'lt_08': 'st_05', 'lt_09': 'st_06'}.get(c, c), d, e, f) for a, b, c, d, e, f in L]
    ev = []; t = 0.0; voices = []
    for shot, who, wav, jp, mm, ex in L:
        if wav is None:
            e = dict(shot=shot, st=round(t, 3), who=None, jp='', mm='', vs=t, vd=0)
            for k in ('hook', 'later'):
                if k in ex: e[k] = 1
            ev.append(e); t += ex['len']; continue
        x = load(wav) if not ph else None
        if x is None: assert ph, wav; x = np.zeros(int(SR * 1.7), np.float32)
        lead = ex.get('lead', 0.25); tail = ex.get('tail', 0.35)
        e = dict(shot=shot, st=round(t, 3), who=who, jp=jp, mm=mm, vs=round(t + lead, 3), vd=round(len(x) / SR, 3))
        for k, v in ex.items():
            if k not in ('lead', 'tail'): e[k] = v
        ev.append(e); voices.append((t + lead, who, x)); t += lead + len(x) / SR + tail
    dur = round(t, 3)
    for i, e in enumerate(ev): e['dur'] = round((ev[i + 1]['st'] if i + 1 < len(ev) else dur) - e['st'], 3)
    mix = np.zeros(int(dur * SR) + SR, np.float32); env = {'rio': np.zeros(int(dur * FPS) + 2), 'milo': np.zeros(int(dur * FPS) + 2)}
    for st, who, x in voices:
        i = int(st * SR); mix[i:i + len(x)] += x * 0.9; hop = SR // FPS
        for f in range(len(x) // hop):
            k = int(st * FPS) + f
            if k < len(env[who]): env[who][k] = max(env[who][k], float(np.sqrt(np.mean(x[f * hop:(f + 1) * hop] ** 2))))
    for k in env:
        a = env[k]; m = np.percentile(a[a > 0.005], 90) if (a > 0.005).any() else 1
        env[k] = np.clip(a / m, 0, 1).round(3).tolist()
    arr = [e for e in ev if e['shot'] == 'arrive'][0]; clacks(mix, arr['st'] - 1.6, 18, 0.35)               # train leaves
    tr = ([e for e in ev if e['shot'] == 'train'] or [None])[0]
    if tr: clacks(mix, tr['st'] + 0.2, 20, 0.3, fade_out=False, seed=5)   # train comes in
    TX = {'title': ['リオとミロ', '第2話', '今《いま》、出《で》たところ！'], 'hook': ['"出るところ" နဲ့ "出たところ"', 'ဘာကွာလဲ သိလား? 🤔'],
          'card': ['今日のポイント', '⏳ မလုပ်ရသေး → 🏃 လုပ်နေတုန်း → ✅ ပြီးပြီ',
                   [['家《いえ》を[出《で》るところ]', 'အိမ်က ထွက်တော့မလို့ (မထွက်ရသေး)'], ['今《いま》、[走《はし》ってるところ]', 'အခု ပြေးနေတုန်း'], ['電車《でんしゃ》は[出《で》たところ]', 'ရထား အခုလေးတင် ထွက်သွားပြီ']]],
          'later': ['30分後《さんじゅっぷんご》…', '၃၀ မိနစ်အကြာ…'], 'comment': ['မင်းရော အခု ဘာလုပ်နေတုန်းလဲ?', '「今、〜てるところ」 နဲ့ Comment ရေးခဲ့နော် 👇']}
    json.dump(dict({'dur': dur, 'ev': ev, 'env': env}, **TX), open('/tmp/ok/st/timeline2%s.json' % ('_run' if '--run' in sys.argv else ''), 'w'), ensure_ascii=False)
    a = np.clip(mix[:int(dur * SR)], -1, 1)
    w = wave.open('/tmp/ok/st/voice2%s.wav' % ('_run' if '--run' in sys.argv else ''), 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes()); w.close()
    print('dur', dur, 'events', len(ev))
main()
