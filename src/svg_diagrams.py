"""Inline SVG coordinate plots for Area Between Curves questions (Exam & Solution)."""
import math

def _map(x, y, xmin, xmax, ymin, ymax, w, h, pad_l=36, pad_r=18, pad_t=16, pad_b=26):
    pw = w - pad_l - pad_r
    ph = h - pad_t - pad_b
    px = pad_l + (x - xmin) / (xmax - xmin) * pw
    py = pad_t + (ymax - y) / (ymax - ymin) * ph
    return px, py

def _polyline(pts, xmin, xmax, ymin, ymax, w, h, pad_l=36, pad_r=18, pad_t=16, pad_b=26):
    coords = []
    for x, y in pts:
        px, py = _map(x, y, xmin, xmax, ymin, ymax, w, h, pad_l, pad_r, pad_t, pad_b)
        coords.append(f"{px:.1f},{py:.1f}")
    return " ".join(coords)

def _poly_path(pts, xmin, xmax, ymin, ymax, w, h, pad_l=36, pad_r=18, pad_t=16, pad_b=26):
    cmds = []
    for i, (x, y) in enumerate(pts):
        px, py = _map(x, y, xmin, xmax, ymin, ymax, w, h, pad_l, pad_r, pad_t, pad_b)
        cmds.append(f"{'M' if i == 0 else 'L'}{px:.1f},{py:.1f}")
    return " ".join(cmds) + " Z"

def _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=None, yticks=None, pad_l=36, pad_r=18, pad_t=16, pad_b=26):
    ox, oy = _map(0, 0, xmin, xmax, ymin, ymax, w, h, pad_l, pad_r, pad_t, pad_b)
    x0, _ = _map(xmin, 0, xmin, xmax, ymin, ymax, w, h, pad_l, pad_r, pad_t, pad_b)
    x1, _ = _map(xmax, 0, xmin, xmax, ymin, ymax, w, h, pad_l, pad_r, pad_t, pad_b)
    _, y0 = _map(0, ymin, xmin, xmax, ymin, ymax, w, h, pad_l, pad_r, pad_t, pad_b)
    _, y1 = _map(0, ymax, xmin, xmax, ymin, ymax, w, h, pad_l, pad_r, pad_t, pad_b)

    out = [
        f'<line x1="{x0:.1f}" y1="{oy:.1f}" x2="{x1:.1f}" y2="{oy:.1f}" stroke="#334155" stroke-width="1.2"/>',
        f'<line x1="{ox:.1f}" y1="{y0:.1f}" x2="{ox:.1f}" y2="{y1:.1f}" stroke="#334155" stroke-width="1.2"/>',
        f'<polygon points="{x1:.1f},{oy:.1f} {x1-5:.1f},{oy-2.8:.1f} {x1-5:.1f},{oy+2.8:.1f}" fill="#334155"/>',
        f'<polygon points="{ox:.1f},{y1:.1f} {ox-2.8:.1f},{y1+5:.1f} {ox+2.8:.1f},{y1+5:.1f}" fill="#334155"/>',
        f'<text x="{x1-2:.1f}" y="{oy-5:.1f}" font-size="9" fill="#334155" font-style="italic">x</text>',
        f'<text x="{ox+5:.1f}" y="{y1+6:.1f}" font-size="9" fill="#334155" font-style="italic">y</text>',
    ]
    if xticks:
        for xv, lbl in xticks:
            px, _ = _map(xv, 0, xmin, xmax, ymin, ymax, w, h, pad_l, pad_r, pad_t, pad_b)
            out.append(f'<line x1="{px:.1f}" y1="{oy-3:.1f}" x2="{px:.1f}" y2="{oy+3:.1f}" stroke="#475569" stroke-width="1"/>')
            out.append(f'<text x="{px:.1f}" y="{oy+12:.1f}" font-size="8.5" fill="#475569" text-anchor="middle">{lbl}</text>')
    if yticks:
        for yv, lbl in yticks:
            _, py = _map(0, yv, xmin, xmax, ymin, ymax, w, h, pad_l, pad_r, pad_t, pad_b)
            out.append(f'<line x1="{ox-3:.1f}" y1="{py:.1f}" x2="{ox+3:.1f}" y2="{py:.1f}" stroke="#475569" stroke-width="1"/>')
            out.append(f'<text x="{ox-6:.1f}" y="{py+3:.1f}" font-size="8.5" fill="#475569" text-anchor="end">{lbl}</text>')
    return "\n".join(out)

def _dot_label(x, y, label, dx_off, dy_off, xmin, xmax, ymin, ymax, w, h, anchor="start", color="#0f172a"):
    px, py = _map(x, y, xmin, xmax, ymin, ymax, w, h)
    return (
        f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.7" fill="{color}"/>'
        f'<text x="{px+dx_off:.1f}" y="{py+dy_off:.1f}" font-size="8.5" font-weight="600" fill="{color}" text-anchor="{anchor}">{label}</text>'
    )

def _linspace(a, b, n):
    return [a + (b - a) * i / (n - 1) for i in range(n)]

