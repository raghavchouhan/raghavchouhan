import html, os

ROOT = "/home/claude/raghavchouhan"
ASSETS = os.path.join(ROOT, "assets")

# Palette: "Bruise & Chartreuse"
CHALK = "#ECE8F7"    # cool lavender paper
AUB = "#2A1647"      # aubergine ink
AUB2 = "#3D2268"     # lifted aubergine
LIME = "#CFEA3A"     # chartreuse
PINK = "#FF4FA3"     # hot pink
COBALT = "#3347FF"   # cobalt
LILAC = "#C9BFEA"    # tint

DISPLAY = "Georgia, 'Times New Roman', 'Liberation Serif', serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

SPLINE = 'calcMode="spline" keyTimes="0;.5;1" keySplines=".45 0 .55 1;.45 0 .55 1"'


def esc(s):
    return html.escape(s, quote=False)


def svg(w, h, body, title, desc, defs=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-labelledby="t d"><title id="t">{esc(title)}</title>'
        f'<desc id="d">{esc(desc)}</desc><defs>{defs}</defs>{body}</svg>\n'
    )


def write(rel, content):
    path = os.path.join(ASSETS, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", rel, len(content), "bytes")


def disc(attr, values, times, dur):
    """Discrete SMIL animation (steps). Elements keep their static attribute as a fallback."""
    values = list(values)
    times = list(times)
    if times[-1] < 1:
        times.append(1.0)
        values.append(values[-1])
    v = ";".join(str(round(x, 2)) if not isinstance(x, str) else x for x in values)
    k = ";".join(f"{t:.4f}" for t in times)
    return (f'<animate attributeName="{attr}" values="{v}" keyTimes="{k}" '
            f'calcMode="discrete" dur="{dur}s" repeatCount="indefinite"/>')


def typed_text(uid, text, x, y, fs, fill, start, dur, T, reset, family=MONO, weight="normal"):
    """Typewriter reveal via a stepped clip. Static fallback = fully visible text."""
    cw = fs * 0.6
    n = len(text)
    w = n * cw
    vals = [0] + [cw * i for i in range(1, n + 1)] + [0]
    times = [0] + [(start + dur * i / n) / T for i in range(1, n + 1)] + [reset]
    clip = (f'<clipPath id="{uid}"><rect x="{x}" y="{y - fs}" width="{w:.1f}" height="{fs * 1.5:.1f}">'
            f'{disc("width", vals, times, T)}</rect></clipPath>')
    txt = (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{fs}" font-weight="{weight}" '
           f'fill="{fill}" clip-path="url(#{uid})" xml:space="preserve">{esc(text)}</text>')
    return clip + txt


def appear(content, start, T, reset):
    """Group that switches on at `start` seconds and off at `reset` fraction of the loop."""
    a = disc("opacity", [0, 1, 0], [0, start / T, reset], T)
    return f"<g>{content}{a}</g>"


def float_group(content, dy=-12, dur=6, begin=0):
    return (f'<g>{content}<animateTransform attributeName="transform" type="translate" '
            f'values="0 0;0 {dy};0 0" dur="{dur}s" begin="{begin}s" repeatCount="indefinite" {SPLINE}/></g>')


def iso_cube(cx, cy, s, c_top, c_left, c_right, opacity=1):
    k = 0.866 * s
    top = f"{cx},{cy - s} {cx + k},{cy - s / 2} {cx},{cy} {cx - k},{cy - s / 2}"
    left = f"{cx - k},{cy - s / 2} {cx},{cy} {cx},{cy + s} {cx - k},{cy + s / 2}"
    right = f"{cx},{cy} {cx + k},{cy - s / 2} {cx + k},{cy + s / 2} {cx},{cy + s}"
    return (f'<g opacity="{opacity}"><polygon points="{left}" fill="{c_left}"/>'
            f'<polygon points="{right}" fill="{c_right}"/><polygon points="{top}" fill="{c_top}"/></g>')


def sphere_defs(uid, light, mid, dark):
    return (f'<radialGradient id="{uid}" cx=".35" cy=".3" r=".85"><stop offset="0" stop-color="{light}"/>'
            f'<stop offset=".55" stop-color="{mid}"/><stop offset="1" stop-color="{dark}"/></radialGradient>')


REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"
