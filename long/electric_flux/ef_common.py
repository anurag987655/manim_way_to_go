"""Shared visual language for the Electric Flux lecture.

All nine scenes import this module.  Keeping the palette, typography and
geometry helpers in one place makes the lecture feel like one continuous
film while leaving every scene independently renderable.

Physics conventions used throughout:
  * The electric field E points away from positive charge and toward
    negative charge.
  * Electric flux is the flux of the electric flux density D:
        Psi = integral_S D . dS
  * D is a vector; Psi is a scalar.
  * The angle theta is always measured between D and the surface normal,
    never between D and the surface itself.
"""

from manim import *
import numpy as np

# ---------------------------------------------------------------------------
# Palette
# ---------------------------------------------------------------------------
config.background_color = "#F7EBE1"

BG = "#F7EBE1"                  # warm parchment
INK = "#181515"                 # near-black text
INK_MUTED = "#6B5D52"           # secondary text
INK_FAINT = "#9B8B7D"           # tertiary text / hairlines

RUST = "#B4552D"                # main accent
RUST_SOFT = "#D18462"           # lighter accent
POS = "#B4552D"                 # positive charge
NEG = "#43617A"                 # negative charge (muted slate blue)

FIELD = "#2F6F6A"               # electric field lines / E vectors
FIELD_DARK = "#204F4C"
D_COLOR = "#35657A"             # electric flux density D
D_SOFT = "#6D91A3"

SURFACE = "#6F947F"             # transparent surface fill
SURFACE_DARK = "#4E705D"        # surface outline
SURFACE_PALE = "#A9C0AF"

NORMAL = "#B9832F"              # surface-normal vectors
NORMAL_SOFT = "#D5AE6C"

DIELECTRIC = "#7E8F52"          # dielectric material
DIELECTRIC_PALE = "#D9DFC0"
DIPOLE = "#535C63"

PANEL = "#FCF4EA"
BORDER = "#DBC4B1"
RULE = "#D2B49E"

TEXT_FONT = "Inter"

# ---------------------------------------------------------------------------
# Small vector helpers
# ---------------------------------------------------------------------------
def v(x=0.0, y=0.0, z=0.0):
    return np.array([float(x), float(y), float(z)])


def unit(vec):
    vec = np.asarray(vec, dtype=float)
    n = np.linalg.norm(vec)
    return vec / n if n > 1e-12 else v(1, 0, 0)


def rot2(vec, angle):
    """Rotate a 2-D vector (z = 0) counter-clockwise by angle."""
    c, s = np.cos(angle), np.sin(angle)
    x, y = vec[0], vec[1]
    return v(c * x - s * y, s * x + c * y)


def radial_dir(angle):
    return v(np.cos(angle), np.sin(angle), 0)


# ---------------------------------------------------------------------------
# Typography
# ---------------------------------------------------------------------------
def txt(text, size=30, color=INK, weight="NORMAL", **kwargs):
    return Text(
        text,
        font=TEXT_FONT,
        font_size=size,
        color=color,
        weight=weight,
        **kwargs,
    )


def math(tex, size=40, color=INK, **kwargs):
    return MathTex(tex, font_size=size, color=color, **kwargs)


def header(kicker, title, title_size=31):
    """Centered, quiet lecture header used by every scene."""
    kicker_m = txt(kicker.upper(), 16, RUST, "MEDIUM")
    title_m = txt(title, title_size, INK, "MEDIUM")
    rule = Line(LEFT * 0.9, RIGHT * 0.9, color=RULE, stroke_width=1.4)
    group = VGroup(kicker_m, title_m, rule).arrange(DOWN, buff=0.11)
    group.move_to(UP * 3.30)
    return group


def caption(text, size=22, color=INK_MUTED, weight="NORMAL"):
    return txt(text, size, color, weight)


def formula_card(expr, size=40, color=INK, cap=None, cap_size=22):
    """A formula on a warm card, optionally with a small caption."""
    formula = math(expr, size, color)
    content = formula
    if cap:
        cap_m = caption(cap, cap_size)
        cap_m.next_to(formula, DOWN, buff=0.12)
        content = VGroup(formula, cap_m)

    width = max(content.width + 0.72, 2.1)
    height = content.height + 0.48
    card = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.11,
        fill_color=PANEL,
        fill_opacity=1.0,
        stroke_color=BORDER,
        stroke_width=1.4,
    )
    card.move_to(content)
    return VGroup(card, content)