# ---------------------------------------------------------------------------
# 1. Set 1 Q5: [T-1] Handwritten Note ("จารย์ฝากมา"): x in [0, 2]
# ---------------------------------------------------------------------------
def svg_s1_q5_exam() -> str:
    w, h = 235, 195
    xmin, xmax, ymin, ymax = -0.55, 2.7, -0.75, 8.4
    top_pts = [(x, math.exp(x)) for x in _linspace(0, 2, 40)]
    bot1 = [(x, 1 - x) for x in _linspace(0, 1, 10)]
    bot2 = [(x, math.log(x)) for x in _linspace(1, 2, 25)]
    region = top_pts + list(reversed(bot2)) + list(reversed(bot1))

    exp_full = [(x, math.exp(x)) for x in _linspace(-0.45, 2.1, 45)]
    line_full = [(x, 1 - x) for x in _linspace(-0.35, 1.45, 20)]
    ln_full = [(x, math.log(x)) for x in _linspace(0.55, 2.4, 35)]

    x2_bot = _map(2, 0, xmin, xmax, ymin, ymax, w, h)
    x2_top = _map(2, math.exp(2), xmin, xmax, ymin, ymax, w, h)

    parts = [
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">',
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>',
        f'<path d="{_poly_path(region, xmin, xmax, ymin, ymax, w, h)}" fill="#2dd4bf" fill-opacity="0.30" stroke="none"/>',
        _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(2, "2")]),
        f'<polyline points="{_polyline(exp_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.8"/>',
        f'<polyline points="{_polyline(line_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.6"/>',
        f'<polyline points="{_polyline(ln_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#ea580c" stroke-width="1.6"/>',
        f'<line x1="{x2_bot[0]:.1f}" y1="{x2_bot[1]:.1f}" x2="{x2_top[0]:.1f}" y2="{x2_top[1]:.1f}" stroke="#475569" stroke-width="1.3" stroke-dasharray="3.5,2.5"/>',
        _dot_label(0, 1, "(0, 1)", -6, -5, xmin, xmax, ymin, ymax, w, h, "end"),
        _dot_label(1, 0, "(1, 0)", 0, 12, xmin, xmax, ymin, ymax, w, h, "middle"),
        _dot_label(2, math.log(2), "(2, ln 2)", 5, 3, xmin, xmax, ymin, ymax, w, h, "start"),
        _dot_label(2, math.exp(2), "(2, e²)", 5, 3, xmin, xmax, ymin, ymax, w, h, "start"),
        '<text x="132" y="25" font-size="8.5" fill="#2563eb" font-weight="600">y = eˣ</text>',
        '<text x="34" y="177" font-size="8.2" fill="#dc2626">y = 1 − x</text>',
        '<text x="148" y="128" font-size="8.2" fill="#ea580c">y = ln x</text>',
        '<text x="108" y="108" font-size="11" fill="#0f766e" font-weight="700">R</text>',
        '</svg>',
    ]
    return "\n".join(parts)

