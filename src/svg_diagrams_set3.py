"""Inline SVG coordinate plots for Set 3 Area Between Curves questions (Q9a & Q9b)."""
import math
from svg_diagrams import _map, _polyline, _poly_path, _axes_svg, _dot_label, _linspace


def svg_s3_q9a_exam() -> str:
    """Compact exam diagram for Note P136: x = y^3 - y and x = 1 - y^4."""
    w, h = 185, 140
    xmin, xmax, ymin, ymax = -0.65, 1.35, -1.35, 1.35

    left_full = [(y**3 - y, y) for y in _linspace(-1.22, 1.22, 60)]
    right_full = [(1 - y**4, y) for y in _linspace(-1.18, 1.18, 60)]
    region = [(y**3 - y, y) for y in _linspace(-1.0, 1.0, 50)] + [
        (1 - y**4, y) for y in _linspace(1.0, -1.0, 50)
    ]

    lbl_l = _map(-0.42, 1.05, xmin, xmax, ymin, ymax, w, h)
    lbl_r = _map(0.60, 0.92, xmin, xmax, ymin, ymax, w, h)
    lbl_reg = _map(0.45, 0.0, xmin, xmax, ymin, ymax, w, h)

    parts = [
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">',
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>',
        f'<path d="{_poly_path(region, xmin, xmax, ymin, ymax, w, h)}" fill="#38bdf8" fill-opacity="0.30" stroke="none"/>',
        _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(1, "1")], yticks=[(-1, "−1"), (1, "1")]),
        f'<polyline points="{_polyline(left_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.6"/>',
        f'<polyline points="{_polyline(right_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.6"/>',
        _dot_label(0, 1, "", 0, 0, xmin, xmax, ymin, ymax, w, h),
        _dot_label(0, -1, "", 0, 0, xmin, xmax, ymin, ymax, w, h),
        _dot_label(1, 0, "", 0, 0, xmin, xmax, ymin, ymax, w, h),
        f'<text x="{lbl_l[0]:.1f}" y="{lbl_l[1]:.1f}" font-size="8" font-weight="600" fill="#2563eb" text-anchor="end">x = y³−y</text>',
        f'<text x="{lbl_r[0]:.1f}" y="{lbl_r[1]:.1f}" font-size="8" font-weight="600" fill="#dc2626">x = 1−y⁴</text>',
        f'<text x="{lbl_reg[0]:.1f}" y="{lbl_reg[1]-3:.1f}" font-size="9" font-weight="700" fill="#0369a1" text-anchor="middle">R₁</text>',
        "</svg>",
    ]
    return "\n".join(parts)


def svg_s3_q9a_solution() -> str:
    """Solution diagram for Note P136 showing horizontal strip Δy."""
    w, h = 250, 185
    xmin, xmax, ymin, ymax = -0.65, 1.38, -1.35, 1.35

    left_full = [(y**3 - y, y) for y in _linspace(-1.22, 1.22, 60)]
    right_full = [(1 - y**4, y) for y in _linspace(-1.18, 1.18, 60)]
    region = [(y**3 - y, y) for y in _linspace(-1.0, 1.0, 50)] + [
        (1 - y**4, y) for y in _linspace(1.0, -1.0, 50)
    ]

    ymid = 0.30
    xl_p, y_top_p = _map(ymid**3 - ymid, ymid + 0.05, xmin, xmax, ymin, ymax, w, h)
    xr_p, y_bot_p = _map(1 - ymid**4, ymid - 0.05, xmin, xmax, ymin, ymax, w, h)

    lbl_l = _map(-0.42, 1.05, xmin, xmax, ymin, ymax, w, h)
    lbl_r = _map(0.65, 0.96, xmin, xmax, ymin, ymax, w, h)

    parts = [
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">',
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>',
        f'<text x="{w/2:.1f}" y="12" font-size="9" font-weight="700" fill="#1e293b" text-anchor="middle">แถบแนวนอน (dy) ช่วง y ∈ [−1, 1]</text>',
        f'<path d="{_poly_path(region, xmin, xmax, ymin, ymax, w, h)}" fill="#38bdf8" fill-opacity="0.30" stroke="none"/>',
        _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(1, "1")], yticks=[(-1, "−1"), (1, "1")]),
        f'<rect x="{xl_p:.1f}" y="{y_top_p:.1f}" width="{xr_p - xl_p:.1f}" height="{y_bot_p - y_top_p:.1f}" fill="#0284c7" fill-opacity="0.55" stroke="#0369a1" stroke-width="0.9"/>',
        f'<polyline points="{_polyline(left_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#2563eb" stroke-width="1.7"/>',
        f'<polyline points="{_polyline(right_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.7"/>',
        _dot_label(0, 1, "(0, 1)", 6, -4, xmin, xmax, ymin, ymax, w, h, "start"),
        _dot_label(0, -1, "(0, −1)", 6, 8, xmin, xmax, ymin, ymax, w, h, "start"),
        _dot_label(1, 0, "(1, 0)", 4, -5, xmin, xmax, ymin, ymax, w, h, "start"),
        f'<text x="{lbl_l[0]:.1f}" y="{lbl_l[1]:.1f}" font-size="8.2" font-weight="600" fill="#2563eb" text-anchor="end">x = y³−y</text>',
        f'<text x="{lbl_r[0]:.1f}" y="{lbl_r[1]:.1f}" font-size="8.2" font-weight="600" fill="#dc2626">x = 1−y⁴</text>',
        f'<text x="{(xl_p+xr_p)/2:.1f}" y="{y_top_p - 3:.1f}" font-size="7.8" font-weight="700" fill="#0369a1" text-anchor="middle">Δy (xขวา − xซ้าย)</text>',
        "</svg>",
    ]
    return "\n".join(parts)


