def chibi(x, y, s, kind, flip=1, step=0, emote=""):
    skin = "#f2c9a5" if kind == "rio" else "#fde4d3"
    hair = "#1d1e29" if kind == "rio" else "#7a4a35"
    cloth = "#aeb4be" if kind == "rio" else "#f3b8c8"
    pants = "#35507a" if kind == "rio" else "#a9c8ee"
    L = "stroke='#3b2a24' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'"
    g = f"<g transform='translate({x} {y}) scale({s*flip} {s})'>"
    g += "<ellipse cx='0' cy='150' rx='62' ry='14' fill='#000' opacity='.18'/>"
    # legs + outfit (Myanmar)
    if kind == "rio":   # navy taikpon, white eingyi, plaid paso (longyi) with front knot, velvet slippers
        g += f"<path d='M -46 100 L -42 150 L 42 150 L 46 100 Z' fill='#7a2e3a' {L}/>"
        for k in range(-3, 4): g += f"<line x1='{k*13}' y1='104' x2='{k*13+(1 if k else 0)}' y2='150' stroke='#e9d9b0' stroke-width='2.5' opacity='.8'/>"
        for j in range(0, 4): g += f"<line x1='-44' y1='{108+j*11}' x2='44' y2='{108+j*11}' stroke='#e9d9b0' stroke-width='2.5' opacity='.8'/>"
        g += "<path d='M -12 100 q 12 14 24 0 l -4 16 q -8 6 -16 0 z' fill='#5e2230' stroke='#3b2a24' stroke-width='3'/>"
        g += f"<ellipse cx='-20' cy='{154+step}' rx='22' ry='9' fill='#3a2a52' {L}/><ellipse cx='20' cy='{154-step}' rx='22' ry='9' fill='#3a2a52' {L}/>"
        g += f"<rect x='-44' y='56' width='88' height='56' rx='20' fill='#1f2c4d' {L}/><path d='M -14 58 L 0 112 L 14 58 Z' fill='#fff' {L}/>"
        g += "".join(f"<circle cx='{x}' cy='{74+k*13}' r='3.6' fill='#e6b84a' stroke='#3b2a24' stroke-width='1.5'/>" for k in range(3) for x in (-8,))
    else:               # pink yinphone, acheik htamein with black waistband, padauk flower
        g += f"<path d='M -48 104 L -44 150 L 44 150 L 48 104 Z' fill='#5a4aa0' {L}/>"
        for k in range(-3, 4): g += f"<path d='M {k*13} 106 q 6 8 0 16 q -6 8 0 16 q 4 6 0 12' fill='none' stroke='#f0c76a' stroke-width='3.5' opacity='.9'/>"
        g += f"<rect x='-48' y='100' width='96' height='12' fill='#1a1a22' {L}/><rect x='-48' y='142' width='96' height='8' fill='#1a1a22'/>"
        g += f"<ellipse cx='-20' cy='{154+step}' rx='22' ry='9' fill='#e6b84a' {L}/><ellipse cx='20' cy='{154-step}' rx='22' ry='9' fill='#e6b84a' {L}/>"
        g += f"<path d='M -46 106 L -40 58 Q 0 46 40 58 L 46 106 Z' fill='#f3b8c8' {L}/><path d='M 6 58 L 40 70 L 36 104' fill='none' stroke='#d77fa0' stroke-width='4'/><circle cx='30' cy='78' r='4' fill='#fff'/><circle cx='34' cy='92' r='4' fill='#fff'/>"
    g += f"<circle cx='-50' cy='94' r='14' fill='{skin}' {L}/><circle cx='50' cy='94' r='14' fill='{skin}' {L}/>"
    # head (big)
    if kind == "mio":
        g += f"<path d='M -78 -40 C -90 -130 90 -130 78 -40 C 88 10 80 60 64 70 L -64 70 C -80 60 -88 10 -78 -40 Z' fill='{hair}' {L}/>"
    g += f"<ellipse cx='0' cy='-6' rx='72' ry='66' fill='{skin}' {L}/>"
    g += "<ellipse cx='-44' cy='20' rx='14' ry='8' fill='#ff8f8f' opacity='.5'/><ellipse cx='44' cy='20' rx='14' ry='8' fill='#ff8f8f' opacity='.5'/>"
    g += "<ellipse cx='-27' cy='2' rx='10' ry='15' fill='#2a1a14'/><ellipse cx='27' cy='2' rx='10' ry='15' fill='#2a1a14'/><circle cx='-23' cy='-3' r='4.5' fill='#fff'/><circle cx='31' cy='-3' r='4.5' fill='#fff'/>"
    g += "<path d='M -10 30 Q 0 40 10 30' fill='none' stroke='#3b2a24' stroke-width='4.5' stroke-linecap='round'/>"
    if kind == "rio":   # short black hair with a spiky fringe (original Rio)
        g += (f"<path d='M -76 -8 C -92 -122 92 -122 76 -8 L 70 -26 C 66 -46 56 -50 50 -44 C 46 -62 34 -72 20 -66 C 16 -50 8 -42 0 -40 "
              f"C -6 -58 -18 -70 -34 -66 C -34 -48 -42 -42 -50 -40 C -56 -52 -66 -46 -70 -26 Z' fill='{hair}' {L}/>"
              "<path d='M -44 -92 C -14 -108 22 -108 48 -90' stroke='#4a4f66' stroke-width='9' fill='none' stroke-linecap='round' opacity='.8'/>")
    else:
        g += (f"<path d='M -76 -20 C -80 -118 80 -118 76 -20 C 60 -52 36 -48 24 -68 C 12 -46 -18 -48 -30 -66 C -42 -46 -64 -48 -76 -20 Z' fill='{hair}' {L}/>"
              "<g transform='translate(52 -78)'>" + "".join(f"<ellipse cx='{14*__import__('math').cos(a*1.2566):.1f}' cy='{14*__import__('math').sin(a*1.2566):.1f}' rx='11' ry='8' fill='#fff' transform='rotate({a*72} {14*__import__('math').cos(a*1.2566):.1f} {14*__import__('math').sin(a*1.2566):.1f})'/>" for a in range(5)) + "<circle r='6' fill='#f5c542'/></g>")
    if emote == "!":
        g += "<g transform='translate(70 -96)'><path d='M 0 0 l 8 -38 l 18 0 l -8 38 z' fill='#ff5a5a' stroke='#3b2a24' stroke-width='4'/><circle cx='6' cy='20' r='9' fill='#ff5a5a' stroke='#3b2a24' stroke-width='4'/></g>"
    if emote == "♡":
        g += "<path d='M 90 -150 c -20 -30 -50 0 0 30 c 50 -30 20 -60 0 -30 z' fill='#ff6f9a' stroke='#3b2a24' stroke-width='4' transform='scale(.8)'/>"
    return g + "</g>"