def svg_s1_q5_solution() -> str:
    # Dual panel: left = wrt x (2 strips), right = wrt y (3 bands matching handwritten note)
    w, h = 270, 200
    xmin, xmax, ymin, ymax = -0.5, 2.75, -0.9, 8.3

    def panel_base(title, body_svg):
        return (
            f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>'
            f'<text x="{w/2:.1f}" y="13" font-size="9.5" font-weight="700" fill="#1e293b" text-anchor="middle">{title}</text>'
            + body_svg +
            '</svg>'
        )

    exp_full = [(x, math.exp(x)) for x in _linspace(-0.4, 2.1, 45)]
    line_full = [(x, 1 - x) for x in _linspace(-0.3, 1.4, 15)]
    ln_full = [(x, math.log(x)) for x in _linspace(0.6, 2.4, 30)]
    x2_b = _map(2, 0, xmin, xmax, ymin, ymax, w, h)
    x2_t = _map(2, math.exp(2), xmin, xmax, ymin, ymax, w, h)
    x1_b = _map(1, 0, xmin, xmax, ymin, ymax, w, h)
    x1_t = _map(1, math.e, xmin, xmax, ymin, ymax, w, h)

    # Left panel: wrt x
    reg_x1 = [(x, math.exp(x)) for x in _linspace(0, 1, 20)] + [(x, 1 - x) for x in _linspace(1, 0, 10)]
    reg_x2 = [(x, math.exp(x)) for x in _linspace(1, 2, 25)] + [(x, math.log(x)) for x in _linspace(2, 1, 25)]
    rx1, ry1_t = _map(0.55, math.exp(0.55), xmin, xmax, ymin, ymax, w, h)
    _, ry1_b = _map(0.55, 0.45, xmin, xmax, ymin, ymax, w, h)
    rx2, ry2_t = _map(1.55, math.exp(1.55), xmin, xmax, ymin, ymax, w, h)
    _, ry2_b = _map(1.55, math.log(1.55), xmin, xmax, ymin, ymax, w, h)

    left_body = "\n".join([
        f'<path d="{_poly_path(reg_x1, xmin, xmax, ymin, ymax, w, h)}" fill="#38bdf8" fill-opacity="0.32"/>',
        f'<path d="{_poly_path(reg_x2, xmin, xmax, ymin, ymax, w, h)}" fill="#4ade80" fill-opacity="0.32"/>',
        _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(2, "2")]),
        f'<line x1="{x1_b[0]:.1f}" y1="{x1_b[1]:.1f}" x2="{x1_t[0]:.1f}" y2="{x1_t[1]:.1f}" stroke="#0284c7" stroke-width="1" stroke-dasharray="3,2"/>',
        f'<line x1="{x2_b[0]:.1f}" y1="{x2_b[1]:.1f}" x2="{x2_t[0]:.1f}" y2="{x2_t[1]:.1f}" stroke="#475569" stroke-width="1.2" stroke-dasharray="3,2"/>',
        f'<rect x="{rx1-3:.1f}" y="{ry1_t:.1f}" width="6" height="{ry1_b-ry1_t:.1f}" fill="#0284c7" fill-opacity="0.55" stroke="#0369a1" stroke-width="0.8"/>',
        f'<rect x="{rx2-3:.1f}" y="{ry2_t:.1f}" width="6" height="{ry2_b-ry2_t:.1f}" fill="#16a34a" fill-opacity="0.55" stroke="#15803d" stroke-width="0.8"/>',
        f'<polyline points="{_polyline(exp_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.6"/>',
        f'<polyline points="{_polyline(line_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.4"/>',
        f'<polyline points="{_polyline(ln_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#ea580c" stroke-width="1.4"/>',
        _dot_label(0, 1, "(0,1)", -6, -4, xmin, xmax, ymin, ymax, w, h, "end"),
        _dot_label(1, 0, "(1,0)", 0, 12, xmin, xmax, ymin, ymax, w, h, "middle"),
        _dot_label(2, math.exp(2), "(2,e²)", 5, 3, xmin, xmax, ymin, ymax, w, h, "start"),
        '<text x="90" y="132" font-size="8" fill="#0369a1" font-weight="700">[0, 1]</text>',
        '<text x="155" y="102" font-size="8" fill="#15803d" font-weight="700">[1, 2]</text>',
    ])

    # Right panel: wrt y (bands 1, 2, 3)
    ln2 = math.log(2)
    b1 = [(1 - y, y) for y in _linspace(0, ln2, 10)] + [(math.exp(y), y) for y in _linspace(ln2, 0, 15)]
    b2 = [(1 - y, y) for y in _linspace(ln2, 1, 10)] + [(2, y) for y in _linspace(1, ln2, 10)]
    b3 = [(math.log(y), y) for y in _linspace(1, math.exp(2), 35)] + [(2, y) for y in _linspace(math.exp(2), 1, 15)]

    _, y_ln2 = _map(0, ln2, xmin, xmax, ymin, ymax, w, h)
    x_right_ln2, _ = _map(2, ln2, xmin, xmax, ymin, ymax, w, h)
    _, y_1 = _map(0, 1, xmin, xmax, ymin, ymax, w, h)
    x_right_1, _ = _map(2, 1, xmin, xmax, ymin, ymax, w, h)
    x_left_0, _ = _map(0, 0, xmin, xmax, ymin, ymax, w, h)

    right_body = "\n".join([
        f'<path d="{_poly_path(b1, xmin, xmax, ymin, ymax, w, h)}" fill="#38bdf8" fill-opacity="0.38"/>',
        f'<path d="{_poly_path(b2, xmin, xmax, ymin, ymax, w, h)}" fill="#fb7185" fill-opacity="0.38"/>',
        f'<path d="{_poly_path(b3, xmin, xmax, ymin, ymax, w, h)}" fill="#facc15" fill-opacity="0.38"/>',
        _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(1, "1"), (2, "2")]),
        f'<line x1="{x_left_0:.1f}" y1="{y_ln2:.1f}" x2="{x_right_ln2:.1f}" y2="{y_ln2:.1f}" stroke="#be123c" stroke-width="0.9" stroke-dasharray="3,2"/>',
        f'<line x1="{x_left_0:.1f}" y1="{y_1:.1f}" x2="{x_right_1:.1f}" y2="{y_1:.1f}" stroke="#b45309" stroke-width="0.9" stroke-dasharray="3,2"/>',
        f'<line x1="{x2_b[0]:.1f}" y1="{x2_b[1]:.1f}" x2="{x2_t[0]:.1f}" y2="{x2_t[1]:.1f}" stroke="#475569" stroke-width="1.2" stroke-dasharray="3,2"/>',
        f'<polyline points="{_polyline(exp_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.6"/>',
        f'<polyline points="{_polyline(line_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.4"/>',
        f'<polyline points="{_polyline(ln_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#ea580c" stroke-width="1.4"/>',
        f'<text x="{x_left_0-4:.1f}" y="{y_ln2+2:.1f}" font-size="7.5" fill="#be123c" text-anchor="end">ln 2</text>',
        f'<text x="{x_left_0-4:.1f}" y="{y_1-1:.1f}" font-size="7.5" fill="#b45309" text-anchor="end">1</text>',
        f'<text x="{x2_t[0]+4:.1f}" y="{x2_t[1]+3:.1f}" font-size="8" fill="#0f172a">(2,e²)</text>',
        '<text x="135" y="164" font-size="8" font-weight="700" fill="#0369a1">①</text>',
        '<text x="148" y="154" font-size="8" font-weight="700" fill="#be123c">②</text>',
        '<text x="165" y="108" font-size="9.5" font-weight="700" fill="#a16207">③</text>',
        '<text x="155" y="65" font-size="8" fill="#2563eb">x = ln y</text>',
    ])

    return (
        '<div style="display:flex; gap:10px; justify-content:center; margin:6px 0;">'
        + panel_base("ตามแกน x (2 ช่วง: [0,1] + [1,2])", left_body)
        + panel_base("ตามแกน y (3 แถบ: ① [0,ln 2] ② [ln 2,1] ③ [1,e²])", right_body)
        + '</div>'
    )

