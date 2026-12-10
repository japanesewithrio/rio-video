"""Pattern mini video (~25 s): one pattern, a short Rio & Yui talk in a new scene, then a recap card.
python mini/mini.py mini/lesson.json out.mp4   (needs GEMINI_API_KEY for TTS)
PREVIEW=1 python mini/mini.py mini/lesson.json out_dir   -> still frames only, fake timings, no TTS."""
import json, os, re, subprocess, sys, tempfile, wave
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "steps"))
sys.path.insert(0, os.path.join(ROOT, "story"))
import render_steps as S  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402
import numpy as np  # noqa: E402

W, H = S.W, S.H
PCOL = S.STEP_COL[1]
P_TALK = ("TTS the following short conversation at a Japanese language school. Rio: a young male student, polite and a bit shy. "
          "Yui: his young female teacher, warm and friendly. Natural everyday speed, real conversation, not like an announcer. "
          "Leave a short natural pause between lines.\n")
P_ONE = "Read these lines naturally, warm and friendly, normal speed:\n"


def segs(jp):
    out = []
    for part in re.split(r"(\{[^}]*\})", jp):
        if part:
            out.append((part[1:-1], "p") if part.startswith("{") else (part, "n"))
    return out


def plain(jp):
    return jp.replace("{", "").replace("}", "")


def head(img, s, small=False):
    d = ImageDraw.Draw(img)
    if small:
        d.rounded_rectangle([200, 214, W - 200, 300], 40, fill=(255, 255, 255), outline=PCOL, width=4)
        d.text((W / 2, 257), s["pattern"], font=S.jfont(44), fill=PCOL, anchor="mm")
        return 320
    y = S.pattern_box(img, 250, s["pattern"], PCOL, 72)
    return S.mm_block(d, y + 30, s["pattern_mm"], 44, S.INK)


