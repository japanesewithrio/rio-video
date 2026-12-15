"""Code-drawn Rio & Milo episode (今、出たところ): add the text layer on GitHub (fonts live there).
Input : n3/rig/st/base.mp4 (1080x1920, picture + sound, drawn by the node/cairo renderer, no text)
        n3/rig/st/timeline.json (events: st, vs, vd, jp, mm, recap/outro flags)
Output: n3/puppet/out/station_ep2.mp4
Overlays: title/hook card, anime subtitles at the top (JP with furigana + Burmese), recap card, Follow button."""
import asyncio, json, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import milo_anime as MA
W, H, FPS = 1080, 1920, 30
TITLE = ('リオとミロ', '第2話', '今《いま》、出《で》たところ！')
HOOK = '"出たところ" ဆိုတာ ဘာလဲ? 🤔'
CARD = ('〜たところ ・ 〜てるところ', 'အခုလေးတင် ~ခဲ့တာ ・ ~နေတုန်း',
        [('家《いえ》を[出《で》たところ]', 'အခုပဲ အိမ်က ထွက်လာတာ'),
         ('電車《でんしゃ》は今《いま》[出《で》たところ]', 'ရထား အခုလေးတင် ထွက်သွားပြီ'),
         ('今《いま》、[走《はし》ってるところ]', 'အခု ပြေးလာနေတုန်း')])


def title_html():
    return MA.page("<div class='title'><div class='t1'>%s ・ %s</div><div class='t2'>%s</div><div class='t3'>%s</div></div>"
                   % (TITLE[0], TITLE[1], MA.ruby(TITLE[2]), HOOK))


def card_html(k):
    rows = ''.join("<div class='ri' style='opacity:%d'><div class='j'>%s</div><div class='m'>%s</div></div>" % (1 if i < k else 0, MA.ruby(j), m)
                   for i, (j, m) in enumerate(CARD[2]))
    return MA.page("<div class='card'><h2 style='font-size:58px;white-space:nowrap'>%s</h2><div class='cm'>%s</div>%s</div>" % (CARD[0], CARD[1], rows))


def main(base, tl, out):
    T = json.load(open(tl, encoding='utf-8'))
    ev, dur = T['ev'], T['dur']
    items = [('title', title_html())] + [('card%d' % k, card_html(k)) for k in range(4)]
    items += [('follow%d' % i, MA.follow_html(1 + 0.06 * np.sin(i / 8 * 2 * np.pi))) for i in range(8)]
    for i, e in enumerate(ev):
        if e.get('jp'): items.append(('sub%d' % i, MA.sub_html(e)))
    tmp = tempfile.mkdtemp()
    ov = asyncio.run(MA.shots(items, tmp))
    ov = {k: np.asarray(v, np.float32) for k, v in ov.items()}

    def layers(t):
        L = []
        if t < 2.4: L.append(('title', min(1, t / 0.15, (2.4 - t) / 0.2)))
        for i, e in enumerate(ev):
            nxt = ev[i + 1]['st'] if i + 1 < len(ev) else dur
            if e.get('jp') and e['vs'] - 0.1 <= t < nxt: L.append(('sub%d' % i, 1))
            if e.get('recap') and e['st'] <= t < nxt:
                k = 1 + sum(t >= e['vs'] + e['vd'] * f for f in (0.3, 0.62))
                L.append(('card%d' % min(3, k), min(1, (t - e['st']) / 0.25)))
            if e.get('outro') and t >= e['st']: L.append(('follow%d' % (int(t * FPS) // 2 % 8), 1))
        return L

    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', base, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                            '-i', base, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                            '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', out], stdin=subprocess.PIPE)
    n = 0
    while True:
        raw = dec.stdout.read(W * H * 3)
        if len(raw) < W * H * 3: break
        f = np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32)
        for k, a in layers(n / FPS):
            o = ov[k]; al = o[..., 3:4] / 255 * a
            f = f * (1 - al) + o[..., :3] * al
        enc.stdin.write(f.clip(0, 255).astype(np.uint8).tobytes()); n += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    print('frames', n, '->', out)


if __name__ == '__main__':
    main(os.path.join(ROOT, 'n3/rig/st/base.mp4'), os.path.join(ROOT, 'n3/rig/st/timeline.json'),
         sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'n3/puppet/out/station_ep2.mp4'))
