"""timeline + audio for the code-drawn station video. python3 build.py [--placeholder]"""
import json, os, sys, wave
import numpy as np
SR = 24000; FPS = 30
GV = '/home/claude/rio-video/n3/gv/out'
LINES = [  # (shot, who, wav, jp, mm, extra)
 ('milo_phone', 'milo', 'st_01', 'もしもし、リオ？ 今どこ？', 'ဟဲလို Rio? အခု ဘယ်ရောက်နေပြီလဲ?', {}),
 ('rio_walk_phone', 'rio', 'st_02', '今《いま》、家《いえ》を[出《で》たところ]！', 'အခုပဲ အိမ်က ထွက်လာတာ!', {}),
 ('milo_cu', 'milo', 'st_03', 'えっ、電車《でんしゃ》もうすぐ来《く》るよ！', 'ဟင်! ရထား ခဏနေ ရောက်တော့မှာနော်!', {}),
 ('rio_run', 'rio', 'st_04', '大丈夫《だいじょうぶ》！ 今《いま》、[走《はし》ってるところ]！', 'ရတယ်ရတယ်! အခု ပြေးလာနေတုန်း!', {'tail': 0.9}),
 ('arrive', 'rio', 'st_05', 'はぁ…はぁ… 電車《でんしゃ》は？', 'ဟူး… ဟူး… ရထားကော?', {'lead': 1.7, 'runIn': 1.3}),
 ('milo_point', 'milo', 'st_06', '今《いま》、[出《で》たところ]。', 'အခုလေးတင် ထွက်သွားပြီ။', {'tail': 0.6}),
 ('rio_cu', 'rio', 'st_07', 'うそ〜！', 'ဟာ… မဖြစ်နိုင်ဘူး~!', {'tail': 0.5}),
 ('two', 'milo', 'st_08', '次《つぎ》は三十分後《さんじゅっぷんご》だよ〜。', 'နောက်တစ်စီးက မိနစ် ၃၀ နေမှ လာမယ်~', {'milo': {'mood': 'happy', 'armR': 'chin'}, 'rio': {'mood': 'worried', 'sweat': 0.5}}),
 ('two', 'rio', 'st_09', 'じゃあ、アイス食《た》べよう！', 'ဒါဆို ရေခဲမုန့် စားကြမယ်!', {'rio': {'mood': 'happy', 'armR': 'wave', 'handR': 'peace', 'hopBeat': 1}}),
 ('two', 'milo', 'st_10', 'リオのおごりね！', 'Rio ကျွေးနော်!', {'tail': 0.7, 'milo': {'mood': 'happy', 'armR': 'fist', 'handR': 'thumb', 'hopBeat': 1}, 'rio': {'mood': 'worried', 'sweat': 0.5}}),
 ('two', 'rio', 'st_11', '', '', {'recap': 1, 'tail': 3.0, 'dim': 0.45, 'rio': {'mood': 'happy'}, 'milo': {'mood': 'happy'}}),
 ('two', 'rio', 'st_12', 'リアルな日本語《にほんご》を話《はな》したいなら、リオとミロをフォローしてね！', 'Japanese အစစ်ကို ပြောချင်ရင် Rio နဲ့ Milo ကို Follow လုပ်ထားနော်!', {'outro': 1, 'tail': 0.1, 'rio': {'armR': 'wave', 'mood': 'happy'}, 'milo': {'armR': 'wave', 'mood': 'happy'}}),
 ('two', 'milo', 'st_13', 'バイバーイ！', 'တာ့တာ~!', {'outro': 1, 'lead': 0.1, 'tail': 1.2, 'rio': {'armR': 'wave', 'mood': 'happy'}, 'milo': {'armR': 'wave', 'mood': 'happy', 'hopBeat': 1}}),
]
HOOK = 2.4
def load(name):
    p = os.path.join(GV, name + '.wav')
    if not os.path.exists(p): return None
    w = wave.open(p); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    if w.getnchannels() == 2: x = x.reshape(-1, 2).mean(1)
    if sr != SR: x = np.interp(np.arange(0, len(x), sr / SR), np.arange(len(x)), x)
    nz = np.nonzero(np.abs(x) > 0.01)[0]                    # trim silence
    if len(nz): x = x[max(0, nz[0] - 600): nz[-1] + 1200]
    return x
def main():
    ph = '--placeholder' in sys.argv
    ev = [{'shot': 'hook', 'st': 0.0, 'who': None, 'jp': '', 'mm': '', 'hook': 1}]
    t = HOOK; voices = []
    for shot, who, wav, jp, mm, ex in LINES:
        x = None if ph else load(wav)
        if x is None: x = np.zeros(int(SR * 1.6), np.float32); assert ph, wav
        lead = ex.get('lead', 0.25); tail = ex.get('tail', 0.35)
        cont = ex.get('outro') and ev[-1].get('outro')          # outro lines share one shot
        e = dict(shot=shot, st=round(t, 3), who=who, jp=jp, mm=mm, vs=round(t + lead, 3), vd=round(len(x) / SR, 3))
        for k in ('milo', 'rio', 'hopBeat', 'dim', 'recap', 'outro', 'runIn'):
            if k in ex: e[k] = ex[k]
        if cont: e['cont'] = 1
        ev.append(e); voices.append((t + lead, who, x))
        t += lead + len(x) / SR + tail
    dur = round(t, 3)
    for i, e in enumerate(ev): e['dur'] = round((ev[i + 1]['st'] if i + 1 < len(ev) else dur) - e['st'], 3)
    n = int(dur * SR) + SR
    mix = np.zeros(n, np.float32); env = {'rio': np.zeros(int(dur * FPS) + 2), 'milo': np.zeros(int(dur * FPS) + 2)}
    for st, who, x in voices:
        i = int(st * SR); mix[i:i + len(x)] += x * 0.9
        hop = SR // FPS
        for f in range(len(x) // hop):
            rms = float(np.sqrt(np.mean(x[f * hop:(f + 1) * hop] ** 2)))
            k = int(st * FPS) + f
            if k < len(env[who]): env[who][k] = max(env[who][k], rms)
    for k in env:
        a = env[k]; m = np.percentile(a[a > 0.005], 90) if (a > 0.005).any() else 1
        env[k] = np.clip(a / m, 0, 1).round(3).tolist()
    # sfx: train leaving (clacks fading away) at the end of the run shot
    run = [e for e in ev if e['shot'] == 'arrive'][0]
    t0 = run['st'] - 1.1
    rng = np.random.default_rng(3); k = 0.0
    for j in range(16):
        tt = t0 + j * 0.19 + (0.09 if j % 2 else 0)
        g = 0.35 * (1 - j / 16) ** 1.5
        L = int(0.07 * SR); tt_i = int(tt * SR)
        s = rng.standard_normal(L).astype(np.float32) * np.exp(-np.arange(L) / (0.012 * SR)) + np.sin(2 * np.pi * 70 * np.arange(L) / SR) * np.exp(-np.arange(L) / (0.03 * SR))
        mix[tt_i:tt_i + L] += s * g
    # soft pop when Rio grabs his head, swish on hook
    json.dump({'dur': dur, 'ev': ev, 'env': env}, open('/tmp/ok/st/timeline.json', 'w'), ensure_ascii=False)
    a = np.clip(mix[:int(dur * SR)], -1, 1)
    w = wave.open('/tmp/ok/st/voice.wav', 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes()); w.close()
    print('dur', dur, 'events', len(ev))
main()