def svg_s3_q9b_exam() -> str:
    """Compact exam diagram for Note P137: y = x^2 - x and y = x^3 - 4x^2 + 3x."""
    w, h = 185, 140
    xmin, xmax, ymin, ymax = -0.55, 4.55, -3.4, 13.8

    f_quad = lambda x: x**2 - x
    f_cub = lambda x: x**3 - 4 * x**2 + 3 * x

    quad_full = [(x, f_quad(x)) for x in _linspace(-0.45, 4.28, 60)]
    cub_full = [(x, f_cub(x)) for x in _linspace(-0.32, 4.22, 65)]
    reg1 = [(x, f_cub(x)) for x in _linspace(0, 1, 20)] + [(x, f_quad(x)) for x in _linspace(1, 0, 20)]
    reg2 = [(x, f_quad(x)) for x in _linspace(1, 4, 35)] + [(x, f_cub(x)) for x in _linspace(4, 1, 35)]

    lbl_q = _map(2.2, 8.8, xmin, xmax, ymin, ymax, w, h)
    lbl_c = _map(2.3, -3.4, xmin, xmax, ymin, ymax, w, h)
    lbl_a1 = _map(0.5, 2.2, xmin, xmax, ymin, ymax, w, h)
    lbl_a2 = _map(2.55, 1.5, xmin, xmax, ymin, ymax, w, h)

    parts = [
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">',
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>',
        f'<path d="{_poly_path(reg1, xmin, xmax, ymin, ymax, w, h)}" fill="#2dd4bf" fill-opacity="0.45" stroke="none"/>',
        f'<path d="{_poly_path(reg2, xmin, xmax, ymin, ymax, w, h)}" fill="#fb923c" fill-opacity="0.32" stroke="none"/>',
        _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(1, "1"), (3, "3"), (4, "4")]),
        f'<polyline points="{_polyline(quad_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.6"/>',
        f'<polyline points="{_polyline(cub_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#16a34a" stroke-width="1.6"/>',
        _dot_label(0, 0, "", 0, 0, xmin, xmax, ymin, ymax, w, h),
        _dot_label(1, 0, "", 0, 0, xmin, xmax, ymin, ymax, w, h),
        _dot_label(4, 12, "(4, 12)", -5, -3, xmin, xmax, ymin, ymax, w, h, "end"),
        f'<text x="{lbl_q[0]:.1f}" y="{lbl_q[1]:.1f}" font-size="7.8" font-weight="600" fill="#dc2626" text-anchor="end">y = x² − x</text>',
        f'<text x="{lbl_c[0]:.1f}" y="{lbl_c[1]:.1f}" font-size="7.6" font-weight="600" fill="#15803d" text-anchor="middle">y = x³ − 4x² + 3x</text>',
        f'<text x="{lbl_a1[0]:.1f}" y="{lbl_a1[1]:.1f}" font-size="8" font-weight="700" fill="#0f766e" text-anchor="middle">A₁</text>',
        f'<text x="{lbl_a2[0]:.1f}" y="{lbl_a2[1]:.1f}" font-size="8" font-weight="700" fill="#c2410c" text-anchor="middle">A₂</text>',
        "</svg>",
    ]
    return "\n".join(parts)