# ---------------------------------------------------------------------------
# 2. Set 1 Q12: Tutorial [T-1]-style: y = x^2 + 1, y = 1-x, y = (x-1)/2, x=2
# ---------------------------------------------------------------------------
def svg_s1_q12_exam() -> str:
    w, h = 235, 190
    xmin, xmax, ymin, ymax = -0.5, 2.65, -0.55, 5.6
    top_pts = [(x, x**2 + 1) for x in _linspace(0, 2, 35)]
    bot1 = [(x, 1 - x) for x in _linspace(0, 1, 10)]
    bot2 = [(x, 0.5 * (x - 1)) for x in _linspace(1, 2, 10)]
    region = top_pts + list(reversed(bot2)) + list(reversed(bot1))

    parab = [(x, x**2 + 1) for x in _linspace(-0.4, 2.1, 40)]
    l1 = [(x, 1 - x) for x in _linspace(-0.3, 1.35, 15)]
    l2 = [(x, 0.5 * (x - 1)) for x in _linspace(0.5, 2.4, 15)]
    x2b = _map(2, 0, xmin, xmax, ymin, ymax, w, h)
    x2t = _map(2, 5, xmin, xmax, ymin, ymax, w, h)

    return "\n".join([
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">',
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>',
        f'<path d="{_poly_path(region, xmin, xmax, ymin, ymax, w, h)}" fill="#a78bfa" fill-opacity="0.28"/>',
        _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(2, "2")]),
        f'<polyline points="{_polyline(parab, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.8"/>',
        f'<polyline points="{_polyline(l1, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.6"/>',
        f'<polyline points="{_polyline(l2, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#ea580c" stroke-width="1.6"/>',
        f'<line x1="{x2b[0]:.1f}" y1="{x2b[1]:.1f}" x2="{x2t[0]:.1f}" y2="{x2t[1]:.1f}" stroke="#475569" stroke-width="1.3" stroke-dasharray="3.5,2.5"/>',
        _dot_label(0, 1, "(0, 1)", -6, -5, xmin, xmax, ymin, ymax, w, h, "end"),
        _dot_label(1, 0, "(1, 0)", 0, 12, xmin, xmax, ymin, ymax, w, h, "middle"),
        _dot_label(2, 0.5, "(2, 1/2)", 5, 3, xmin, xmax, ymin, ymax, w, h, "start"),
        _dot_label(2, 5, "(2, 5)", 5, 3, xmin, xmax, ymin, ymax, w, h, "start"),
        '<text x="115" y="42" font-size="8.5" fill="#2563eb" font-weight="600">y = x² + 1</text>',
        '<text x="34" y="172" font-size="8" fill="#dc2626">y = 1−x</text>',
        '<text x="138" y="135" font-size="8" fill="#ea580c">y = (x−1)/2</text>',
        '<text x="125" y="102" font-size="11" fill="#6d28d9" font-weight="700">R</text>',
        '</svg>',
    ])

def svg_s1_q12_solution() -> str:
    w, h = 270, 195
    xmin, xmax, ymin, ymax = -0.5, 2.75, -0.55, 5.6
    parab = [(x, x**2 + 1) for x in _linspace(-0.4, 2.1, 40)]
    l1 = [(x, 1 - x) for x in _linspace(-0.3, 1.35, 15)]
    l2 = [(x, 0.5 * (x - 1)) for x in _linspace(0.5, 2.4, 15)]
    x2b = _map(2, 0, xmin, xmax, ymin, ymax, w, h)
    x2t = _map(2, 5, xmin, xmax, ymin, ymax, w, h)
    x1b = _map(1, 0, xmin, xmax, ymin, ymax, w, h)
    x1t = _map(1, 2, xmin, xmax, ymin, ymax, w, h)

    reg_x1 = [(x, x**2 + 1) for x in _linspace(0, 1, 20)] + [(x, 1 - x) for x in _linspace(1, 0, 10)]
    reg_x2 = [(x, x**2 + 1) for x in _linspace(1, 2, 20)] + [(x, 0.5*(x - 1)) for x in _linspace(2, 1, 10)]

    left = (
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">'
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>'
        f'<text x="{w/2:.1f}" y="13" font-size="9.5" font-weight="700" fill="#1e293b" text-anchor="middle">ตามแกน x ([0, 1] + [1, 2])</text>'
        f'<path d="{_poly_path(reg_x1, xmin, xmax, ymin, ymax, w, h)}" fill="#38bdf8" fill-opacity="0.32"/>'
        f'<path d="{_poly_path(reg_x2, xmin, xmax, ymin, ymax, w, h)}" fill="#4ade80" fill-opacity="0.32"/>'
        + _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(1, "1"), (2, "2")])
        + f'<line x1="{x1b[0]:.1f}" y1="{x1b[1]:.1f}" x2="{x1t[0]:.1f}" y2="{x1t[1]:.1f}" stroke="#0284c7" stroke-width="1" stroke-dasharray="3,2"/>'
        + f'<line x1="{x2b[0]:.1f}" y1="{x2b[1]:.1f}" x2="{x2t[0]:.1f}" y2="{x2t[1]:.1f}" stroke="#475569" stroke-width="1.2" stroke-dasharray="3,2"/>'
        + f'<polyline points="{_polyline(parab, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.6"/>'
        + f'<polyline points="{_polyline(l1, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.4"/>'
        + f'<polyline points="{_polyline(l2, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#ea580c" stroke-width="1.4"/>'
        + _dot_label(0, 1, "(0,1)", -5, -4, xmin, xmax, ymin, ymax, w, h, "end")
        + _dot_label(2, 5, "(2,5)", 4, 3, xmin, xmax, ymin, ymax, w, h, "start")
        + '</svg>'
    )

    b1 = [(1 - y, y) for y in _linspace(0, 0.5, 8)] + [(2*y + 1, y) for y in _linspace(0.5, 0, 8)]
    b2 = [(1 - y, y) for y in _linspace(0.5, 1, 8)] + [(2, y) for y in _linspace(1, 0.5, 8)]
    b3 = [(math.sqrt(y - 1), y) for y in _linspace(1, 5, 30)] + [(2, y) for y in _linspace(5, 1, 10)]
    x0, y05 = _map(0, 0.5, xmin, xmax, ymin, ymax, w, h)
    x2, _ = _map(2, 0.5, xmin, xmax, ymin, ymax, w, h)
    _, y1 = _map(0, 1, xmin, xmax, ymin, ymax, w, h)

    right = (
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">'
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>'
        f'<text x="{w/2:.1f}" y="13" font-size="9.5" font-weight="700" fill="#1e293b" text-anchor="middle">ตามแกน y (①[0,½] ②[½,1] ③[1,5])</text>'
        f'<path d="{_poly_path(b1, xmin, xmax, ymin, ymax, w, h)}" fill="#38bdf8" fill-opacity="0.38"/>'
        f'<path d="{_poly_path(b2, xmin, xmax, ymin, ymax, w, h)}" fill="#fb7185" fill-opacity="0.38"/>'
        f'<path d="{_poly_path(b3, xmin, xmax, ymin, ymax, w, h)}" fill="#facc15" fill-opacity="0.38"/>'
        + _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(1, "1"), (2, "2")])
        + f'<line x1="{x0:.1f}" y1="{y05:.1f}" x2="{x2:.1f}" y2="{y05:.1f}" stroke="#be123c" stroke-width="0.9" stroke-dasharray="3,2"/>'
        + f'<line x1="{x0:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y1:.1f}" stroke="#b45309" stroke-width="0.9" stroke-dasharray="3,2"/>'
        + f'<line x1="{x2b[0]:.1f}" y1="{x2b[1]:.1f}" x2="{x2t[0]:.1f}" y2="{x2t[1]:.1f}" stroke="#475569" stroke-width="1.2" stroke-dasharray="3,2"/>'
        + f'<polyline points="{_polyline(parab, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.6"/>'
        + f'<polyline points="{_polyline(l1, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.4"/>'
        + f'<polyline points="{_polyline(l2, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#ea580c" stroke-width="1.4"/>'
        + f'<text x="{x0-4:.1f}" y="{y05+3:.1f}" font-size="8" fill="#be123c" text-anchor="end">1/2</text>'
        + f'<text x="{x0-4:.1f}" y="{y1+2:.1f}" font-size="8" fill="#b45309" text-anchor="end">1</text>'
        + '<text x="135" y="159" font-size="8.5" font-weight="700" fill="#0369a1">①</text>'
        + '<text x="148" y="148" font-size="8.5" font-weight="700" fill="#be123c">②</text>'
        + '<text x="165" y="102" font-size="9.5" font-weight="700" fill="#a16207">③</text>'
        + '</svg>'
    )
    return f'<div style="display:flex; gap:10px; justify-content:center; margin:6px 0;">{left}{right}</div>'

