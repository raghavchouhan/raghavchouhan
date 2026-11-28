from common import *


def hero():
    W, H = 1000, 650
    defs = (
        sphere_defs("pinkSph", "#FFA6D0", PINK, "#A8135F")
        + sphere_defs("limeSph", "#EEFB8E", LIME, "#8CA318")
        + f'<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{LILAC}"/></pattern>'
        + f'<linearGradient id="ringG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{COBALT}"/><stop offset="1" stop-color="#7A8CFF"/></linearGradient>'
        + f'<style>{REDUCED}</style>'
    )
    T = 12
    reset = 0.93
    line = "> Somewhere between 'How does this work?' and 'Let me build it.'"
    fs = 17
    cw = fs * 0.6
    n = len(line)
    x0 = 48
    cur_vals = [x0] + [x0 + cw * i for i in range(1, n + 1)] + [x0]
    cur_times = [0] + [(1.5 + 5 * i / n) / T for i in range(1, n + 1)] + [reset]
    cursor = (f'<rect x="{x0}" y="{612 - 16}" width="9" height="20" fill="{PINK}">'
              f'{disc("x", cur_vals, cur_times, T)}'
              f'<animate attributeName="opacity" values="1;0;1" keyTimes="0;.5;1" calcMode="discrete" dur="1s" repeatCount="indefinite"/></rect>')

    ring_osc = ('<animateTransform attributeName="transform" type="rotate" values="-26 800 235;-14 800 235;-26 800 235" '
                f'dur="9s" repeatCount="indefinite" {SPLINE}/>')
    ring_back = (f'<g transform="rotate(-20 800 235)"><ellipse cx="800" cy="235" rx="122" ry="34" fill="none" '
                 f'stroke="url(#ringG)" stroke-width="8"/>{ring_osc}</g>')
    ring_front = (f'<g transform="rotate(-20 800 235)"><path d="M678 235 A122 34 0 0 0 922 235" fill="none" '
                  f'stroke="{COBALT}" stroke-width="8" stroke-linecap="round"/>{ring_osc}</g>')
    sphere = float_group('<circle cx="800" cy="235" r="88" fill="url(#pinkSph)"/>'
                         '<ellipse cx="772" cy="198" rx="24" ry="12" fill="#fff" opacity=".28" transform="rotate(-28 772 198)"/>',
                         dy=-10, dur=7)
    # ring halves float with the sphere? keep them still so the orbit reads as a fixed frame.

    lime = float_group(f'<circle cx="382" cy="172" r="16" fill="url(#limeSph)"/>', dy=-8, dur=5, begin=1)
    orbit = (f'<circle cx="382" cy="172" r="32" fill="none" stroke="{AUB}" stroke-width="1.4" stroke-dasharray="3 7">'
             f'<animateTransform attributeName="transform" type="rotate" from="0 382 172" to="360 382 172" dur="24s" repeatCount="indefinite"/></circle>')
    cube = float_group(iso_cube(450, 140, 36, "#8E9BFF", COBALT, "#1F2FCC"), dy=-14, dur=8, begin=2)

    body = f"""
<rect width="{W}" height="{H}" rx="28" fill="{CHALK}"/>
<rect width="{W}" height="{H}" rx="28" fill="url(#dots)" opacity=".75"/>
<text x="48" y="46" font-family="{MONO}" font-size="13" fill="{AUB}">raghavchouhan / profile, issue 01</text>
<text x="952" y="46" font-family="{MONO}" font-size="13" fill="{AUB}" text-anchor="end">the first-year edition</text>
<line x1="48" y1="62" x2="952" y2="62" stroke="{AUB}" stroke-width="1.5"/>
<text x="48" y="104" font-family="{DISPLAY}" font-size="22" font-style="italic" fill="{AUB}">Curiosity has no fixed direction.</text>
<text x="48" y="130" font-family="{MONO}" font-size="13" fill="{AUB2}">(still near the beginning. on purpose.)</text>
<text x="495" y="146" font-family="{MONO}" font-size="12" fill="{AUB2}">fig. 2 / cube, unfinished</text>
{ring_back}
<text x="48" y="340" font-family="{DISPLAY}" font-size="200" font-weight="700" fill="{AUB}" textLength="700" lengthAdjust="spacingAndGlyphs">RAGHAV</text>
{sphere}
{ring_front}
<text x="672" y="128" font-family="{MONO}" font-size="12" fill="{AUB2}">fig. 1 / sphere, politely orbited</text>
{lime}{orbit}{cube}
<text x="48" y="520" font-family="{DISPLAY}" font-size="200" font-weight="700" fill="none" stroke="{AUB}" stroke-width="3" stroke-linejoin="round" textLength="900" lengthAdjust="spacingAndGlyphs">CHOUHAN</text>
<line x1="48" y1="548" x2="952" y2="548" stroke="{AUB}" stroke-width="1.5"/>
<text x="48" y="580" font-family="{DISPLAY}" font-size="24" font-style="italic" fill="{AUB}" textLength="800" lengthAdjust="spacing">Exploring ideas. Experimenting with technology. Building along the way.</text>
{typed_text("typeHero", line, x0, 612, fs, COBALT, 1.5, 5, T, reset)}
{cursor}
"""
    write("hero.svg", svg(W, H, body,
          "Raghav Chouhan: the experimental developer",
          "Editorial title card with the name RAGHAV CHOUHAN in oversized serif type, a floating pink sphere with a cobalt ring, a small cube, and a typed bio line.",
          defs))