def info_card(
    symbol_tex,
    title,
    subtitle,
    symbol_color=INK,
    symbol_size=54,
    width=3.15,
    height=1.72,
):
    """A compact symbol + name + one-line descriptor card."""
    symbol = math(symbol_tex, symbol_size, symbol_color)
    title_m = txt(title, 23, INK, "MEDIUM")
    subtitle_m = txt(subtitle, 18, INK_MUTED)
    text = VGroup(title_m, subtitle_m).arrange(
        DOWN, aligned_edge=LEFT, buff=0.07
    )
    content = VGroup(symbol, text).arrange(RIGHT, buff=0.32)
    card = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.11,
        fill_color=PANEL,
        fill_opacity=1.0,
        stroke_color=BORDER,
        stroke_width=1.3,
    ).move_to(content)
    return VGroup(card, content)


def question_text(lines, size=27, width=10.6, color=INK):
    """A question block with a restrained rust rule, kept off the artwork."""
    if isinstance(lines, str):
        lines = [lines]
    body = VGroup(
        *[
            txt(line, size, color, "NORMAL")
            for line in lines
        ]
    ).arrange(DOWN, aligned_edge=LEFT, buff=0.10)
    if body.width > width:
        body.scale_to_fit_width(width)
    rule = Line(ORIGIN, DOWN * body.height, color=RUST, stroke_width=3)
    rule.next_to(body, LEFT, buff=0.24)
    rule.align_to(body, UP)
    return VGroup(rule, body)


def small_note(text, size=18, color=INK_MUTED):
    return txt(text, size, color, "NORMAL")


# ---------------------------------------------------------------------------
# Charges and field arrows
# ---------------------------------------------------------------------------
def make_charge(radius=0.34, sign=1, color=None, symbol_size=None, label=None):
    """A filled point-charge marker with a centered + or - sign."""
    charge_color = color if color is not None else (POS if sign > 0 else NEG)
    disk = Circle(
        radius=radius,
        fill_color=charge_color,
        fill_opacity=1.0,
        stroke_color=charge_color,
        stroke_width=2,
    )
    symbol_size = symbol_size if symbol_size is not None else int(radius * 105)
    symbol = Text(
        "+" if sign > 0 else "−",
        font=TEXT_FONT,
        font_size=symbol_size,
        color="#FFF9F0",
        weight="MEDIUM",
    )
    symbol.move_to(disk.get_center())
    group = VGroup(disk, symbol)
    if label:
        label_m = math(label, 30, charge_color)
        label_m.next_to(disk, DOWN, buff=0.16)
        group.add(label_m)
    return group


def field_arrow(
    start,
    end,
    color=FIELD,
    stroke_width=2.8,
    tip_length=0.16,
    opacity=1.0,
):
    """A clean 2-D vector arrow with a controlled arrowhead."""
    start = np.asarray(start, dtype=float)
    end = np.asarray(end, dtype=float)
    length = np.linalg.norm(end - start)
    if length < 1e-4:
        dot = Dot(start, radius=0.04, color=color)
        dot.set_opacity(opacity)
        return dot
    arrow = Arrow(
        start=start,
        end=end,
        buff=0,
        color=color,
        stroke_width=stroke_width,
        tip_length=min(tip_length, 0.36 * length),
        max_tip_length_to_length_ratio=0.30,
        max_stroke_width_to_length_ratio=8.0,
    )
    arrow.set_opacity(opacity)
    return arrow


def field_line(start, end, color=FIELD, stroke_width=2.4, opacity=1.0):
    return field_arrow(start, end, color, stroke_width, 0.17, opacity)


def radial_field(
    center,
    r_start,
    r_end,
    n=8,
    sign=1,
    start_angle=0.0,
    color=FIELD,
    stroke_width=2.6,
    opacity=1.0,
):
    """Evenly spaced radial field arrows around a point charge.

    Positive sign: arrows point outward.  Negative sign: arrows point
    inward, with their tips terminating near the charge.
    """
    group = VGroup()
    for k in range(n):
        angle = start_angle + TAU * k / n
        d = radial_dir(angle)
        inner = np.asarray(center) + d * r_start
        outer = np.asarray(center) + d * r_end
        if sign > 0:
            arrow = field_arrow(inner, outer, color, stroke_width, 0.17, opacity)
        else:
            arrow = field_arrow(outer, inner, color, stroke_width, 0.17, opacity)
        group.add(arrow)
    return group