# ---------------------------------------------------------------------------
# 3. Set 2 Q4: Modified [T-1], x in [0, e]
# ---------------------------------------------------------------------------
def svg_s2_q4_exam() -> str:
    w, h = 235, 195
    e = math.e
    ee = math.exp(e)
    xmin, xmax, ymin, ymax = -0.6, 3.55, -1.3, 16.8
    top_pts = [(x, math.exp(x)) for x in _linspace(0, e, 45)]
    bot1 = [(x, 1 - x) for x in _linspace(0, 1, 10)]
    bot2 = [(x, math.log(x)) for x in _linspace(1, e, 25)]
    region = top_pts + list(reversed(bot2)) + list(reversed(bot1))

    exp_full = [(x, math.exp(x)) for x in _linspace(-0.4, e + 0.08, 50)]
    line_full = [(x, 1 - x) for x in _linspace(-0.3, 1.5, 15)]
    ln_full = [(x, math.log(x)) for x in _linspace(0.5, 3.2, 30)]
    xeb = _map(e, 0, xmin, xmax, ymin, ymax, w, h)
    xet = _map(e, ee, xmin, xmax, ymin, ymax, w, h)

    return "\n".join([
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">',
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>',
        f'<path d="{_poly_path(region, xmin, xmax, ymin, ymax, w, h)}" fill="#f59e0b" fill-opacity="0.28"/>',
        _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(e, "e")]),
        f'<polyline points="{_polyline(exp_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.8"/>',
        f'<polyline points="{_polyline(line_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.5"/>',
        f'<polyline points="{_polyline(ln_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#ea580c" stroke-width="1.5"/>',
        f'<line x1="{xeb[0]:.1f}" y1="{xeb[1]:.1f}" x2="{xet[0]:.1f}" y2="{xet[1]:.1f}" stroke="#475569" stroke-width="1.3" stroke-dasharray="3.5,2.5"/>',
        _dot_label(0, 1, "(0, 1)", -6, -5, xmin, xmax, ymin, ymax, w, h, "end"),
        _dot_label(1, 0, "(1, 0)", 0, 12, xmin, xmax, ymin, ymax, w, h, "middle"),
        _dot_label(e, 1, "(e, 1)", 5, 3, xmin, xmax, ymin, ymax, w, h, "start"),
        _dot_label(e, ee, "(e, eᵉ)", 5, 3, xmin, xmax, ymin, ymax, w, h, "start"),
        '<text x="122" y="45" font-size="8.5" fill="#2563eb" font-weight="600">y = eˣ</text>',
        '<text x="160" y="138" font-size="8" fill="#ea580c">y = ln x</text>',
        '<text x="135" y="105" font-size="11" fill="#b45309" font-weight="700">R</text>',
        '</svg>',
    ])

