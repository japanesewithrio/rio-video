"""Kinetic-typography promo 「教科書の日本語、卒業しよう」 (Ye 12/16): film n3/promo/promo.html frame by frame
(render(t) is deterministic) -> n3/puppet/out/promo_textbook.mp4 with n3/promo/music.wav. Trigger: "script_promo1 <ts>" """
import asyncio, os, subprocess, sys
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); P = os.path.join(ROOT, 'n3', 'promo')
html = open(os.path.join(P, 'promo.html'), encoding='utf-8').read().replace("url('fonts/", "url('file://%s/fonts/" % ROOT)
open(os.path.join(P, '_run.html'), 'w', encoding='utf-8').write(html)
OUT = os.path.join(HERE, 'out', 'promo_textbook.mp4'); TMP = OUT + '.tmp.mp4'


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file://' + os.path.join(P, '_run.html')); await pg.wait_for_timeout(1500)
        dur = await pg.evaluate('DUR'); n = int(dur * 30)
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', '30', '-i', '-', '-i', os.path.join(P, 'music.wav'),
                                '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                                '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', TMP], stdin=subprocess.PIPE)
        for i in range(n):
            await pg.evaluate('render(%f)' % (i / 30))
            enc.stdin.write(await pg.screenshot(type='jpeg', quality=92))
        enc.stdin.close(); enc.wait(); await b.close()
        assert enc.returncode == 0
    os.replace(TMP, OUT); print('done', n, OUT)

asyncio.run(main())
sys.exit(0)