def title_frame(s, prog):
    img = S.base("PATTERN", prog)
    y = head(img, s)
    d = ImageDraw.Draw(img)
    d.text((W / 2, y + 70), "ဒီ pattern ကို တခြားနေရာမှာ ဘယ်လိုသုံးလဲ", font=S.mfont(40), fill=S.SUB, anchor="mt")
    y = S.avatars(img, y + 200, None, 220)
    for name, cx in (("Rio", W // 2 - 250), ("Yui", W // 2 + 250)):
        role = s["roles"][name]
        rf = S.jfont(38) if re.search(r"[\u3040-\u30ff\u4e00-\u9fff]", role) else S.mfont(38, 600)
        nf = S.jfont(38)
        txt = name + " · "
        tw = d.textlength(txt, font=nf) + d.textlength(role, font=rf)
        x = cx - tw / 2
        d.text((x, y + 24), txt, font=nf, fill=S.SPK_COL[name])
        d.text((x + d.textlength(txt, font=nf), y + 24), role, font=rf, fill=S.SPK_COL[name])
    S.card(img, y + 130, 120, outline=(226, 230, 238), x0=150, x1=W - 150)
    d.text((W / 2, y + 190), s["scene_mm"], font=S.mfont(42, 600), fill=S.INK, anchor="mm")
    return img


def bubble_h(line):
    tmp = Image.new("RGBA", (W, H))
    return S.bubble(tmp, 0, line, size=46, segs=segs(line["jp"]), pcol=PCOL) + 18


def talk_frame(s, n, prog):
    """Line n is being spoken: newest at the bottom, older ones faded, oldest dropped when there is no room."""
    img = S.base("PATTERN", prog)
    y0 = head(img, s, small=True)
    who = s["lines"][n]["who"]
    y0 = S.avatars(img, y0 + 10, who, 140) + 16
    bottom = H - 160
    shown, total = [], 0
    for i in range(n, -1, -1):
        h = bubble_h(s["lines"][i])
        if total + h > bottom - y0:
            break
        shown.insert(0, i)
        total += h
    y = y0
    for i in shown:
        ln = dict(s["lines"][i], jp=plain(s["lines"][i]["jp"]))
        sg = segs(s["lines"][i]["jp"]) if "{" in s["lines"][i]["jp"] else None
        y = S.bubble(img, y, ln, size=46, faded=(i != n), segs=sg, pcol=PCOL if sg else None) + 18
    return img


def end_frame(s, prog):
    img = S.base("PATTERN", prog)
    y = head(img, s)
    d = ImageDraw.Draw(img)
    e = s["end"]
    S.card(img, y + 50, 230, x0=90, x1=W - 90)
    d.text((130, y + 104), e["ok"], font=S.jfont(36), fill=S.GREEN)
    d.text((130, y + 184), e["casual"], font=S.jfont(36), fill=(200, 90, 60))
    y += 340
    d.text((W / 2, y), "မင်းအလှည့် · ပြောကြည့်", font=S.mfont(46, 700), fill=PCOL, anchor="mt")
    y = S.sentence_card(img, y + 90, segs(e["try_jp"]), e["try_kana"], PCOL, True, 60)
    S.mm_block(d, y + 30, e["try_mm"], 42, S.SUB)
    return img


def tts(s, out_wav):
    import story as ST
    turns = [{"who": l["who"], "jp": plain(l["jp"]), "kana": l["kana"]} for l in s["lines"]]
    return ST.build_audio([turns], P_TALK, P_ONE, out_wav, gap=0.2)


def still(img, secs, path):
    n = max(1, int(round(secs * S.FPS)))
    S.encode_still(img.convert("RGB"), n, path, None)
    return n / S.FPS


def build(lesson, out):
    s = json.load(open(lesson, encoding="utf-8"))
    tmp = tempfile.mkdtemp()
    if os.environ.get("PREVIEW"):
        os.makedirs(out, exist_ok=True)
        title_frame(s, 0.1).convert("RGB").save(os.path.join(out, "f0_title.jpg"), quality=90)
        for n in range(len(s["lines"])):
            talk_frame(s, n, (n + 2) / 8).convert("RGB").save(os.path.join(out, "f%d_talk.jpg" % (n + 1)), quality=90)
        end_frame(s, 1.0).convert("RGB").save(os.path.join(out, "f9_end.jpg"), quality=90)
        print("preview frames in", out)
        return
    wav = os.path.join(tmp, "talk.wav")
    b = tts(s, wav)
    voice = S.load_wav(wav)
    SR = S.SR
    nl = len(s["lines"])
    assert len(b) == nl + 1, "split gave %d bounds for %d lines" % (len(b), nl)
    pieces, audio, sfx_at = [], [], []
    TITLE, END = 2.6, 4.5
    total = TITLE + (b[-1] - b[0]) + 0.6 + END

    def add(img, secs, x, cue=None):
        f = os.path.join(tmp, "p%02d.mp4" % len(pieces))
        real = still(img, secs, f)
        pieces.append(f)
        x = np.concatenate([x, np.zeros(max(0, int(real * SR) - len(x)), np.float32)])[:int(real * SR)]
        if cue:
            sfx_at.append((sum(len(a) for a in audio), cue))
        audio.append(x)

    t = 0.0
    add(title_frame(s, 0.05), TITLE, np.zeros(0, np.float32), "ding")
    t += TITLE
    for n in range(nl):
        a, e = b[n], b[n + 1] + (0.6 if n == nl - 1 else 0)
        x = voice[int(a * SR):int(min(e, b[-1]) * SR)]
        add(talk_frame(s, n, (t + (e - a) / 2) / total), e - a, x, "pop")
        t += e - a
    add(end_frame(s, 1.0), END, np.zeros(0, np.float32), "sparkle")
    y = np.concatenate(audio)
    for at, name in sfx_at:
        fx = S.sfx(name)
        m = min(len(fx), len(y) - at)
        if m > 0:
            y[at:at + m] += fx[:m] * S.SFX_GAIN
    aud = os.path.join(tmp, "all.wav")
    with wave.open(aud, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    lst = os.path.join(tmp, "v.txt")
    open(lst, "w").write("".join("file '%s'\n" % f for f in pieces))
    vcat = os.path.join(tmp, "v.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vcat], check=True)
    part = out[:-4] + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vcat, "-i", aud, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", part], check=True)
    os.replace(part, out)
    json.dump({"bounds": b, "secs": len(y) / SR}, open(out[:-4] + ".json", "w"))
    print("mini video", out, round(len(y) / SR, 1), "s, line bounds", [round(v, 2) for v in b])


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