def svg_s2_q4_solution() -> str:
    w, h = 270, 200
    e = math.e
    ee = math.exp(e)
    xmin, xmax, ymin, ymax = -0.55, 3.65, -1.3, 16.8
    exp_full = [(x, math.exp(x)) for x in _linspace(-0.4, e + 0.08, 50)]
    line_full = [(x, 1 - x) for x in _linspace(-0.3, 1.5, 15)]
    ln_full = [(x, math.log(x)) for x in _linspace(0.5, 3.2, 30)]
    xeb = _map(e, 0, xmin, xmax, ymin, ymax, w, h)
    xet = _map(e, ee, xmin, xmax, ymin, ymax, w, h)
    x1b = _map(1, 0, xmin, xmax, ymin, ymax, w, h)
    x1t = _map(1, e, xmin, xmax, ymin, ymax, w, h)

    rx1 = [(x, math.exp(x)) for x in _linspace(0, 1, 20)] + [(x, 1 - x) for x in _linspace(1, 0, 10)]
    rx2 = [(x, math.exp(x)) for x in _linspace(1, e, 30)] + [(x, math.log(x)) for x in _linspace(e, 1, 25)]

    left = (
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">'
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>'
        f'<text x="{w/2:.1f}" y="13" font-size="9.5" font-weight="700" fill="#1e293b" text-anchor="middle">ตามแกน x ([0, 1] + [1, e])</text>'
        f'<path d="{_poly_path(rx1, xmin, xmax, ymin, ymax, w, h)}" fill="#38bdf8" fill-opacity="0.34"/>'
        f'<path d="{_poly_path(rx2, xmin, xmax, ymin, ymax, w, h)}" fill="#4ade80" fill-opacity="0.34"/>'
        + _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(1, "1"), (e, "e")])
        + f'<line x1="{x1b[0]:.1f}" y1="{x1b[1]:.1f}" x2="{x1t[0]:.1f}" y2="{x1t[1]:.1f}" stroke="#0284c7" stroke-width="1" stroke-dasharray="3,2"/>'
        + f'<line x1="{xeb[0]:.1f}" y1="{xeb[1]:.1f}" x2="{xet[0]:.1f}" y2="{xet[1]:.1f}" stroke="#475569" stroke-width="1.2" stroke-dasharray="3,2"/>'
        + f'<polyline points="{_polyline(exp_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.6"/>'
        + f'<polyline points="{_polyline(line_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.4"/>'
        + f'<polyline points="{_polyline(ln_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#ea580c" stroke-width="1.4"/>'
        + _dot_label(e, 1, "(e,1)", 4, 3, xmin, xmax, ymin, ymax, w, h, "start")
        + _dot_label(e, ee, "(e,eᵉ)", 4, 3, xmin, xmax, ymin, ymax, w, h, "start")
        + '</svg>'
    )

    b1 = [(1 - y, y) for y in _linspace(0, 1, 10)] + [(math.exp(y), y) for y in _linspace(1, 0, 15)]
    b2 = [(math.log(y), y) for y in _linspace(1, ee, 40)] + [(e, y) for y in _linspace(ee, 1, 15)]
    x0, y1 = _map(0, 1, xmin, xmax, ymin, ymax, w, h)
    xe, _ = _map(e, 1, xmin, xmax, ymin, ymax, w, h)

    right = (
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">'
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>'
        f'<text x="{w/2:.1f}" y="13" font-size="9.5" font-weight="700" fill="#1e293b" text-anchor="middle">ตามแกน y (2 แถบเท่านั้น: ①[0,1] ②[1,eᵉ])</text>'
        f'<path d="{_poly_path(b1, xmin, xmax, ymin, ymax, w, h)}" fill="#38bdf8" fill-opacity="0.42"/>'
        f'<path d="{_poly_path(b2, xmin, xmax, ymin, ymax, w, h)}" fill="#facc15" fill-opacity="0.38"/>'
        + _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(1, "1"), (e, "e")])
        + f'<line x1="{x0:.1f}" y1="{y1:.1f}" x2="{xe:.1f}" y2="{y1:.1f}" stroke="#b45309" stroke-width="1" stroke-dasharray="3,2"/>'
        + f'<line x1="{xeb[0]:.1f}" y1="{xeb[1]:.1f}" x2="{xet[0]:.1f}" y2="{xet[1]:.1f}" stroke="#475569" stroke-width="1.2" stroke-dasharray="3,2"/>'
        + f'<polyline points="{_polyline(exp_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.6"/>'
        + f'<polyline points="{_polyline(line_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.4"/>'
        + f'<polyline points="{_polyline(ln_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#ea580c" stroke-width="1.4"/>'
        + f'<text x="{x0-4:.1f}" y="{y1+3:.1f}" font-size="8" fill="#b45309" text-anchor="end">1</text>'
        + '<text x="125" y="164" font-size="8.5" font-weight="700" fill="#0369a1">①</text>'
        + '<text x="175" y="95" font-size="10" font-weight="700" fill="#a16207">②</text>'
        + _dot_label(e, 1, "(e,1)", 4, 3, xmin, xmax, ymin, ymax, w, h, "start")
        + _dot_label(e, ee, "(e,eᵉ)", 4, 3, xmin, xmax, ymin, ymax, w, h, "start")
        + '</svg>'
    )
    return f'<div style="display:flex; gap:10px; justify-content:center; margin:6px 0;">{left}{right}</div>'

# ---------------------------------------------------------------------------
# 4. Set 2 Q10: y = sqrt(x), y = x - 2, x-axis
# ---------------------------------------------------------------------------
def svg_s2_q10_exam() -> str:
    w, h = 235, 165
    xmin, xmax, ymin, ymax = -0.5, 4.7, -0.6, 2.7
    top = [(x, math.sqrt(x)) for x in _linspace(0, 4, 40)]
    bot = [(x, x - 2) for x in _linspace(4, 2, 10)]
    region = top + bot
    sq = [(x, math.sqrt(x)) for x in _linspace(0, 4.4, 45)]
    ln = [(x, x - 2) for x in _linspace(1.5, 4.4, 20)]

    return "\n".join([
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">',
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>',
        f'<path d="{_poly_path(region, xmin, xmax, ymin, ymax, w, h)}" fill="#38bdf8" fill-opacity="0.28"/>',
        _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(2, "2"), (4, "4")], yticks=[(2, "2")]),
        f'<polyline points="{_polyline(sq, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.8"/>',
        f'<polyline points="{_polyline(ln, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.6"/>',
        _dot_label(0, 0, "(0,0)", -4, 11, xmin, xmax, ymin, ymax, w, h, "end"),
        _dot_label(2, 0, "(2,0)", 0, 12, xmin, xmax, ymin, ymax, w, h, "middle"),
        _dot_label(4, 2, "(4,2)", 5, -3, xmin, xmax, ymin, ymax, w, h, "start"),
        '<text x="95" y="42" font-size="8.5" fill="#2563eb" font-weight="600">y = √x</text>',
        '<text x="165" y="102" font-size="8.2" fill="#dc2626">y = x − 2</text>',
        '<text x="115" y="96" font-size="11" fill="#0369a1" font-weight="700">R</text>',
        '</svg>',
    ])

