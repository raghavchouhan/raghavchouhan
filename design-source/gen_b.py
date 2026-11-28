import math
from common import *


def hexagon(cx, cy, r, rot=0):
    pts = []
    for i in range(6):
        a = math.radians(60 * i + rot)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return " ".join(pts)


def pulse(cx, cy, r0, r1, fill, begin, dur=2.6):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r0}" fill="{fill}"><animate attributeName="r" values="{r0};{r1};{r0}" '
            f'dur="{dur}s" begin="{begin}s" repeatCount="indefinite" {SPLINE}/></circle>')


def explore():
    W, H = 1000, 680
    d = f"<style>{REDUCED}</style>"
    out = [f'<rect width="{W}" height="{H}" rx="28" fill="{CHALK}"/>']

    # 01 AI ---------------------------------------------------------------
    out.append(f'<rect x="0" y="0" width="590" height="330" rx="24" fill="{AUB}"/>')
    layers = [3, 5, 5, 3]
    xs = [300, 385, 470, 555]
    pos = []
    for li, n in enumerate(layers):
        sp = 38 if n == 5 else 54
        y0 = 150 - sp * (n - 1) / 2
        pos.append([(xs[li], y0 + sp * i) for i in range(n)])
    edges = []
    for a, b in zip(pos, pos[1:]):
        for (x1, y1) in a:
            for (x2, y2) in b:
                edges.append(f'<line x1="{x1}" y1="{y1:.0f}" x2="{x2}" y2="{y2:.0f}"/>')
    out.append(f'<g stroke="{LILAC}" stroke-width="1" opacity=".28">{"".join(edges)}</g>')
    nodes = []
    accents = {(1, 2): PINK, (2, 1): LIME, (3, 0): PINK, (0, 1): LIME}
    k = 0
    for li, layer in enumerate(pos):
        for ni, (x, y) in enumerate(layer):
            if (li, ni) in accents:
                nodes.append(pulse(x, round(y), 6, 10, accents[(li, ni)], k * 0.5))
                k += 1
            else:
                nodes.append(f'<circle cx="{x}" cy="{y:.0f}" r="6" fill="{CHALK}"/>')
    out.append("".join(nodes))
    out.append(f'<text x="32" y="52" font-family="{MONO}" font-size="14" fill="{LILAC}">01</text>'
               f'<text x="32" y="96" font-family="{DISPLAY}" font-size="36" font-weight="700" fill="{CHALK}">Artificial</text>'
               f'<text x="32" y="136" font-family="{DISPLAY}" font-size="36" font-weight="700" fill="{CHALK}">Intelligence</text>'
               f'<text x="32" y="166" font-family="{MONO}" font-size="14" fill="{LILAC}">how do machines learn?</text>'
               f'<text x="32" y="292" font-family="{MONO}" font-size="15" fill="{CHALK}">curious about how models learn,</text>'
               f'<text x="32" y="314" font-family="{MONO}" font-size="15" fill="{CHALK}">and what they are actually good for.</text>')

    # 02 Cybersecurity ----------------------------------------------------
    out.append(f'<g transform="translate(610 0)"><rect width="390" height="330" rx="24" fill="{COBALT}"/>')
    cx, cy = 280, 178
    for r, op in [(70, 1), (50, .75), (30, .55)]:
        out.append(f'<polygon points="{hexagon(cx, cy, r, 30)}" fill="none" stroke="{CHALK}" stroke-width="2.5" opacity="{op}"/>')
    out.append(f'<polygon points="{hexagon(cx, cy, 88, 30)}" fill="none" stroke="{LIME}" stroke-width="2" stroke-dasharray="4 9">'
               f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="40s" repeatCount="indefinite"/></polygon>')
    out.append(f'<circle cx="{cx}" cy="{cy - 5}" r="7" fill="{LIME}"/><path d="M{cx - 3} {cy} h6 l2.5 17 h-11z" fill="{LIME}"/>')
    out.append(f'<text x="32" y="52" font-family="{MONO}" font-size="14" fill="{LILAC}">02</text>'
               f'<text x="32" y="92" font-family="{DISPLAY}" font-size="34" font-weight="700" fill="{CHALK}">Cybersecurity</text>'
               f'<text x="32" y="120" font-family="{MONO}" font-size="14" fill="{LILAC}">how do things break?</text>'
               f'<text x="32" y="292" font-family="{MONO}" font-size="14" fill="{CHALK}">learning how systems fail,</text>'
               f'<text x="32" y="314" font-family="{MONO}" font-size="14" fill="{CHALK}">to see how they are protected.</text></g>')

    # 03 Software ---------------------------------------------------------
    out.append(f'<g transform="translate(0 350)"><rect width="390" height="330" rx="24" fill="{PINK}"/>')
    out.append(f'<g fill="none" stroke="{AUB}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round">'
               f'<path d="M196 192 L142 238 L196 284"/><path d="M262 188 L236 292"/><path d="M298 192 L352 238 L298 284"/></g>')
    bars = [(32, 196, 74, AUB), (50, 216, 44, AUB), (50, 236, 62, CHALK), (32, 256, 88, AUB), (32, 276, 40, CHALK)]
    out.append("".join(f'<rect x="{x}" y="{y}" width="{w}" height="10" rx="5" fill="{c}"/>' for x, y, w, c in bars))
    out.append(f'<rect x="76" y="276" width="9" height="10" fill="{AUB}"><animate attributeName="opacity" values="1;0;1" keyTimes="0;.5;1" calcMode="discrete" dur="1s" repeatCount="indefinite"/></rect>')
    out.append(f'<text x="32" y="52" font-family="{MONO}" font-size="14" fill="{AUB}">03</text>'
               f'<text x="32" y="92" font-family="{DISPLAY}" font-size="34" font-weight="700" fill="{AUB}">Software</text>'
               f'<text x="32" y="130" font-family="{DISPLAY}" font-size="34" font-weight="700" fill="{AUB}">Development</text>'
               f'<text x="32" y="158" font-family="{MONO}" font-size="14" fill="{AUB}">turning questions into things</text>'
               f'<text x="32" y="316" font-family="{MONO}" font-size="14" fill="{AUB}">small things that actually run.</text></g>')

    # 04 Python & CS ------------------------------------------------------
    out.append(f'<g transform="translate(410 350)"><rect width="590" height="330" rx="24" fill="{LIME}"/>')
    lat = []
    for r in range(5):
        for c in range(9):
            lat.append((330 + c * 28, 40 + r * 28))
    out.append("".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{AUB}" opacity=".45"/>' for x, y in lat))
    poly = [(330, 124), (386, 40), (470, 68), (554, 40), (526, 124), (442, 152)]
    out.append(f'<polygon points="{" ".join(f"{x},{y}" for x, y in poly)}" fill="{PINK}" fill-opacity=".35" stroke="{AUB}" stroke-width="2.5" stroke-linejoin="round"/>')
    out.append("".join(pulse(x, y, 5, 8, AUB, i * .4, 3) for i, (x, y) in enumerate(poly)))
    wave = "M330 214 " + " ".join(f"Q{330 + 30 * (2 * i + 1)} {214 + (-26 if i % 2 == 0 else 26)} {330 + 60 * (i + 1)} 214" for i in range(4))
    out.append(f'<path d="{wave}" fill="none" stroke="{AUB}" stroke-width="3.5" stroke-linecap="round"/>')
    for i, t in enumerate(["01000011 01010011", "01010000 01111001", "01000001 01001001"]):
        out.append(f'<text x="330" y="{266 + i * 24}" font-family="{MONO}" font-size="16" fill="{AUB}" opacity=".55" xml:space="preserve">{t}</text>')
    out.append(f'<text x="32" y="52" font-family="{MONO}" font-size="14" fill="{AUB}">04</text>'
               f'<text x="32" y="92" font-family="{DISPLAY}" font-size="34" font-weight="700" fill="{AUB}">Python &amp;</text>'
               f'<text x="32" y="130" font-family="{DISPLAY}" font-size="34" font-weight="700" fill="{AUB}">Computer Science</text>'
               f'<text x="32" y="158" font-family="{MONO}" font-size="14" fill="{AUB}">fundamentals first</text>'
               f'<text x="32" y="292" font-family="{MONO}" font-size="15" fill="{AUB}">logic, loops, structure,</text>'
               f'<text x="32" y="314" font-family="{MONO}" font-size="15" fill="{AUB}">and a lot of small experiments.</text></g>')

    write("illustrations/explore.svg", svg(W, H, "".join(out), "Current exploration: four areas of interest",
          "Four illustrated tiles: Artificial Intelligence as a neural network, Cybersecurity as concentric hexagons, Software Development as code brackets, Python and Computer Science as lattices, waves and binary.", d))


def pill(x, y, text, fill, color, stroke=None):
    w = len(text) * 11.2 + 44
    st = f' stroke="{stroke}" stroke-width="2.5"' if stroke else ""
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="46" rx="23" fill="{fill}"{st}/>'
            f'<text x="{x + w / 2:.0f}" y="{y + 30}" font-family="{MONO}" font-size="19" fill="{color}" text-anchor="middle">{esc(text)}</text>'), w


def stack():
    W, H = 1000, 330
    body = [f'<rect width="{W}" height="{H}" rx="28" fill="{CHALK}"/>',
            f'<text x="48" y="52" font-family="{MONO}" font-size="13" fill="{AUB}">toolbox / kept short on purpose</text>',
            f'<line x1="48" y1="68" x2="952" y2="68" stroke="{AUB}" stroke-width="1.5"/>',
            f'<text x="48" y="150" font-family="{DISPLAY}" font-size="30" font-style="italic" font-weight="700" fill="{AUB}">Daily drivers</text>',
            f'<text x="48" y="246" font-family="{DISPLAY}" font-size="30" font-style="italic" font-weight="700" fill="{AUB}">Learning toward</text>']
    x = 330
    for t, f, c in [("Python", AUB, CHALK), ("Git", COBALT, CHALK), ("GitHub", PINK, AUB)]:
        s, w = pill(x, 116, t, f, c)
        body.append(s)
        x += w + 18
    x = 330
    for t, f, c, st in [("AI / ML", LIME, AUB, None), ("Cybersecurity", "none", AUB, AUB), ("Computer vision", LILAC, AUB, None)]:
        s, w = pill(x, 212, t, f, c, st)
        body.append(s)
        x += w + 18
    body.append(f'<text x="48" y="304" font-family="{MONO}" font-size="13" fill="{AUB2}">it grows when the repositories do. nothing here is a claim of expertise.</text>')
    write("illustrations/stack.svg", svg(W, H, "".join(body), "Tech stack",
          "Python, Git and GitHub as daily tools; AI and machine learning, cybersecurity and computer vision as areas being learned.",
          f"<style>{REDUCED}</style>"))


def cafe():
    W, H = 600, 360
    zig = "".join(f"L{350 - 20 * i} {316 if i % 2 == 0 else 300} " for i in range(10))
    receipt_path = f"M170 30 H370 V300 {zig}Z"
    rows = ""
    for i, (a, b) in enumerate([(84, 30), (58, 36), (96, 30), (70, 40)]):
        y = 112 + i * 30
        rows += (f'<rect x="190" y="{y}" width="{a}" height="9" rx="4" fill="{AUB}"/>'
                 f'<line x1="{190 + a + 8}" y1="{y + 5}" x2="{350 - b - 8}" y2="{y + 5}" stroke="{AUB}" stroke-width="2" stroke-dasharray="1 6" stroke-linecap="round"/>'
                 f'<rect x="{350 - b}" y="{y}" width="{b}" height="9" rx="4" fill="{AUB}"/>')
    barcode = "".join(f'<rect x="{196 + i * 7}" y="270" width="{2 + (i * 5) % 3}" height="20" fill="{AUB}"/>' for i in range(22))
    css = (f"<style>.steam{{stroke-dasharray:60;stroke-dashoffset:60;animation:rise 3.4s ease-in-out infinite}}"
           f"@keyframes rise{{0%{{stroke-dashoffset:60;opacity:0}}45%{{opacity:.9}}100%{{stroke-dashoffset:-60;opacity:0}}}}{REDUCED}</style>")
    defs = css + sphere_defs("ls", "#EEFB8E", LIME, "#8CA318")
    receipt = (f'<path d="{receipt_path}" fill="{AUB}" transform="translate(10 10)"/>'
               f'<path d="{receipt_path}" fill="{CHALK}" stroke="{AUB}" stroke-width="2.5" stroke-linejoin="round"/>'
               f'<text x="270" y="64" font-family="{MONO}" font-size="20" font-weight="700" fill="{AUB}" text-anchor="middle" letter-spacing="6">CAFE</text>'
               f'<line x1="190" y1="82" x2="350" y2="82" stroke="{AUB}" stroke-width="2" stroke-dasharray="6 5"/>'
               f'{rows}<line x1="190" y1="238" x2="350" y2="238" stroke="{AUB}" stroke-width="3"/>'
               f'<rect x="190" y="248" width="64" height="14" rx="3" fill="{PINK}"/><rect x="312" y="248" width="38" height="14" rx="3" fill="{PINK}"/>{barcode}')
    cup = (f'<path d="M424 226 h98 l-10 66 q-2 16 -18 16 h-42 q-16 0 -18 -16 z" fill="{AUB}"/>'
           f'<path d="M520 240 q36 4 24 36 q-8 14 -28 12" fill="none" stroke="{AUB}" stroke-width="9" stroke-linecap="round"/>'
           f'<ellipse cx="473" cy="312" rx="66" ry="9" fill="{COBALT}"/>'
           + "".join(f'<path class="steam" style="animation-delay:{i * .9}s" d="M{452 + i * 22} 208 q-9 -16 0 -32 t0 -32" fill="none" stroke="{AUB}" stroke-width="4" stroke-linecap="round"/>' for i in range(3)))
    body = (f'<rect width="{W}" height="{H}" rx="24" fill="{LILAC}"/>'
            f'<circle cx="86" cy="96" r="36" fill="url(#ls)"/>'
            f'<circle cx="92" cy="258" r="46" fill="none" stroke="{COBALT}" stroke-width="8"/>'
            f'<text x="24" y="340" font-family="{MONO}" font-size="12" fill="{AUB}">fig. / the bill, itemised</text>'
            + float_group(receipt, dy=-6, dur=6) + cup)
    write("projects/cafe-billing.svg", svg(W, H, body, "Cafe Billing System illustration",
          "An abstract receipt with itemised lines, a pink total and a barcode, beside a cup of coffee with animated steam.", defs))


def notes():
    W, H = 600, 360
    pages = (f'<g transform="translate(300 182) rotate(-9)"><rect x="-105" y="-135" width="210" height="270" rx="12" fill="{LILAC}"/></g>'
             f'<g transform="translate(300 182) rotate(7)"><rect x="-105" y="-135" width="210" height="270" rx="12" fill="#F6F3FF"/></g>')
    lines = f'<rect x="-70" y="-104" width="96" height="16" rx="4" fill="{PINK}"/>'
    for i, w in enumerate([140, 120, 134, 90, 128, 70]):
        lines += f'<rect x="-70" y="{-68 + i * 26}" width="{w}" height="8" rx="4" fill="{AUB}" opacity=".78"/>'
    holes = "".join(f'<circle cx="-90" cy="{-100 + i * 34}" r="5.5" fill="{COBALT}"/>' for i in range(7))
    front = (f'<g transform="translate(300 182) rotate(-1)"><rect x="-105" y="-135" width="210" height="270" rx="12" fill="{CHALK}" stroke="{AUB}" stroke-width="2.5"/>{holes}{lines}</g>')
    sticky = (f'<g transform="translate(452 92) rotate(9)"><rect x="-44" y="-44" width="88" height="88" fill="{LIME}"/>'
              f'<rect x="-28" y="-22" width="56" height="7" rx="3" fill="{AUB}"/><rect x="-28" y="-4" width="40" height="7" rx="3" fill="{AUB}"/><rect x="-28" y="14" width="48" height="7" rx="3" fill="{AUB}"/></g>')
    sticky2 = (f'<g transform="translate(142 288) rotate(-12)"><rect x="-36" y="-36" width="72" height="72" fill="{PINK}"/>'
               f'<rect x="-22" y="-12" width="44" height="7" rx="3" fill="{AUB}"/><rect x="-22" y="6" width="30" height="7" rx="3" fill="{AUB}"/></g>')
    pencil = (f'<g transform="translate(468 268) rotate(-38)"><rect x="-70" y="-9" width="112" height="18" fill="{LIME}"/>'
              f'<rect x="-70" y="-9" width="14" height="18" fill="{PINK}"/><polygon points="42,-9 74,0 42,9" fill="{CHALK}"/><polygon points="62,-3.5 74,0 62,3.5" fill="{AUB}"/></g>')
    body = (f'<rect width="{W}" height="{H}" rx="24" fill="{COBALT}"/>'
            f'<text x="24" y="340" font-family="{MONO}" font-size="12" fill="{LILAC}">fig. / loose pages, floating</text>'
            + float_group(pages + front, dy=-8, dur=7)
            + float_group(sticky, dy=8, dur=6, begin=1) + float_group(sticky2, dy=-7, dur=8, begin=2) + pencil)
    write("projects/digital-notes.svg", svg(W, H, body, "Digital Notes Management System illustration",
          "Stacked floating notebook pages with ruled lines, two sticky notes and a pencil on a cobalt background.", f"<style>{REDUCED}</style>"))


def gesto():
    W, H = 600, 360
    joints = {
        "W": (300, 312),
        "t0": (255, 286), "t1": (222, 262), "t2": (200, 232), "t3": (185, 204),
        "i0": (265, 215), "i1": (258, 175), "i2": (254, 145), "i3": (251, 118),
        "m0": (300, 205), "m1": (300, 160), "m2": (300, 128), "m3": (300, 100),
        "r0": (335, 213), "r1": (341, 172), "r2": (344, 144), "r3": (347, 120),
        "p0": (365, 228), "p1": (378, 195), "p2": (386, 172), "p3": (393, 150),
    }
    chains = [["t0", "t1", "t2", "t3"], ["i0", "i1", "i2", "i3"], ["m0", "m1", "m2", "m3"], ["r0", "r1", "r2", "r3"], ["p0", "p1", "p2", "p3"]]
    ls = []
    for ch in chains:
        ls.append("M" + " L".join(f"{joints[j][0]} {joints[j][1]}" for j in ch))
    for j in ["t0", "i0", "m0", "r0", "p0"]:
        ls.append(f"M{joints['W'][0]} {joints['W'][1]} L{joints[j][0]} {joints[j][1]}")
    ls.append("M" + " L".join(f"{joints[j][0]} {joints[j][1]}" for j in ["i0", "m0", "r0", "p0"]))
    lines = f'<path d="{" ".join(ls)}" fill="none" stroke="{PINK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    nodes = []
    k = 0
    for name, (x, y) in joints.items():
        tip = name.endswith("3")
        nodes.append(pulse(x, y, 5, 8.5, LIME if tip else CHALK, k * 0.18, 2.8))
        k += 1
    corners = ""
    for (x, y, dx, dy) in [(112, 40, 1, 1), (488, 40, -1, 1), (112, 328, 1, -1), (488, 328, -1, -1)]:
        corners += f'<path d="M{x} {y + 34 * dy} V{y} H{x + 34 * dx}" fill="none" stroke="{LIME}" stroke-width="4" stroke-linecap="square"/>'
    scan = (f'<rect x="112" y="40" width="376" height="3" fill="{PINK}" opacity=".75">'
            f'<animate attributeName="y" values="44;322;44" dur="6s" repeatCount="indefinite" {SPLINE}/></rect>')
    defs = (f'<pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{LILAC}"/></pattern>'
            f"<style>{REDUCED}</style>")
    body = (f'<rect width="{W}" height="{H}" rx="24" fill="{AUB}"/><rect width="{W}" height="{H}" rx="24" fill="url(#g)" opacity=".35"/>'
            f'{corners}{scan}{lines}{"".join(nodes)}'
            f'<rect x="440" y="10" width="92" height="24" rx="12" fill="{LIME}"/>'
            f'<text x="486" y="27" font-family="{MONO}" font-size="12" font-weight="700" fill="{AUB}" text-anchor="middle">concept</text>'
            f'<text x="130" y="68" font-family="{MONO}" font-size="12" fill="{LILAC}">gesto / hands, as points</text>'
            f'<text x="300" y="350" font-family="{MONO}" font-size="12" fill="{LILAC}" text-anchor="middle">a small vocabulary, to begin with</text>')
    write("projects/gesto.svg", svg(W, H, body, "Gesto illustration",
          "A hand drawn as connected points inside a viewfinder frame with a scanning line, representing sign recognition with computer vision.", defs))


def divider():
    W, H = 1000, 48
    wave = "M0 24 " + " ".join(["q62.5 -20 125 0 t125 0"] * 4)
    css = (f"<style>.fl{{animation:flow 6s linear infinite}}@keyframes flow{{to{{stroke-dashoffset:-60}}}}{REDUCED}</style>")
    body = (f'<rect width="{W}" height="{H}" rx="24" fill="{CHALK}"/>'
            f'<path d="{wave}" fill="none" stroke="{LILAC}" stroke-width="3"/>'
            f'<path class="fl" d="{wave}" fill="none" stroke="{AUB}" stroke-width="2" stroke-dasharray="2 10" stroke-linecap="round"/>'
            f'<circle cx="500" cy="24" r="9" fill="{PINK}"/>'
            f'<rect x="436" y="16" width="16" height="16" fill="{LIME}"><animateTransform attributeName="transform" type="rotate" from="0 444 24" to="360 444 24" dur="10s" repeatCount="indefinite"/></rect>'
            f'<polygon points="564,14 578,34 550,34" fill="{COBALT}"/>')
    write("divider.svg", svg(W, H, body, "Divider", "A wavy decorative divider with a pink circle, a rotating chartreuse square and a cobalt triangle.", css))


def footer():
    W, H = 1000, 440
    defs = sphere_defs("fl", "#EEFB8E", LIME, "#8CA318") + sphere_defs("fp", "#FFA6D0", PINK, "#A8135F") + f"<style>{REDUCED}</style>"
    ring = (f'<g transform="rotate(-18 840 110)"><ellipse cx="840" cy="110" rx="110" ry="30" fill="none" stroke="{COBALT}" stroke-width="9"/>'
            f'<animateTransform attributeName="transform" type="rotate" values="-26 840 110;-10 840 110;-26 840 110" dur="10s" repeatCount="indefinite" {SPLINE}/></g>')
    body = f"""
<rect width="{W}" height="{H}" rx="28" fill="{AUB}"/>
<text x="60" y="52" font-family="{MONO}" font-size="13" fill="{LILAC}">closing / last page of this issue</text>
<line x1="60" y1="68" x2="940" y2="68" stroke="{LILAC}" stroke-width="1.2" opacity=".6"/>
{ring}
{float_group(f'<circle cx="840" cy="110" r="52" fill="url(#fp)"/>', dy=-8, dur=7)}
<g transform="rotate(-18 840 110)"><path d="M730 110 A110 30 0 0 0 950 110" fill="none" stroke="{COBALT}" stroke-width="9" stroke-linecap="round"/><animateTransform attributeName="transform" type="rotate" values="-26 840 110;-10 840 110;-26 840 110" dur="10s" repeatCount="indefinite" {SPLINE}/></g>
{float_group(f'<circle cx="900" cy="236" r="30" fill="url(#fl)"/>', dy=-6, dur=5, begin=1)}
<text x="60" y="150" font-family="{DISPLAY}" font-size="88" font-weight="700" font-style="italic" fill="{CHALK}" textLength="640" lengthAdjust="spacingAndGlyphs">Always curious.</text>
<text x="150" y="250" font-family="{DISPLAY}" font-size="88" font-weight="700" font-style="italic" fill="none" stroke="{LIME}" stroke-width="2" textLength="650" lengthAdjust="spacingAndGlyphs">Always learning.</text>
<text x="240" y="350" font-family="{DISPLAY}" font-size="88" font-weight="700" font-style="italic" fill="{PINK}" textLength="650" lengthAdjust="spacingAndGlyphs">Always building.</text>
{float_group(iso_cube(128, 318, 34, "#8E9BFF", COBALT, "#1F2FCC"), dy=-10, dur=8, begin=2)}
<text x="60" y="408" font-family="{MONO}" font-size="14" fill="{CHALK}">to be continued. this page is a work in progress, like its author.</text>
<text x="940" y="426" font-family="{MONO}" font-size="10" fill="{LIME}" fill-opacity=".3" text-anchor="end">// you read the source. curiosity: confirmed. say hi.</text>
"""
    write("footer.svg", svg(W, H, body, "Footer: always curious, always learning, always building",
          "Closing editorial panel with three staggered lines of type, a pink sphere with a cobalt ring and a small cube.", defs))


if __name__ == "__main__":
    explore(); stack(); cafe(); notes(); gesto(); divider(); footer()