def uniform_field(
    y_values,
    x_start,
    x_end,
    color=FIELD,
    stroke_width=2.5,
    tip_length=0.17,
    opacity=1.0,
):
    """A set of horizontal field lines at the given y coordinates."""
    group = VGroup()
    for y in y_values:
        group.add(
            field_arrow(
                v(x_start, y),
                v(x_end, y),
                color,
                stroke_width,
                tip_length,
                opacity,
            )
        )
    return group


# ---------------------------------------------------------------------------
# Surfaces, patches and normals
# ---------------------------------------------------------------------------
def parallelogram(center, u, w, **kwargs):
    """A flat parallelogram defined by two edge vectors u and w."""
    center = np.asarray(center, dtype=float)
    u = np.asarray(u, dtype=float)
    w = np.asarray(w, dtype=float)
    pts = [
        center - u / 2 - w / 2,
        center + u / 2 - w / 2,
        center + u / 2 + w / 2,
        center - u / 2 + w / 2,
    ]
    return Polygon(*pts, **kwargs)


def make_plane(
    center,
    u,
    w,
    fill_color=SURFACE,
    fill_opacity=0.14,
    stroke_color=SURFACE_DARK,
    stroke_width=2.2,
    **kwargs,
):
    return parallelogram(
        center,
        u,
        w,
        fill_color=fill_color,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_width=stroke_width,
        **kwargs,
    )


def make_sheet(center, height=3.2, width=0.62, angle=0.0, fill_opacity=0.18):
    """A rectangular surface shown edge-on, with its long axis vertical.

    Rotating this sheet by theta moves its normal from RIGHT to UP, so the
    angle between a rightward D field and the normal is exactly theta.
    """
    rect = Rectangle(
        width=width,
        height=height,
        fill_color=SURFACE,
        fill_opacity=fill_opacity,
        stroke_color=SURFACE_DARK,
        stroke_width=2.4,
    )
    rect.move_to(center)
    rect.rotate(angle, about_point=center)
    return rect


def make_surface_grid(center, u, w, nu=4, nv=3, patch_fill=SURFACE):
    """A subdivided plane whose patches can be highlighted one by one."""
    base = make_plane(
        center,
        u,
        w,
        fill_color=SURFACE,
        fill_opacity=0.08,
        stroke_color=SURFACE_DARK,
        stroke_width=2.0,
    )
    patches = VGroup()
    for i in range(nu):
        for j in range(nv):
            c = (
                np.asarray(center, dtype=float)
                + (((i + 0.5) / nu) - 0.5) * np.asarray(u)
                + (((j + 0.5) / nv) - 0.5) * np.asarray(w)
            )
            patch = parallelogram(
                c,
                np.asarray(u) / nu * 0.92,
                np.asarray(w) / nv * 0.92,
                fill_color=patch_fill,
                fill_opacity=0.0,
                stroke_color=SURFACE_DARK,
                stroke_width=1.0,
            )
            patches.add(patch)
    return VGroup(base, patches), patches


def normal_arrow(
    origin,
    direction=UP,
    length=1.35,
    color=NORMAL,
    label=r"\hat{a}_N",
    label_size=30,
    show_label=True,
    stroke_width=3.2,
):
    origin = np.asarray(origin, dtype=float)
    d = unit(direction)
    arrow = field_arrow(origin, origin + d * length, color, stroke_width, 0.18)
    group = VGroup(arrow)
    if show_label:
        label_m = math(label, label_size, color)
        label_m.move_to(origin + d * (length + 0.28))
        group.add(label_m)
    return group


def angle_mark(
    vertex,
    first_dir,
    second_dir,
    radius=0.72,
    color=RUST,
    label=r"\theta",
    label_size=30,
    stroke_width=2.4,
):
    """A small arc from first_dir to second_dir, with a theta label."""
    vertex = np.asarray(vertex, dtype=float)
    a = unit(np.asarray(first_dir, dtype=float)[:3])
    b = unit(np.asarray(second_dir, dtype=float)[:3])
    a0 = np.arctan2(a[1], a[0])
    a1 = np.arctan2(b[1], b[0])
    delta = (a1 - a0) % TAU
    if delta > PI:
        delta -= TAU
    arc = Arc(
        radius=radius,
        start_angle=a0,
        angle=delta,
        arc_center=vertex,
        color=color,
        stroke_width=stroke_width,
    )
    mid = a0 + delta / 2
    label_m = math(label, label_size, color)
    label_m.move_to(vertex + radius * 1.22 * radial_dir(mid))
    return VGroup(arc, label_m)