def svg_s2_q10_solution() -> str:
    w, h = 270, 175
    xmin, xmax, ymin, ymax = -0.5, 4.8, -0.6, 2.7
    top = [(x, math.sqrt(x)) for x in _linspace(0, 4, 40)]
    bot = [(x, x - 2) for x in _linspace(4, 2, 10)]
    region = top + bot
    sq = [(x, math.sqrt(x)) for x in _linspace(0, 4.4, 45)]
    ln = [(x, x - 2) for x in _linspace(1.5, 4.4, 20)]

    # wrt y: 1 horizontal strip
    xl, yv = _map(1.0, 1.0, xmin, xmax, ymin, ymax, w, h)
    xr, _ = _map(3.0, 1.0, xmin, xmax, ymin, ymax, w, h)
    left = (
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">'
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>'
        f'<text x="{w/2:.1f}" y="13" font-size="9.5" font-weight="700" fill="#1e293b" text-anchor="middle">ตามแกน y (ช่วงเดียว [0, 2])</text>'
        f'<path d="{_poly_path(region, xmin, xmax, ymin, ymax, w, h)}" fill="#38bdf8" fill-opacity="0.28"/>'
        + _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(2, "2"), (4, "4")], yticks=[(2, "2")])
        + f'<rect x="{xl:.1f}" y="{yv-3:.1f}" width="{xr-xl:.1f}" height="6" fill="#0284c7" fill-opacity="0.55" stroke="#0369a1" stroke-width="0.8"/>'
        + f'<polyline points="{_polyline(sq, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.6"/>'
        + f'<polyline points="{_polyline(ln, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.5"/>'
        + _dot_label(4, 2, "(4,2)", 4, -3, xmin, xmax, ymin, ymax, w, h, "start")
        + '</svg>'
    )

    r1 = [(x, math.sqrt(x)) for x in _linspace(0, 2, 20)] + [(2, 0), (0, 0)]
    r2 = [(x, math.sqrt(x)) for x in _linspace(2, 4, 20)] + [(x, x - 2) for x in _linspace(4, 2, 10)]
    x2b = _map(2, 0, xmin, xmax, ymin, ymax, w, h)
    x2t = _map(2, math.sqrt(2), xmin, xmax, ymin, ymax, w, h)

    right = (
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">'
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>'
        f'<text x="{w/2:.1f}" y="13" font-size="9.5" font-weight="700" fill="#1e293b" text-anchor="middle">ตามแกน x (2 ช่วง: [0, 2] + [2, 4])</text>'
        f'<path d="{_poly_path(r1, xmin, xmax, ymin, ymax, w, h)}" fill="#38bdf8" fill-opacity="0.34"/>'
        f'<path d="{_poly_path(r2, xmin, xmax, ymin, ymax, w, h)}" fill="#4ade80" fill-opacity="0.34"/>'
        + _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(2, "2"), (4, "4")], yticks=[(2, "2")])
        + f'<line x1="{x2b[0]:.1f}" y1="{x2b[1]:.1f}" x2="{x2t[0]:.1f}" y2="{x2t[1]:.1f}" stroke="#0284c7" stroke-width="1.1" stroke-dasharray="3,2"/>'
        + f'<polyline points="{_polyline(sq, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.6"/>'
        + f'<polyline points="{_polyline(ln, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.5"/>'
        + _dot_label(4, 2, "(4,2)", 4, -3, xmin, xmax, ymin, ymax, w, h, "start")
        + '</svg>'
    )
    return f'<div style="display:flex; gap:10px; justify-content:center; margin:6px 0;">{left}{right}</div>'

# ---------------------------------------------------------------------------
# 5. Set 2 Q12: Tutorial [T-1]-style: x=0, x=2, y=0, top y=2-x [0,1] & y=e^(x-1) [1,2]
# ---------------------------------------------------------------------------
def svg_s2_q12_exam() -> str:
    w, h = 235, 185
    xmin, xmax, ymin, ymax = -0.45, 2.55, -0.45, 3.25
    top1 = [(x, 2 - x) for x in _linspace(0, 1, 10)]
    top2 = [(x, math.exp(x - 1)) for x in _linspace(1, 2, 25)]
    region = top1 + top2 + [(2, 0), (0, 0)]

    l_full = [(x, 2 - x) for x in _linspace(-0.2, 1.5, 15)]
    e_full = [(x, math.exp(x - 1)) for x in _linspace(0.5, 2.15, 30)]
    x2b = _map(2, 0, xmin, xmax, ymin, ymax, w, h)
    x2t = _map(2, math.e, xmin, xmax, ymin, ymax, w, h)

    return "\n".join([
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">',
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>',
        f'<path d="{_poly_path(region, xmin, xmax, ymin, ymax, w, h)}" fill="#2dd4bf" fill-opacity="0.28"/>',
        _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(1, "1"), (2, "2")], yticks=[(1, "1")]),
        f'<polyline points="{_polyline(l_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.6"/>',
        f'<polyline points="{_polyline(e_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.8"/>',
        f'<line x1="{x2b[0]:.1f}" y1="{x2b[1]:.1f}" x2="{x2t[0]:.1f}" y2="{x2t[1]:.1f}" stroke="#475569" stroke-width="1.3" stroke-dasharray="3.5,2.5"/>',
        _dot_label(0, 2, "(0, 2)", -6, -4, xmin, xmax, ymin, ymax, w, h, "end"),
        _dot_label(1, 1, "(1, 1)", 0, -8, xmin, xmax, ymin, ymax, w, h, "middle"),
        _dot_label(2, math.e, "(2, e)", 5, 3, xmin, xmax, ymin, ymax, w, h, "start"),
        '<text x="72" y="64" font-size="8" fill="#dc2626">y = 2 − x</text>',
        '<text x="134" y="38" font-size="8.2" fill="#2563eb" font-weight="600">y = eˣ⁻¹</text>',
        '<text x="115" y="132" font-size="11" fill="#0f766e" font-weight="700">R</text>',
        '</svg>',
    ])