def tile(x, y, w, h, c, d=""):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{c}' {d}/>"
def town():
    s = tile(0, 0, 1080, 1000, "#9ad66b")
    for i in range(0, 1080, 60):
        for j in range(0, 900, 60):
            if (i // 60 + j // 60) % 2: s += tile(i, j, 60, 60, "#92cf63")
    s += tile(0, 520, 1080, 170, "#c9c3b5") + tile(0, 520, 1080, 10, "#a8a293")
    for i in range(0, 1080, 160): s += tile(i + 20, 600, 90, 10, "#f4f1e8")
    s += tile(0, 690, 1080, 310, "#e8d9b0")
    for i in range(0, 1080, 90): s += tile(i, 690, 4, 310, "#d6c595")
    # konbini
    s += "<g stroke='#3b2a24' stroke-width='5' stroke-linejoin='round'>"
    s += "<rect x='60' y='150' width='520' height='330' fill='#f8f6ee'/><rect x='50' y='130' width='540' height='60' fill='#fff'/>"
    s += "<rect x='50' y='130' width='180' height='30' fill='#2aa84a'/><rect x='230' y='130' width='180' height='30' fill='#f08a24'/><rect x='410' y='130' width='180' height='30' fill='#d9322f'/>"
    s += "<rect x='90' y='230' width='300' height='190' rx='6' fill='#bfe6f7'/><path d='M 120 420 L 190 230 M 190 420 L 260 230' stroke='#fff' stroke-width='14' opacity='.55'/>"
    s += "<rect x='420' y='240' width='130' height='240' fill='#8fd0ea'/><circle cx='530' cy='370' r='7' fill='#3b2a24'/>"
    s += "<rect x='140' y='200' width='200' height='34' rx='8' fill='#fff'/></g>"
    s += "<text x='240' y='226' font-family='Round' font-size='24' font-weight='900' text-anchor='middle' fill='#2a9d5f'>コンビニ</text>"
    # vending machine
    s += "<g stroke='#3b2a24' stroke-width='5'><rect x='650' y='260' width='120' height='220' rx='10' fill='#e8453c'/><rect x='666' y='280' width='88' height='110' fill='#fff'/>" + "".join(f"<rect x='{672+k*28}' y='{290+j*34}' width='20' height='26' rx='4' fill='{['#4fb3e8','#f5c542','#7cc24a'][(k+j)%3]}'/>" for k in range(3) for j in range(3)) + "<rect x='680' y='420' width='60' height='26' rx='6' fill='#222'/></g>"
    # tree + bench
    s += "<g stroke='#3b2a24' stroke-width='5'><rect x='918' y='300' width='34' height='180' fill='#8b5a3a'/><circle cx='935' cy='250' r='110' fill='#e86a2a'/><circle cx='880' cy='290' r='70' fill='#f08a24'/><circle cx='990' cy='290' r='70' fill='#d9531e'/></g>"
    s += "<g stroke='#3b2a24' stroke-width='4'><rect x='820' y='540' width='150' height='16' rx='4' fill='#b9875a'/></g>"
    for k in range(14):
        s += f"<path d='M {60+k*73} {760+(k*37)%110} l 14 -8 l -4 18 z' fill='{['#e86a2a','#f08a24','#d9322f'][k%3]}' opacity='.9'/>"
    return s