def surface_normal_tick(center, direction, color=NORMAL, size=0.18):
    """A short outward normal tick, used on a closed surface."""
    d = unit(direction)
    start = np.asarray(center, dtype=float) + d * 0.02
    end = np.asarray(center, dtype=float) + d * size
    return field_arrow(start, end, color, 2.2, 0.10)


# ---------------------------------------------------------------------------
# Dielectric material and dipoles
# ---------------------------------------------------------------------------
def make_dielectric_slab(width=5.0, height=2.6, center=ORIGIN):
    slab = Rectangle(
        width=width,
        height=height,
        fill_color=DIELECTRIC,
        fill_opacity=0.12,
        stroke_color=DIELECTRIC,
        stroke_width=2.2,
    )
    slab.move_to(center)
    return slab


def make_dipole(center, angle=0.0, length=0.48, radius=0.07):
    """A small + / - pair used only to suggest polarisation."""
    a = radial_dir(angle)
    c = np.asarray(center, dtype=float)
    p_neg = c - a * length / 2
    p_pos = c + a * length / 2
    line = Line(p_neg, p_pos, color=DIPOLE, stroke_width=1.8)
    neg = Circle(
        radius=radius,
        fill_color=NEG,
        fill_opacity=1.0,
        stroke_color=NEG,
        stroke_width=0,
    )
    neg.move_to(p_neg)
    pos = Circle(
        radius=radius,
        fill_color=POS,
        fill_opacity=1.0,
        stroke_color=POS,
        stroke_width=0,
    )
    pos.move_to(p_pos)
    return VGroup(line, neg, pos)


def make_sphere(center=ORIGIN, radius=2.0, fill_opacity=0.075):
    return Circle(
        radius=radius,
        fill_color=SURFACE,
        fill_opacity=fill_opacity,
        stroke_color=SURFACE_DARK,
        stroke_width=2.4,
    ).move_to(center)


def make_cube(center=ORIGIN, size=3.2, fill_opacity=0.045):
    """A simple 2-D isometric cube centred on ``center``.

    The front square is shifted down-left by half the depth offset so the
    drawing's overall bounding box is centred on the requested point.
    """
    c = np.asarray(center, dtype=float)
    s = size / 2
    off = v(0.42 * size, 0.42 * size, 0)
    front_c = c - off / 2
    front = [
        front_c + v(-s, -s, 0),
        front_c + v(s, -s, 0),
        front_c + v(s, s, 0),
        front_c + v(-s, s, 0),
    ]
    back = [p + off for p in front]
    # Only draw the visible back edges to keep the drawing calm.
    edges = VGroup(
        Line(front[0], front[1], color=SURFACE_DARK, stroke_width=2.2),
        Line(front[1], front[2], color=SURFACE_DARK, stroke_width=2.2),
        Line(front[2], front[3], color=SURFACE_DARK, stroke_width=2.2),
        Line(front[3], front[0], color=SURFACE_DARK, stroke_width=2.2),
        Line(back[0], back[1], color=SURFACE_DARK, stroke_width=1.7),
        Line(back[1], back[2], color=SURFACE_DARK, stroke_width=1.7),
        Line(back[2], back[3], color=SURFACE_DARK, stroke_width=1.7),
        Line(back[3], back[0], color=SURFACE_DARK, stroke_width=1.7),
        Line(front[0], back[0], color=SURFACE_DARK, stroke_width=1.7),
        Line(front[1], back[1], color=SURFACE_DARK, stroke_width=1.7),
        Line(front[2], back[2], color=SURFACE_DARK, stroke_width=1.7),
        Line(front[3], back[3], color=SURFACE_DARK, stroke_width=1.7),
    )
    face = Polygon(
        *front,
        fill_color=SURFACE,
        fill_opacity=fill_opacity,
        stroke_width=0,
    )
    return VGroup(face, edges)


# ---------------------------------------------------------------------------
# Small animation conveniences
# ---------------------------------------------------------------------------
def grow_arrow(arrow, run_time=0.7):
    """Grow a field arrow from its tail without flashing the whole object."""
    return GrowFromPoint(arrow, arrow.get_start(), run_time=run_time)


def indicate_quiet(mobject, color=RUST_SOFT):
    return Indicate(mobject, color=color, scale_factor=1.06)