def svg_s2_q12_solution() -> str:
    w, h = 270, 195
    xmin, xmax, ymin, ymax = -0.45, 2.6, -0.45, 3.25
    l_full = [(x, 2 - x) for x in _linspace(-0.2, 1.5, 15)]
    e_full = [(x, math.exp(x - 1)) for x in _linspace(0.5, 2.15, 30)]
    x2b = _map(2, 0, xmin, xmax, ymin, ymax, w, h)
    x2t = _map(2, math.e, xmin, xmax, ymin, ymax, w, h)
    x1b = _map(1, 0, xmin, xmax, ymin, ymax, w, h)
    x1t = _map(1, 1, xmin, xmax, ymin, ymax, w, h)

    r1 = [(0, 0), (1, 0), (1, 1), (0, 2)]
    r2 = [(1, 0), (2, 0)] + [(x, math.exp(x - 1)) for x in _linspace(2, 1, 20)]

    left = (
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">'
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>'
        f'<text x="{w/2:.1f}" y="13" font-size="9.5" font-weight="700" fill="#1e293b" text-anchor="middle">ตามแกน x ([0, 1] + [1, 2])</text>'
        f'<path d="{_poly_path(r1, xmin, xmax, ymin, ymax, w, h)}" fill="#38bdf8" fill-opacity="0.32"/>'
        f'<path d="{_poly_path(r2, xmin, xmax, ymin, ymax, w, h)}" fill="#4ade80" fill-opacity="0.32"/>'
        + _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(1, "1"), (2, "2")], yticks=[(1, "1"), (2, "2")])
        + f'<line x1="{x1b[0]:.1f}" y1="{x1b[1]:.1f}" x2="{x1t[0]:.1f}" y2="{x1t[1]:.1f}" stroke="#0284c7" stroke-width="1" stroke-dasharray="3,2"/>'
        + f'<line x1="{x2b[0]:.1f}" y1="{x2b[1]:.1f}" x2="{x2t[0]:.1f}" y2="{x2t[1]:.1f}" stroke="#475569" stroke-width="1.2" stroke-dasharray="3,2"/>'
        + f'<polyline points="{_polyline(l_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.5"/>'
        + f'<polyline points="{_polyline(e_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.6"/>'
        + _dot_label(1, 1, "(1,1)", 0, -8, xmin, xmax, ymin, ymax, w, h, "middle")
        + _dot_label(2, math.e, "(2,e)", 4, 3, xmin, xmax, ymin, ymax, w, h, "start")
        + '</svg>'
    )

    b1 = [(0, 0), (2, 0), (2, 1), (0, 1)]
    b2L = [(0, 1), (1, 1), (0, 2)]
    b2R = [(1 + math.log(y), y) for y in _linspace(1, 2, 15)] + [(2, 2), (2, 1)]
    b3 = [(1 + math.log(y), y) for y in _linspace(2, math.e, 15)] + [(2, math.e), (2, 2)]
    x0, y1 = _map(0, 1, xmin, xmax, ymin, ymax, w, h)
    x2, _ = _map(2, 1, xmin, xmax, ymin, ymax, w, h)
    _, y2 = _map(0, 2, xmin, xmax, ymin, ymax, w, h)

    right = (
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">'
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>'
        f'<text x="{w/2:.1f}" y="13" font-size="9.5" font-weight="700" fill="#1e293b" text-anchor="middle">ตามแกน y (①[0,1] ②[1,2] ③[2,e])</text>'
        f'<path d="{_poly_path(b1, xmin, xmax, ymin, ymax, w, h)}" fill="#38bdf8" fill-opacity="0.38"/>'
        f'<path d="{_poly_path(b2L, xmin, xmax, ymin, ymax, w, h)}" fill="#fb7185" fill-opacity="0.38"/>'
        f'<path d="{_poly_path(b2R, xmin, xmax, ymin, ymax, w, h)}" fill="#fb7185" fill-opacity="0.38"/>'
        f'<path d="{_poly_path(b3, xmin, xmax, ymin, ymax, w, h)}" fill="#facc15" fill-opacity="0.42"/>'
        + _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(1, "1"), (2, "2")], yticks=[(1, "1"), (2, "2")])
        + f'<line x1="{x0:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y1:.1f}" stroke="#0369a1" stroke-width="0.9" stroke-dasharray="3,2"/>'
        + f'<line x1="{x0:.1f}" y1="{y2:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#be123c" stroke-width="0.9" stroke-dasharray="3,2"/>'
        + f'<line x1="{x2b[0]:.1f}" y1="{x2b[1]:.1f}" x2="{x2t[0]:.1f}" y2="{x2t[1]:.1f}" stroke="#475569" stroke-width="1.2" stroke-dasharray="3,2"/>'
        + f'<polyline points="{_polyline(l_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.5"/>'
        + f'<polyline points="{_polyline(e_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.6"/>'
        + '<text x="125" y="148" font-size="9" font-weight="700" fill="#0369a1">①</text>'
        + '<text x="72" y="106" font-size="8.5" font-weight="700" fill="#be123c">②L</text>'
        + '<text x="172" y="106" font-size="8.5" font-weight="700" fill="#be123c">②R</text>'
        + '<text x="184" y="64" font-size="9" font-weight="700" fill="#a16207">③</text>'
        + _dot_label(2, math.e, "(2,e)", 4, 3, xmin, xmax, ymin, ymax, w, h, "start")
        + '</svg>'
    )
    return f'<div style="display:flex; gap:10px; justify-content:center; margin:6px 0;">{left}{right}</div>'