def svg_s3_q9b_solution() -> str:
    """Solution diagram for Note P137 showing vertical strips in A1 [0,1] and A2 [1,4]."""
    w, h = 255, 188
    xmin, xmax, ymin, ymax = -0.55, 4.55, -3.4, 13.8

    f_quad = lambda x: x**2 - x
    f_cub = lambda x: x**3 - 4 * x**2 + 3 * x

    quad_full = [(x, f_quad(x)) for x in _linspace(-0.45, 4.28, 60)]
    cub_full = [(x, f_cub(x)) for x in _linspace(-0.32, 4.22, 65)]
    reg1 = [(x, f_cub(x)) for x in _linspace(0, 1, 20)] + [(x, f_quad(x)) for x in _linspace(1, 0, 20)]
    reg2 = [(x, f_quad(x)) for x in _linspace(1, 4, 35)] + [(x, f_cub(x)) for x in _linspace(4, 1, 35)]

    s1x, s1_top = _map(0.5, f_cub(0.5), xmin, xmax, ymin, ymax, w, h)
    _, s1_bot = _map(0.5, f_quad(0.5), xmin, xmax, ymin, ymax, w, h)
    s2x, s2_top = _map(2.3, f_quad(2.3), xmin, xmax, ymin, ymax, w, h)
    _, s2_bot = _map(2.3, f_cub(2.3), xmin, xmax, ymin, ymax, w, h)

    lbl_q = _map(2.2, 8.8, xmin, xmax, ymin, ymax, w, h)
    lbl_c = _map(2.3, -3.4, xmin, xmax, ymin, ymax, w, h)

    parts = [
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" style="font-family: \'Leelawadee UI\', Tahoma, sans-serif;">',
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>',
        f'<text x="{w/2:.1f}" y="12" font-size="9" font-weight="700" fill="#1e293b" text-anchor="middle">แบ่ง 2 ช่วงตามแกน x: A₁ [0,1] และ A₂ [1,4]</text>',
        f'<path d="{_poly_path(reg1, xmin, xmax, ymin, ymax, w, h)}" fill="#2dd4bf" fill-opacity="0.45" stroke="none"/>',
        f'<path d="{_poly_path(reg2, xmin, xmax, ymin, ymax, w, h)}" fill="#fb923c" fill-opacity="0.32" stroke="none"/>',
        _axes_svg(xmin, xmax, ymin, ymax, w, h, xticks=[(1, "1"), (3, "3"), (4, "4")]),
        f'<rect x="{s1x-2.5:.1f}" y="{s1_top:.1f}" width="5" height="{s1_bot-s1_top:.1f}" fill="#0f766e" fill-opacity="0.65" stroke="#115e59" stroke-width="0.8"/>',
        f'<rect x="{s2x-3:.1f}" y="{s2_top:.1f}" width="6" height="{s2_bot-s2_top:.1f}" fill="#ea580c" fill-opacity="0.55" stroke="#c2410c" stroke-width="0.8"/>',
        f'<polyline points="{_polyline(quad_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#dc2626" stroke-width="1.6"/>',
        f'<polyline points="{_polyline(cub_full, xmin, xmax, ymin, ymax, w, h)}" fill="none" stroke="#16a34a" stroke-width="1.6"/>',
        _dot_label(0, 0, "(0,0)", -4, -5, xmin, xmax, ymin, ymax, w, h, "end"),
        _dot_label(1, 0, "(1,0)", 4, -5, xmin, xmax, ymin, ymax, w, h, "start"),
        _dot_label(4, 12, "(4, 12)", -5, -3, xmin, xmax, ymin, ymax, w, h, "end"),
        f'<text x="{lbl_q[0]:.1f}" y="{lbl_q[1]:.1f}" font-size="8" font-weight="600" fill="#dc2626" text-anchor="end">y = x² − x</text>',
        f'<text x="{lbl_c[0]:.1f}" y="{lbl_c[1]:.1f}" font-size="7.8" font-weight="600" fill="#15803d" text-anchor="middle">y = x³ − 4x² + 3x</text>',
        f'<text x="{s1x:.1f}" y="{s1_top - 4:.1f}" font-size="8" font-weight="700" fill="#0f766e" text-anchor="middle">A₁</text>',
        f'<text x="{s2x+10:.1f}" y="{(s2_top+s2_bot)/2:.1f}" font-size="8.5" font-weight="700" fill="#c2410c">A₂</text>',
        "</svg>",
    ]
    return "\n".join(parts)