def terminal():
    W, H = 900, 640
    T_lines = [
        ("whoami", ["raghav chouhan, first-year B.Tech CSE", "somewhere between 'how does this work?' and 'let me build it.'"]),
        ("current_focus", ["python fundamentals, logic, and small projects"]),
        ("currently_exploring", ["AI/ML, cybersecurity, computer vision"]),
        ("philosophy", ["always curious. always learning. always building."]),
        ("next_destination", ["more hackathons, open source, and fellow builders"]),
        ("sudo curiosity --enable", ["Already running. No shutdown planned."]),
    ]
    fs = 18
    lh = 28
    x = 96
    y = 168
    t = 1.0
    events = []  # (kind, payload)
    for cmd, outs in T_lines:
        d = len(cmd) * 0.075
        events.append(("cmd", cmd, y, t, d))
        t += d + 0.5
        y += lh
        for o in outs:
            events.append(("out", o, y, t, 0))
            t += 0.4
            y += lh
        t += 1.0
    final_y = y
    events.append(("prompt", "", final_y, t, 0))
    T = round(t + 8, 1)
    reset = (T - 1.2) / T

    parts = []
    for i, (kind, text, yy, st, d) in enumerate(events):
        if kind == "cmd":
            parts.append(appear(f'<text x="{x}" y="{yy}" font-family="{MONO}" font-size="{fs}" fill="{LIME}">$</text>', st, T, reset))
            col = PINK if text.startswith("sudo") else CHALK
            parts.append(typed_text(f"c{i}", text, x + 24, yy, fs, col, st, d, T, reset))
        elif kind == "out":
            col = PINK if text.startswith("Already") else LILAC
            wt = "bold" if text.startswith("Already") else "normal"
            parts.append(appear(f'<text x="{x + 24}" y="{yy}" font-family="{MONO}" font-size="{fs}" fill="{col}" font-weight="{wt}">{esc(text)}</text>', st, T, reset))
        else:
            parts.append(appear(
                f'<text x="{x}" y="{yy}" font-family="{MONO}" font-size="{fs}" fill="{LIME}">$</text>'
                f'<rect x="{x + 24}" y="{yy - 15}" width="10" height="20" fill="{CHALK}">'
                f'<animate attributeName="opacity" values="1;0;1" keyTimes="0;.5;1" calcMode="discrete" dur="1s" repeatCount="indefinite"/></rect>',
                st, T, reset))

    defs = f"<style>{REDUCED}</style>"
    body = f"""
<rect width="{W}" height="{H}" rx="28" fill="{CHALK}"/>
<text x="48" y="48" font-family="{MONO}" font-size="13" fill="{AUB}">fig. 3 / the experiment terminal</text>
<text x="852" y="48" font-family="{MONO}" font-size="13" fill="{AUB2}" text-anchor="end">a simulation. nothing here accepts input.</text>
<g transform="rotate(-1.2 450 340)">
  <rect x="74" y="92" width="780" height="520" rx="16" fill="{PINK}"/>
  <rect x="60" y="78" width="780" height="520" rx="16" fill="{AUB}"/>
  <path d="M60 94 a16 16 0 0 1 16 -16 h748 a16 16 0 0 1 16 16 v34 h-780z" fill="{AUB2}"/>
  <circle cx="92" cy="103" r="7" fill="{PINK}"/><circle cx="116" cy="103" r="7" fill="{LIME}"/><circle cx="140" cy="103" r="7" fill="{CHALK}"/>
  <text x="450" y="108" font-family="{MONO}" font-size="13" fill="{LILAC}" text-anchor="middle">~/curiosity : zsh</text>
  {''.join(parts)}
  <g opacity=".5"><circle cx="790" cy="560" r="22" fill="none" stroke="{LIME}" stroke-width="2" stroke-dasharray="2 6"/></g>
</g>
"""
    write("terminal.svg", svg(W, H, body, "The experiment terminal",
          "A simulated terminal window showing whoami, current_focus, currently_exploring, philosophy, next_destination and a playful sudo curiosity --enable command that answers: Already running. No shutdown planned.",
          defs))


