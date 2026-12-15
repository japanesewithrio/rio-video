"""Batch Gemini TTS: several lines of lines.json in ONE multi-speaker call (Rio + Yui), then split per line at the pauses.
A line's file is written only when the split looks right; lines.py (run after this) makes whatever is still missing, one per line.
n3/gv/lines.json: [{"out", "voice", "style", "text"}]. Writes n3/gv/out/<out> (24 kHz mono)."""
import base64, json, os, sys, time, wave, re
import numpy as np

SR = 24000
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "out")
MODELS = ["gemini-2.5-flash-preview-tts", "gemini-2.5-pro-preview-tts"]
NAMES = {"Achird": "Rio", "Laomedeia": "Yui"}
BATCH = 4


def chars(t):
    return len(re.sub(r"[\s、。！？!?…「」〜~ー・,.]", "", t)) or 1


def expected(t):
    return 0.4 + 0.17 * chars(t)


def split(a, texts, sr=SR):
    """cut audio a into len(texts) lines at the clearest pauses; return list of arrays or None if unsure"""
    n = len(texts)
    hop = int(0.01 * sr)
    env = np.array([np.abs(a[i:i + hop]).max() for i in range(0, len(a) - hop + 1, hop)])
    if len(env) == 0 or env.max() <= 0:
        return None
    sil = env < 0.03 * env.max()
    sp = np.where(~sil)[0]
    if len(sp) == 0:
        return None
    s0, s1 = sp[0], sp[-1]
    runs, i = [], s0
    while i <= s1:
        if sil[i]:
            j = i
            while j <= s1 and sil[j]:
                j += 1
            if j - i >= 20:                       # pause of 0.2 s or more inside the speech
                runs.append((j - i, i, j))
            i = j
        else:
            i += 1
    if len(runs) < n - 1:
        return None
    runs.sort(reverse=True)
    pick, rest = runs[:n - 1], runs[n - 1:]
    if n > 1 and rest and pick[-1][0] < 1.3 * rest[0][0]:   # line pauses not clearly longer than pauses inside a line
        return None
    cuts = sorted((b + e) // 2 for _, b, e in pick)
    bounds = [s0] + cuts + [s1 + 1]
    out = []
    for k in range(n):
        seg = sil[bounds[k]:bounds[k + 1]]
        v = np.where(~seg)[0]
        if len(v) == 0:
            return None
        b = bounds[k] + v[0]; e = bounds[k] + v[-1] + 1
        x = a[max(0, (b - 8) * hop):min(len(a), (e + 12) * hop)]
        d = len(x) / sr
        if not (0.35 <= d / expected(texts[k]) <= 2.8):
            return None
        out.append(x)
    return out


def prompt(batch):
    head = ("Read this conversation between two Japanese high-school friends, Rio (a boy) and Yui (a girl), "
            "walking home on a cold snowy night. Casual, natural, young voices at normal speed, acted with feeling. "
            "Leave a clear pause of about one and a half seconds after every line.\n\n")
    return head + "\n".join("%s: %s" % (NAMES[j["voice"]], j["text"]) for j in batch)


def main():
    import requests
    key = os.environ["GEMINI_API_KEY"]
    todo = [j for j in json.load(open(os.path.join(H, "lines.json"))) if not os.path.exists(os.path.join(OUT, j["out"]))]
    todo = [j for j in todo if j["voice"] in NAMES]
    os.makedirs(OUT, exist_ok=True)
    bad = set()
    for g in range(0, len(todo), BATCH):
        batch = todo[g:g + BATCH]
        body = {"contents": [{"parts": [{"text": prompt(batch)}]}],
                "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": [
                    {"speaker": nm, "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": v}}} for v, nm in NAMES.items()]}}}}
        done = False
        for model in [m for m in MODELS if m not in bad]:
            r = requests.post("https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent" % model, params={"key": key}, json=body, timeout=300)
            if not (r.ok and "inlineData" in str(r.json().get("candidates", [{}])[0].get("content", {}))):
                print("batch fail", model, r.status_code, r.text[:160])
                if r.status_code in (404, 400) or (r.status_code == 429 and "PerDay" in r.text):
                    bad.add(model)
                time.sleep(10)
                continue
            pcm = base64.b64decode(r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
            a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
            parts = split(a, [j["text"] for j in batch])
            if parts is None:
                print("batch split unsure", model, [j["out"] for j in batch], "%.1fs" % (len(a) / SR))
                break                                   # leave these lines to lines.py (one per line)
            for j, x in zip(batch, parts):
                with wave.open(os.path.join(OUT, j["out"]), "wb") as w:
                    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
                    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
                print("OK batch", model, j["out"], "%.1fs" % (len(x) / SR))
            done = True
            break
        if not done and len(bad) == len(MODELS):
            break
        time.sleep(7)


if __name__ == "__main__":
    main()
