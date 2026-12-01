import sys, os, math, asyncio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ep, fullbody as FB, puppet as P
ep.FULL = {"rio": "casual", "mio": "casual"}
LN = "#3b2a24"
RIO = dict(P.RIO, style="casual")
STAFF = dict(ep.DAD, style="casual", cloth="#2c3a5c", cloth2="#1f2a45")
MIO = dict(ep.GIRL)
def face(**k):
    p = dict(ep.DEF); p.update(k); return p
def cap(x, y, sc):
    return ("<g transform='translate(%d %d) scale(%.3f)'><path d='M -105 -40 Q -100 -150 0 -150 Q 100 -150 105 -40 L 105 -20 Q 0 -45 -105 -20 Z' fill='#243456' stroke='%s' stroke-width='6'/>"
            "<path d='M -118 -22 Q 0 -60 118 -22 L 118 -4 Q 0 -36 -118 -4 Z' fill='#162038' stroke='%s' stroke-width='5'/><circle cx='0' cy='-96' r='20' fill='#f2c200' stroke='%s' stroke-width='4'/></g>") % (x, y, sc, LN, LN, LN)
def wrap(inner, w=1080, h=608):
    return "<svg xmlns='http://www.w3.org/2000/svg' width='%d' height='%d' viewBox='0 0 %d %d'>%s%s%s</svg>" % (w, h, w, h, P.DEFS, FB.PAT, inner)
def t(x, y, s, size=30, fill="#222", anchor="middle", extra=""):
    return "<text x='%d' y='%d' font-size='%d' fill='%s' text-anchor='%s' font-family='Noto Sans CJK JP' font-weight='bold' %s>%s</text>" % (x, y, size, fill, anchor, extra, s)
