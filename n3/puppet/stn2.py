import sys, os, asyncio, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ep, puppet as P, fullbody as FB
LN = "#3b2a24"
def t(x, y, s, size=30, fill="#222", anchor="middle", extra=""):
    return "<text x='%d' y='%d' font-size='%d' fill='%s' text-anchor='%s' font-family='Noto Sans CJK JP' font-weight='bold' %s>%s</text>" % (x, y, size, fill, anchor, extra, s)
def wrap(inner): return "<svg xmlns='http://www.w3.org/2000/svg' width='1080' height='608' viewBox='0 0 1080 608'>%s</svg>" % inner
def card(x, y, w=300, rot=-8, col="#2fa86a", name="Rio Card", bal=None):
    h = w * .63
    s = "<g transform='translate(%d %d) rotate(%d)'>" % (x, y, rot)
    s += "<rect x='%d' y='%d' width='%d' height='%d' rx='18' fill='%s' stroke='%s' stroke-width='5'/>" % (-w / 2, -h / 2, w, h, col, LN)
    s += "<rect x='%d' y='%d' width='%d' height='%d' rx='18' fill='#fff' opacity='.18'/>" % (-w / 2, -h / 2, w, h * .38)
    s += "<circle cx='%d' cy='%d' r='%d' fill='#fff' opacity='.9'/>" % (-w / 2 + 62, -h / 2 + 58, 34)
    s += t(-w / 2 + 62, -h / 2 + 72, "R", 44, col)
    s += t(w / 2 - 20, h / 2 - 22, name, 26, "#fff", "end")
    s += t(-w / 2 + 24, h / 2 - 22, "ICカード", 24, "#fff", "start")
    s += "<path d='M %d %d q 14 -14 28 0 M %d %d q 22 -24 44 0' stroke='#fff' stroke-width='5' fill='none' opacity='.8'/>" % (w / 2 - 80, -h / 2 + 50, w / 2 - 92, -h / 2 + 50)
    return s + "</g>"
def scene_tap():
    s = "<rect width='1080' height='608' fill='#cfd5de'/><rect y='470' width='1080' height='138' fill='#bfc4cc'/>"
    s += "<path d='M 120 608 L 380 150 L 1000 150 L 1000 608 Z' fill='#9aa3b0' stroke='%s' stroke-width='6'/>" % LN       # gate body
    s += "<path d='M 380 150 L 520 110 L 1040 110 L 1000 150 Z' fill='#b4bcc8' stroke='%s' stroke-width='5'/>" % LN
    s += "<rect x='540' y='170' width='380' height='170' rx='22' fill='#2c63c9' stroke='%s' stroke-width='6'/>" % LN         # blue touch panel
    s += "<rect x='575' y='200' width='310' height='110' rx='55' fill='#4a86f0' stroke='#fff' stroke-width='5'/>"
    s += "<path d='M 690 250 q 40 -34 80 0 M 670 270 q 60 -56 120 0' stroke='#fff' stroke-width='8' fill='none' stroke-linecap='round'/>"
    s += "<circle cx='640' cy='360' r='22' fill='#e03a3a' stroke='%s' stroke-width='4'/>" % LN
    s += "<rect x='690' y='346' width='230' height='50' rx='8' fill='#101822' stroke='%s' stroke-width='4'/>" % LN
    s += t(805, 383, "残額不足", 34, "#ff5a5a")
    s += "<rect x='420' y='470' width='520' height='20' rx='8' fill='#e03a3a' stroke='%s' stroke-width='4'/>" % LN       # red flap
    s += "".join("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='#e03a3a' stroke-width='5'/>" % (700 + a * 26, 140, 690 + a * 40, 100) for a in range(-3, 4))
    s += card(560, 330, 330, -14)
    return wrap(s)
def passenger(x, seated, col, hair, kind=0):
    y0 = 392 if seated else 470; s = "<g transform='translate(%d 0)'>" % x
    if seated:
        s += "<rect x='-34' y='%d' width='68' height='36' rx='12' fill='#35466b' stroke='%s' stroke-width='3'/>" % (y0, LN)
        s += "<rect x='-32' y='%d' width='64' height='66' rx='22' fill='%s' stroke='%s' stroke-width='3'/>" % (y0 - 72, col, LN)
        s += "<circle cx='0' cy='%d' r='27' fill='#f0c9a4' stroke='%s' stroke-width='3'/><path d='M -28 %d Q -26 %d 0 %d Q 26 %d 28 %d Q 12 %d -28 %d Z' fill='%s'/>" % (y0 - 100, LN, y0 - 102, y0 - 134, y0 - 134, y0 - 134, y0 - 102, y0 - 118, y0 - 102, hair)
        if kind: s += "<rect x='-12' y='%d' width='26' height='38' rx='4' fill='#222' stroke='%s' stroke-width='2'/><rect x='-9' y='%d' width='20' height='28' fill='#8fd0f5'/>" % (y0 - 58, LN, y0 - 54)
    else:
        s += "<rect x='-24' y='%d' width='20' height='118' rx='8' fill='#3d4a63' stroke='%s' stroke-width='3'/><rect x='4' y='%d' width='20' height='118' rx='8' fill='#3d4a63' stroke='%s' stroke-width='3'/>" % (y0 - 40, LN, y0 - 40, LN)
        s += "<rect x='-34' y='%d' width='68' height='128' rx='24' fill='%s' stroke='%s' stroke-width='3'/>" % (y0 - 150, col, LN)
        s += "<path d='M 20 %d L 34 %d' stroke='%s' stroke-width='9' stroke-linecap='round'/>" % (y0 - 130, 230, "#f0c9a4")
        s += "<circle cx='0' cy='%d' r='30' fill='#f0c9a4' stroke='%s' stroke-width='3'/><path d='M -30 %d Q -28 %d 0 %d Q 28 %d 30 %d Q 12 %d -30 %d Z' fill='%s'/>" % (y0 - 182, LN, y0 - 184, y0 - 220, y0 - 220, y0 - 220, y0 - 184, y0 - 200, y0 - 184, hair)
    return s + "</g>"