def about():
    W, H = 1000, 460
    defs = sphere_defs("pnk", "#FFA6D0", PINK, "#A8135F") + f"<style>{REDUCED}</style>"
    shapes = float_group(
        f'<circle cx="858" cy="150" r="116" fill="{COBALT}" opacity=".92"/>'
        f'<circle cx="912" cy="300" r="82" fill="url(#pnk)" opacity=".95"/>'
        f'<circle cx="800" cy="338" r="54" fill="{LIME}"/>'
        f'<circle cx="858" cy="150" r="130" fill="none" stroke="{AUB}" stroke-width="1.5" stroke-dasharray="2 8"/>',
        dy=-10, dur=9)
    body = f"""
<rect width="{W}" height="{H}" rx="28" fill="{LILAC}"/>
<text x="48" y="52" font-family="{MONO}" font-size="13" fill="{AUB}">about / a short introduction</text>
<line x1="48" y1="68" x2="952" y2="68" stroke="{AUB}" stroke-width="1.5"/>
<text x="48" y="150" font-family="{DISPLAY}" font-size="48" font-weight="700" font-style="italic" fill="{AUB}" textLength="640" lengthAdjust="spacingAndGlyphs">A student of computer science.</text>
<rect x="100" y="182" width="500" height="64" fill="{LIME}"/>
<text x="116" y="230" font-family="{DISPLAY}" font-size="48" font-weight="700" font-style="italic" fill="{AUB}" textLength="470" lengthAdjust="spacingAndGlyphs">A collector of questions.</text>
<text x="168" y="318" font-family="{DISPLAY}" font-size="48" font-weight="700" font-style="italic" fill="none" stroke="{AUB}" stroke-width="1.8" textLength="540" lengthAdjust="spacingAndGlyphs">An experimenter by nature.</text>
{shapes}
<text x="48" y="392" font-family="{MONO}" font-size="14" fill="{AUB}">// asks questions first</text>
<text x="300" y="392" font-family="{MONO}" font-size="14" fill="{AUB}">// learns by building small things</text>
<text x="48" y="420" font-family="{MONO}" font-size="14" fill="{AUB2}">// still at the beginning, and fine with that</text>
"""
    write("about.svg", svg(W, H, body, "A student of computer science, a collector of questions, an experimenter by nature",
          "Editorial headline with three staggered lines and a composition of overlapping cobalt, pink and chartreuse circles.", defs))


if __name__ == "__main__":
    hero()
    terminal()
    about()