def bubble(x, y, w, s, size=34, col="#fff"):
    return "<g><rect x='%d' y='%d' width='%d' height='64' rx='20' fill='%s' stroke='%s' stroke-width='4'/>%s</g>" % (x, y, w, col, LN, t(x + w // 2, y + 44, s, size))
def city_bg():
    s = "<defs><linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#8fd0f5'/><stop offset='1' stop-color='#e4f4ff'/></linearGradient></defs><rect width='1080' height='608' fill='url(#sky)'/>"
    for i, (x, w, h) in enumerate([(0, 90, 150), (80, 70, 110), (160, 110, 190), (290, 80, 130), (800, 100, 170), (910, 80, 120), (990, 110, 200)]):
        s += "<rect x='%d' y='%d' width='%d' height='%d' fill='%s'/>" % (x, 330 - h, w, h, "#c9d6e4" if i % 2 else "#b7c7da")
    return s
def train(x0=0, w=1080, y=262, doors_open=True, ox=0):
    s = "<rect x='%d' y='%d' width='%d' height='130' fill='#dfe3e8' stroke='%s' stroke-width='4'/>" % (x0, y, w, LN)
    s += "<rect x='%d' y='%d' width='%d' height='20' fill='#4cae62'/><rect x='%d' y='%d' width='%d' height='8' fill='#f0c93c'/>" % (x0, y + 50, w, x0, y + 72, w)
    for k in range(-1, 5):
        x = x0 + ox + 60 + k * 300
        s += "<rect x='%d' y='%d' width='170' height='100' rx='6' fill='#c9d3de' stroke='%s' stroke-width='4'/>" % (x - 85, y + 12, LN)
        if doors_open:
            s += "<rect x='%d' y='%d' width='56' height='100' fill='#3a4152'/><rect x='%d' y='%d' width='56' height='100' fill='#3a4152'/>" % (x - 62, y + 12, x + 6, y + 12)
        else:
            s += "<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='3'/>" % (x, y + 12, x, y + 112, LN)
            s += "<rect x='%d' y='%d' width='58' height='62' fill='#9fd3ee' stroke='%s' stroke-width='3'/><rect x='%d' y='%d' width='58' height='62' fill='#9fd3ee' stroke='%s' stroke-width='3'/>" % (x - 70, y + 28, LN, x + 12, y + 28, LN)
    return s
def platform_floor():
    s = "<rect x='0' y='385' width='1080' height='16' fill='#6c7380'/><rect x='0' y='400' width='1080' height='208' fill='#c9ccd2'/><rect x='0' y='400' width='1080' height='10' fill='#aeb2ba'/>"
    s += "<rect x='0' y='428' width='1080' height='22' fill='#f2c200' stroke='#b28d00' stroke-width='2'/>"
    for x in range(0, 1080, 24): s += "<circle cx='%d' cy='439' r='3' fill='#b28d00'/>" % x
    return s
def roof():
    s = "<rect x='0' y='0' width='1080' height='70' fill='#d9dde3' stroke='%s' stroke-width='4'/><rect x='0' y='60' width='1080' height='14' fill='#b6bcc6'/>" % LN
    for x in (170, 560, 940): s += "<rect x='%d' y='60' width='26' height='420' fill='#e9ecf0' stroke='%s' stroke-width='4'/>" % (x, LN)
    return s
def person(x, y, sc, col, hair):
    s = "<g transform='translate(%d %d) scale(%.2f)'>" % (x, y, sc)
    s += "<rect x='-26' y='-120' width='20' height='120' rx='8' fill='#3d4a63' stroke='%s' stroke-width='3'/><rect x='6' y='-120' width='20' height='120' rx='8' fill='#3d4a63' stroke='%s' stroke-width='3'/>" % (LN, LN)
    s += "<rect x='-38' y='-250' width='76' height='140' rx='26' fill='%s' stroke='%s' stroke-width='3'/>" % (col, LN)
    s += "<circle cx='0' cy='-290' r='36' fill='#f0c9a4' stroke='%s' stroke-width='3'/><path d='M -38 -292 Q -34 -334 0 -332 Q 36 -334 38 -292 Q 20 -312 -38 -292 Z' fill='%s'/>" % (LN, hair)
    return s + "</g>"
def scene_gate():
    s = "<rect width='1080' height='608' fill='#e8e4da'/><rect x='0' y='0' width='1080' height='110' fill='#cfd5de' stroke='%s' stroke-width='4'/>" % LN
    s += "<rect x='0' y='470' width='1080' height='138' fill='#bfc4cc'/>"
    for x in range(0, 1080, 90): s += "<line x1='%d' y1='470' x2='%d' y2='608' stroke='#aab0b8' stroke-width='3'/>" % (x, x)
    s += "<rect x='330' y='20' width='420' height='70' rx='10' fill='#2c8c4a' stroke='%s' stroke-width='4'/>" % LN + t(540, 66, "改札口　Ticket Gates", 38, "#fff")
    # back wall posters
    s += "<rect x='60' y='140' width='200' height='140' fill='#fff' stroke='%s' stroke-width='4'/>" % LN + t(160, 195, "駆け込み乗車は", 24) + t(160, 228, "おやめください", 24) + t(160, 262, "⚠", 30, "#e08a00")
    s += "<rect x='600' y='130' width='160' height='100' fill='#fff' stroke='%s' stroke-width='4'/>" % LN + t(680, 170, "ICカード", 26) + t(680, 205, "チャージ可", 22)
    # gates (three machines)
    for k, gx in enumerate((300, 520, 740)):
        s += "<rect x='%d' y='330' width='90' height='180' rx='10' fill='#9aa3b0' stroke='%s' stroke-width='4'/><rect x='%d' y='350' width='90' height='36' rx='6' fill='#3b6fd4' stroke='%s' stroke-width='3'/>" % (gx, LN, gx, LN)
        lamp = "#e03a3a" if k == 1 else "#3cc46a"
        s += "<circle cx='%d' cy='415' r='12' fill='%s' stroke='%s' stroke-width='3'/>" % (gx + 45, lamp, LN)
    s += t(565, 322, "IC", 26, "#fff")
    # closed red flaps
    s += "<rect x='510' y='452' width='110' height='14' rx='5' fill='#e03a3a' stroke='%s' stroke-width='3'/>" % LN
    # Rio at gate
    p = face(eye=1.25, brow=1, worry=.9, sweat=1, smile=0, mouth=.7, wide=.7, shake=.5)
    # staff
    ps = face(eye=1, brow=.2, smile=.4)
    return wrap(s)
def scene_machine():
    s = "<rect width='1080' height='608' fill='#e8e4da'/><rect x='0' y='470' width='1080' height='138' fill='#bfc4cc'/>"
    s += "<rect x='0' y='0' width='1080' height='96' fill='#cfd5de' stroke='%s' stroke-width='4'/>" % LN + t(540, 66, "のりこし清算機　／　チャージ機", 44)
    s += "<rect x='560' y='120' width='400' height='400' rx='24' fill='#4f6f8f' stroke='%s' stroke-width='5'/>" % LN
    s += "<rect x='590' y='148' width='340' height='190' rx='12' fill='#102642' stroke='%s' stroke-width='4'/>" % LN
    s += t(760, 186, "チャージ金額を選んでください", 22, "#fff")
    for i, v in enumerate(("1,000", "2,000", "5,000", "10,000")):
        bx = 606 + (i % 2) * 164; by = 204 + (i // 2) * 62
        s += "<rect x='%d' y='%d' width='150' height='50' rx='10' fill='#fff' stroke='%s' stroke-width='3'/>" % (bx, by, LN) + t(bx + 75, by + 34, "¥" + v, 26)
    s += "<rect x='640' y='360' width='240' height='36' rx='8' fill='#222' stroke='%s' stroke-width='3'/>" % LN + t(760, 387, "カード　をここに", 20, "#fff")
    s += "<rect x='640' y='420' width='240' height='60' rx='8' fill='#222' stroke='%s' stroke-width='3'/>" % LN + t(760, 460, "お札　投入口", 24, "#fff")
    p = face(eye=1.1, brow=.6, worry=.3, smile=.1, mouth=.4)
    return wrap(s)
def led_board(x, y, w, rows, notice=None):
    h = 40 + 40 * len(rows) + (32 if notice else 0)
    s = "<rect x='%d' y='%d' width='%d' height='%d' rx='8' fill='#0b0b0f' stroke='%s' stroke-width='5'/>" % (x, y, w, h, LN)
    s += "<rect x='%d' y='%d' width='14' height='%d' fill='#8a8f99' stroke='%s' stroke-width='3'/><rect x='%d' y='%d' width='14' height='%d' fill='#8a8f99' stroke='%s' stroke-width='3'/>" % (x + 40, y - 30, 30, LN, x + w - 54, y - 30, 30, LN)
    s += t(x + 16, y + 30, "1番線", 22, "#7CFC7C", "start")
    s += t(x + w - 16, y + 30, "10両編成", 20, "#ffa500", "end")
    for i, (kind, col, dest, tm, tag) in enumerate(rows):
        ry = y + 38 + i * 40
        s += "<rect x='%d' y='%d' width='86' height='34' rx='6' fill='%s'/>" % (x + 14, ry + 6, col) + t(x + 57, ry + 32, kind, 24, "#fff")
        s += t(x + 118, ry + 34, dest, 30, "#7CFC7C", "start")
        s += t(x + w - 14, ry + 32, tm, 30, "#ffa500", "end")
        if tag: s += t(x + w - 130, ry + 30, tag, 16, "#ff5a5a", "start")
    if notice:
        ny = y + 38 + len(rows) * 40
        s += t(x + w // 2, ny + 28, notice, 22, "#ff5a5a")
    return s
def floor_marks(cx, mirror=False, num=3):
    s = ""
    # queue guide lines converging toward the door position (2 lines of people each side of the door mark)
    for dx in (-110, -40, 40, 110):
        s += "<line x1='%d' y1='455' x2='%d' y2='606' stroke='#fff' stroke-width='5' stroke-dasharray='14 10' opacity='.9'/>" % (cx + dx * .5, cx + dx * 1.35)
    s += "<g><path d='M %d 470 L %d 470 L %d 508 L %d 508 Z' fill='#2c8c4a' stroke='#fff' stroke-width='3'/>" % (cx - 70, cx + 70, cx + 84, cx - 84)
    s += t(cx, 497, "%d号車  %d" % (num, num + 3), 20, "#fff") + "</g>"
    s += "<path d='M %d 520 l 22 0 l -11 -24 z M %d 520 l 22 0 l -11 -24 z' fill='#2c8c4a' opacity='.0'/>" % (cx, cx)
    s += "<g fill='#fff' stroke='#555' stroke-width='2'>" + "".join("<path d='M %d %d l 30 0 l -15 -22 z'/>" % (cx - 15 + k * 0, 535 + k * 24) for k in range(0)) + "</g>"
    for k in (-1, 1):
        s += t(cx + k * 130, 560, "↑ 整列乗車", 20, "#2c8c4a") if False else ""
    return s
def clock(x, y, hh=8, mm=2):
    s = "<circle cx='%d' cy='%d' r='34' fill='#fff' stroke='%s' stroke-width='5'/>" % (x, y, LN)
    for k in range(12):
        a = k * math.pi / 6; s += "<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='3'/>" % (x + 27 * math.sin(a), y - 27 * math.cos(a), x + 31 * math.sin(a), y - 31 * math.cos(a), LN)
    ah = (hh % 12 + mm / 60) * math.pi / 6; am = mm * math.pi / 30
    s += "<line x1='%d' y1='%d' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='5' stroke-linecap='round'/>" % (x, y, x + 17 * math.sin(ah), y - 17 * math.cos(ah), LN)
    s += "<line x1='%d' y1='%d' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='3' stroke-linecap='round'/>" % (x, y, x + 26 * math.sin(am), y - 26 * math.cos(am), LN)
    return s
def platform_base(open_doors=True, ox=0):
    s = city_bg() + train(doors_open=open_doors, ox=ox) + roof() + platform_floor()
    s += "<rect x='0' y='400' width='1080' height='208' fill='#c9ccd2'/><rect x='0' y='400' width='1080' height='10' fill='#aeb2ba'/>"
    s += "<rect x='0' y='428' width='1080' height='22' fill='#f2c200' stroke='#b28d00' stroke-width='2'/>"
    for x in range(0, 1080, 24): s += "<circle cx='%d' cy='439' r='3' fill='#b28d00'/>" % x
    s += "<line x1='0' y1='454' x2='1080' y2='454' stroke='#fff' stroke-width='5'/>"
    return s
def queue(cx, n=3, side=-1):
    s = ""
    for i in range(n):
        s += person(cx + side * (40 + i * 6), 540 + i * 18 - 40, .5 - i * .03 + .02, ["#e07a8f", "#5b8bd9", "#8c6bc9"][i % 3], ["#2b2430", "#5a3a2a", "#1d1b26"][i % 3])
    return s
def scene_platform_melody():
    s = platform_base(True)
    s += led_board(330, 44, 420, [("各停", "#2c8c4a", "池袋", "8:02", ""), ("快速", "#e8741c", "新宿", "8:06", "")], "駆け込み乗車は　おやめください")
    s += clock(150, 130, 8, 2)
    s += floor_marks(540,num=3) + floor_marks(190,num=2) + floor_marks(900,num=4)
    # two queue lines on each side of the door mark at x=190 and 900 (people stand in the lines)
    for cx in (190, 900):
        for dx in (-62, 62):
            for i in range(2):
                s += person(cx + dx + (0 if dx < 0 else 0), 520 + i * 40, .46 + i * .06, ["#e07a8f", "#5b8bd9", "#8c6bc9", "#5ec2a0"][(i + (cx > 500) * 2 + (dx > 0)) % 4], ["#2b2430", "#5a3a2a", "#1d1b26", "#3a2a22"][(i + (dx > 0)) % 4])
    p = face(eye=1.2, brow=.9, worry=.7, sweat=1, smile=0, mouth=.9, wide=.7, tilt=4)
    return wrap(s)
def scene_missed():
    s = platform_base(False)
    s += led_board(330, 44, 420, [("各停", "#2c8c4a", "池袋", "8:02", "発車"), ("快速", "#e8741c", "新宿", "8:06", "")], None)
    s += clock(150, 130, 8, 2) + floor_marks(540,num=3) + floor_marks(190,num=2) + floor_marks(900,num=4)
    pm = face(eye=1.1, brow=.4, smile=.9, mouth=.6, wide=.6)
    p = face(eye=.9, brow=.7, worry=1, sweat=1, smile=0, mouth=.4, nod=3)
    return wrap(s)
def scene_next():
    s = city_bg() + roof() + platform_floor()
    s += "<rect x='0' y='400' width='1080' height='208' fill='#c9ccd2'/><rect x='0' y='428' width='1080' height='22' fill='#f2c200' stroke='#b28d00' stroke-width='2'/>"
    for x in range(0, 1080, 24): s += "<circle cx='%d' cy='439' r='3' fill='#b28d00'/>" % x
    s += "<line x1='0' y1='454' x2='1080' y2='454' stroke='#fff' stroke-width='5'/>"
    s += led_board(330, 44, 420, [("各停", "#2c8c4a", "池袋", "8:05", "3分後"), ("快速", "#e8741c", "新宿", "8:09", "")], "お待ちください")
    s += clock(150, 130, 8, 3) + floor_marks(540,num=3) + floor_marks(190,num=2) + floor_marks(900,num=4)
    for cx in (190, 900):
        for dx in (-62, 62):
            for i in range(2):
                s += person(cx + dx, 520 + i * 40, .46 + i * .06, ["#e07a8f", "#5b8bd9", "#8c6bc9", "#5ec2a0"][(i + (cx > 500) * 2 + (dx > 0)) % 4], ["#2b2430", "#5a3a2a", "#1d1b26", "#3a2a22"][(i + (dx > 0)) % 4])
    p = face(eye=.9, brow=.6, worry=.7, sweat=1, smile=0, mouth=.7, nod=4, bow=.45)
    return wrap(s)

def scene_gone():
    s = city_bg() + roof() + platform_floor()
    s += "<rect x='0' y='400' width='1080' height='208' fill='#c9ccd2'/><rect x='0' y='428' width='1080' height='22' fill='#f2c200' stroke='#b28d00' stroke-width='2'/>"
    for x in range(0, 1080, 24): s += "<circle cx='%d' cy='439' r='3' fill='#b28d00'/>" % x
    s += "<line x1='0' y1='454' x2='1080' y2='454' stroke='#fff' stroke-width='5'/>"
    s += "<rect x='0' y='392' width='1080' height='36' fill='#59606b'/><line x1='0' y1='402' x2='1080' y2='402' stroke='#8a919c' stroke-width='3'/><line x1='0' y1='418' x2='1080' y2='418' stroke='#8a919c' stroke-width='3'/>"
    s += led_board(330, 44, 420, [("各停", "#2c8c4a", "池袋", "8:05", "3分後"), ("快速", "#e8741c", "新宿", "8:09", "")], "お待ちください")
    s += clock(150, 130, 8, 3) + floor_marks(540,num=3) + floor_marks(190,num=2) + floor_marks(900,num=4)
    return wrap(s)
scenes = {"plat": scene_platform_melody, "miss": scene_missed, "next": scene_next, "gate": scene_gate, "mach": scene_machine, "gone": scene_gone}
async def main():
    from playwright.async_api import async_playwright
    A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cartoon", "assets")
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 608})
        for k, fn in scenes.items():
            open("/tmp/stn_%s.html" % k, "w").write("<html><body style='margin:0'>%s</body></html>" % fn())
            await pg.goto("file:///tmp/stn_%s.html" % k); await pg.screenshot(path=os.path.join(A, "stn_%s.png" % k))
        await b.close()
if __name__ == "__main__":
    asyncio.run(main())