def scene_inside(win=True):
    s = "<rect width='1080' height='608' fill='#f3f1ea'/><rect y='0' width='1080' height='60' fill='#fff' stroke='%s' stroke-width='3'/>" % LN
    s += "".join("<rect x='%d' y='12' width='150' height='36' fill='#ffd9a0' stroke='%s' stroke-width='2'/>%s" % (30 + i * 175, LN, t(105 + i * 175, 38, ["広告", "AD", "池袋→新宿", "広告", "AD", "広告"][i], 18)) for i in range(6))
    s += "<rect x='0' y='470' width='1080' height='138' fill='#c9b99a'/>"
    # windows with city
    for wx in (40, 440, 740):
        s += "<rect x='%d' y='130' width='230' height='170' rx='8' fill='#9fd3ee' stroke='%s' stroke-width='5'/><rect x='%d' y='215' width='230' height='55' fill='#c9d6e4'/>" % (wx, LN, wx)
    # doors
    s += "<rect x='310' y='110' width='110' height='360' fill='#d7dce3' stroke='%s' stroke-width='5'/><rect x='970' y='110' width='100' height='360' fill='#d7dce3' stroke='%s' stroke-width='5'/>" % (LN, LN)
    s += "<rect x='320' y='135' width='90' height='90' fill='#9fd3ee' stroke='%s' stroke-width='3'/><rect x='335' y='116' width='60' height='14' fill='#101822'/>" % LN
    # long seat bench (orange-ish moquette)
    s += "<rect x='20' y='388' width='290' height='80' rx='12' fill='#d9822b' stroke='%s' stroke-width='5'/><rect x='430' y='388' width='540' height='80' rx='12' fill='#d9822b' stroke='%s' stroke-width='5'/>" % (LN, LN)
    s += "<rect x='20' y='320' width='290' height='70' rx='12' fill='#e8933c' stroke='%s' stroke-width='5'/><rect x='430' y='320' width='540' height='70' rx='12' fill='#e8933c' stroke='%s' stroke-width='5'/>" % (LN, LN)
    # poles + straps with ads
    for px in (315, 425, 975): s += "<rect x='%d' y='60' width='10' height='420' fill='#b6bcc6' stroke='%s' stroke-width='3'/>" % (px, LN)
    for k in range(9):
        sx = 70 + k * 120
        s += "<line x1='%d' y1='60' x2='%d' y2='128' stroke='#555' stroke-width='3'/><circle cx='%d' cy='142' r='15' fill='none' stroke='%s' stroke-width='6'/>" % (sx, sx, sx, "#f2c200" if k < 2 else "#8a919c")
    s += "<rect x='20' y='290' width='290' height='26' fill='#3b6fd4' stroke='%s' stroke-width='3'/>" % LN + t(165, 310, "優先席  Priority Seat", 20, "#fff")
    cols = ["#e07a8f", "#5b8bd9", "#8c6bc9", "#5ec2a0", "#e0b24c", "#7a7f8c"]
    hair = ["#2b2430", "#5a3a2a", "#1d1b26", "#3a2a22", "#8a8f99", "#26222e"]
    for i, x in enumerate((70, 150, 250, 470, 550, 640, 730, 830, 920)):
        s += passenger(x, True, cols[i % 6], hair[(i * 2) % 6], kind=i % 2)
    for i, x in enumerate((380, 790)):
        s += passenger(x, False, cols[(i + 3) % 6], hair[i + 1])
    return wrap(s)
scenes = {"tap": scene_tap, "inside": scene_inside}
async def main():
    from playwright.async_api import async_playwright
    A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cartoon", "assets")
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 608})
        for k, fn in scenes.items():
            open("/tmp/stn2_%s.html" % k, "w").write("<html><body style='margin:0'>%s</body></html>" % fn())
            await pg.goto("file:///tmp/stn2_%s.html" % k); await pg.screenshot(path=os.path.join(A, "stn_%s.png" % k))
        await b.close()
if __name__ == "__main__":
    asyncio.run(main())
