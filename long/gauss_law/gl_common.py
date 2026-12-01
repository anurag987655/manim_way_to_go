"""Shared visual language for the Gauss's Law lecture (Lecture 3).

Every scene imports this module.  It reuses the palette, typography and
2-D components of the Electric Flux lecture (``../electric_flux``) and adds
the 3-D vocabulary needed for Gaussian surfaces.

Physics conventions used throughout
------------------------------------
* E points away from positive charge and toward negative charge.
* In free space D = eps0 E, so D is parallel to E.
* dS on a closed surface is always the *outward* normal.
* Outward flux is positive, inward flux is negative.
* The law is written  ∮_S D · dS = Q_enclosed, so no eps0 appears on the
  right-hand side.

Render
------
    manim -qh --disable_caching 01_recall_field_and_d.py RecallFieldAndFluxDensity

Pauses are multiplied by ``GL_PAUSE_SCALE`` (environment variable) so the
lecturer can stretch every hold after recording narration without retiming
the animations.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import numpy as np
from manim import *

# ---------------------------------------------------------------------------
# Import the Lecture 2 visual language read-only
# ---------------------------------------------------------------------------
_HERE = Path(__file__).resolve().parent
_EF_DIR = _HERE.parent / "electric_flux"
if str(_EF_DIR) not in sys.path:
    sys.path.insert(0, str(_EF_DIR))

import ef_common as _ef  # noqa: E402
from ef_common import *  # noqa: E402,F401,F403

# ---------------------------------------------------------------------------
# Palette — Lecture 2 continuity, with a violet D
# ---------------------------------------------------------------------------
BG = "#F7EBE1"
INK = "#181515"
INK_MUTED = "#6B5D52"
INK_FAINT = "#9B8B7D"

RUST = "#B4552D"
RUST_SOFT = "#D18462"
POS = "#B4552D"
NEG = "#43617A"

FIELD = "#1F7A6B"                # E vectors (teal)
FIELD_DARK = "#14574B"
D_COLOR = "#6A4C93"              # D vectors (violet)
D_SOFT = "#A48BC4"

SURFACE = "#6F947F"              # transparent Gaussian surface
SURFACE_DARK = "#4E705D"
SURFACE_PALE = "#A9C0AF"

NORMAL = "#B9832F"               # outward normals / dS (ochre)
NORMAL_SOFT = "#D5AE6C"
PATCH = "#D9A441"                # surface patches (gold)

PANEL = "#FCF4EA"
BORDER = "#DBC4B1"
RULE = "#D2B49E"

TEXT_FONT = "Inter"

# ---------------------------------------------------------------------------
# Camera, timing and layout
# ---------------------------------------------------------------------------
CAM_MAIN = dict(
    phi=70 * DEGREES,
    theta=-40 * DEGREES,
    zoom=0.90,
    focal_distance=26.0,
    frame_center=ORIGIN,
)
CAM_FLAT = dict(phi=0, theta=-90 * DEGREES, zoom=1.0)
CAM_WIDE = dict(phi=72 * DEGREES, theta=-42 * DEGREES, zoom=0.84,
                focal_distance=26.0, frame_center=ORIGIN)

try:
    PAUSE_SCALE = max(0.0, float(os.environ.get("GL_PAUSE_SCALE", "1.0")))
except ValueError:
    PAUSE_SCALE = 1.0

HEADER_Y = 3.30
CAPTION_Y = -3.30
QUESTION_Y = -3.18


# ---------------------------------------------------------------------------
# Screen-space placement of 3-D labels
# ---------------------------------------------------------------------------
def screen_axes(phi, theta):
    """World-space unit vectors that project to screen +x, +y and depth."""
    right = np.array([-np.sin(theta), np.cos(theta), 0.0])
    up = np.array([
        -np.cos(phi) * np.cos(theta),
        -np.cos(phi) * np.sin(theta),
        np.sin(phi),
    ])
    view = np.array([
        np.sin(phi) * np.cos(theta),
        np.sin(phi) * np.sin(theta),
        np.cos(phi),
    ])
    return right, up, view


def screen_offset(right=0.0, up=0.0, phi=0.0, theta=0.0, zoom=1.0):
    """World-space offset whose projection is (right, up) frame units."""
    r, u, _ = screen_axes(phi, theta)
    return (right * r + up * u) / max(zoom, 1e-6)


# ---------------------------------------------------------------------------
# Small vector helpers
# ---------------------------------------------------------------------------
def dir_uv(u, v):
    """Unit direction for the (u, v) parameterisation of a closed surface."""
    cv = np.cos(v)
    return np.array([cv * np.cos(u), cv * np.sin(u), np.sin(v)])


def fibonacci_directions(n):
    """Evenly distributed unit directions (no pole clustering)."""
    ga = PI * (3.0 - np.sqrt(5.0))
    out = []
    for i in range(n):
        z = 1.0 - 2.0 * (i + 0.5) / n
        r = np.sqrt(max(0.0, 1.0 - z * z))
        th = ga * i
        out.append(np.array([r * np.cos(th), r * np.sin(th), z]))
    return out


def tangent_basis(d):
    """Two unit tangents orthogonal to ``d``."""
    d = unit(np.asarray(d, dtype=float))
    ref = Z_AXIS if abs(float(np.dot(d, Z_AXIS))) < 0.9 else X_AXIS
    e1 = unit(np.cross(ref, d))
    e2 = unit(np.cross(d, e1))
    return e1, e2


def arc3d(center, d1, d2, radius=0.5, color=RUST, stroke_width=2.4, n=40):
    """An arc lying in the plane spanned by d1 and d2 (smooth 3-D curve)."""
    a = unit(np.asarray(d1, dtype=float))
    b = np.asarray(d2, dtype=float) - a * float(np.dot(a, d2))
    if np.linalg.norm(b) < 1e-8:
        return VMobject()
    b = unit(b)
    ang = float(np.arccos(np.clip(np.dot(a, b), -1.0, 1.0)))
    pts = [
        np.asarray(center, dtype=float)
        + radius * (np.cos(t) * a + np.sin(t) * b)
        for t in np.linspace(0.0, ang, n)
    ]
    m = VMobject(color=color, stroke_width=stroke_width)
    m.set_points_smoothly(pts)
    return m


def arc_mid_dir(d1, d2):
    a = unit(np.asarray(d1, dtype=float))
    b = np.asarray(d2, dtype=float) - a * float(np.dot(a, d2))
    if np.linalg.norm(b) < 1e-8:
        return a
    b = unit(b)
    ang = float(np.arccos(np.clip(np.dot(a, b), -1.0, 1.0)))
    return unit(np.cos(ang / 2) * a + np.sin(ang / 2) * b)


# ---------------------------------------------------------------------------
# 3-D arrow: low-poly shaft + cone (adapted from long/ElectricField.py)
# ---------------------------------------------------------------------------
def arrow3d(
    start,
    direction,
    length,
    color=D_COLOR,
    thickness=0.012,
    tip_height=0.17,
    tip_radius=0.060,
    opacity=1.0,
    shaft_resolution=(2, 8),
    head_resolution=(1, 12),
):
    """A lightweight 3-D arrow.  Keeps ``arrow_tail``/``arrow_direction``.

    ``shaft_resolution`` / ``head_resolution`` are optional so the field
    visualisation can ask for rounder geometry without changing any of the
    existing callers.  ``Line3D.thickness`` is a *radius*, not a diameter.
    """
    d = unit(direction)
    if np.linalg.norm(d) < 1e-9:
        d = RIGHT
    length = max(float(length), 0.001)
    th = min(float(tip_height), max(0.004, 0.45 * length))
    tr = min(float(tip_radius), max(0.002, 0.30 * length))

    start = np.asarray(start, dtype=float)
    end = start + d * length

    shaft = Line3D(
        start,
        end - d * th,
        thickness=thickness,
        color=color,
        resolution=shaft_resolution,
    )
    cone = Cone(
        base_radius=tr,
        height=th,
        direction=d,
        resolution=head_resolution,
        fill_color=color,
        fill_opacity=1.0,
        checkerboard_colors=False,
    )
    cone.shift(end)
    cone.set_stroke(width=0)

    arrow = VGroup(shaft, cone)
    arrow.arrow_direction = d
    arrow.arrow_tail = start
    arrow.arrow_length = length
    arrow.set_opacity(opacity)
    return arrow


def inverse_square_length(distance, ref_distance, ref_length,
                          min_length=0.25):
    """Visual arrow length at ``distance`` for a 1/r² field.

    ``ref_length`` is the length drawn at ``ref_distance``.  ``min_length``
    keeps distant arrows visible instead of shrinking them to nothing.
    """
    r = max(float(distance), 1e-6)
    return max(
        float(ref_length) * (float(ref_distance) / r) ** 2,
        float(min_length),
    )


def radial_arrows(
    center,
    directions,
    tail_radius,
    length,
    color=D_COLOR,
    sign=1,
    thickness=0.012,
    tip_height=0.17,
    tip_radius=0.060,
    opacity=1.0,
    radii=None,
    min_length=None,
):
    """Radial arrows at the given directions around ``center``.

    By default every arrow has the same ``length`` and starts at
    ``tail_radius``.  Pass ``radii`` (one distance per direction) to show
    how the field magnitude falls with distance: arrow i starts at
    ``radii[i]`` and its length follows ``1 / r²``, normalised so that an
    arrow at ``tail_radius`` has length ``length``.  ``min_length`` stops
    far arrows from disappearing.
    """
    group = VGroup()
    for i, d in enumerate(directions):
        d = unit(np.asarray(d, dtype=float))
        r = tail_radius if radii is None else float(radii[i])
        tail = np.asarray(center, dtype=float) + d * r
        arrow_length = (
            length if radii is None
            else inverse_square_length(
                r, tail_radius, length,
                min_length if min_length is not None else 0.25,
            )
        )
        group.add(
            arrow3d(
                tail,
                d if sign > 0 else -d,
                arrow_length,
                color=color,
                thickness=thickness,
                tip_height=tip_height,
                tip_radius=tip_radius,
                opacity=opacity,
            )
        )
    return group


# ---------------------------------------------------------------------------
# Point-charge field visualisation (used by Scene 1)
#
# The helpers above are kept for the other scenes.  These add the three
# things a point-charge picture needs: a genuine 3-D sampling volume, an
# honest 1/r² length profile, and continuous radial field lines.  Everything
# is built from Line3D / Cone so ThreeDCamera depth-sorts it correctly.
# ---------------------------------------------------------------------------
def depth_opacity(direction, view_dir, min_opacity=0.45, max_opacity=1.0):
    """Brighter towards the camera: a cheap but effective depth cue."""
    if view_dir is None:
        return float(max_opacity)
    depth = float(np.dot(unit(direction), unit(view_dir)))
    return float(min_opacity + (max_opacity - min_opacity) * 0.5 * (depth + 1.0))


def field_length(r, r_inner, r_outer, length_inner, length_outer):
    """Display length that is *affine* in the true magnitude E ∝ 1/r².

    ``length_inner`` is drawn at ``r_inner``.  At ``r_outer`` (and beyond)
    the length floors at ``length_outer`` so distant vectors stay visible.
    Mapping E linearly keeps the ordering and relative spacing of the true
    magnitudes intact while making the whole range readable on screen.
    """
    r = max(float(r), 1e-6)
    e = (float(r_inner) / r) ** 2
    e_out = (float(r_inner) / float(r_outer)) ** 2
    t = (e - e_out) / (1.0 - e_out)
    t = float(np.clip(t, 0.0, 1.0))
    return float(length_outer + (length_inner - length_outer) * t)


def shell_directions(count, spin=0.0):
    """Evenly spread directions on one shell, optionally spun about z."""
    dirs = fibonacci_directions(count)
    if spin:
        c, s = np.cos(spin), np.sin(spin)
        dirs = [
            np.array([c * d[0] - s * d[1], s * d[0] + c * d[1], d[2]])
            for d in dirs
        ]
    return dirs


def progressive_directions(count, spin=0.0):
    """Low-discrepancy directions whose prefixes stay well spread.

    Unlike ``fibonacci_directions(n)``, the first ``k`` directions do not
    depend on the final count.  That makes them suitable for probes that
    are revealed gradually as a surface grows.
    """
    inv_phi = (np.sqrt(5.0) - 1.0) / 2.0
    golden = 2.0 * PI * inv_phi
    out = []
    for i in range(count):
        z = 1.0 - 2.0 * (((i + 0.5) * inv_phi) % 1.0)
        rad = np.sqrt(max(0.0, 1.0 - z * z))
        th = golden * i + spin
        out.append(np.array([rad * np.cos(th), rad * np.sin(th), z]))
    return out


def radial_field_vectors(
    center=ORIGIN,
    shells=((0.85, 12), (1.40, 18), (2.00, 24)),
    color=FIELD,
    view_dir=None,
    length_inner=0.60,
    length_outer=0.12,
    thickness=0.020,
    tip_height=0.17,
    tip_radius=0.075,
    min_opacity=0.45,
    color_far=None,
):
    """Sample E throughout a 3-D volume with nested Fibonacci shells.

    Arrows are *centred* on their sample points: a long arrow at small r
    therefore never runs through the shells outside it.  Their lengths are
    a linear image of 1/r², so near vectors are visibly longer than far
    ones without the far vectors disappearing.

    ``color_far`` is optional: when given, shell colours ramp from ``color``
    at the inner shell toward ``color_far`` at the outer shell.  Length is
    still the primary magnitude cue; this is only a subtle secondary tint.
    """
    center = np.asarray(center, dtype=float)
    r_inner, r_outer = shells[0][0], shells[-1][0]
    if color_far is not None:
        c_near = ManimColor(color).to_rgb()
        c_far = ManimColor(color_far).to_rgb()
    group = VGroup()
    golden = PI * (3.0 - np.sqrt(5.0))
    for j, (radius, count) in enumerate(shells):
        if color_far is not None:
            t = float(np.clip((radius - r_inner) / (r_outer - r_inner), 0.0, 1.0))
            rgb = interpolate(c_near, c_far, t)
            shell_color = ManimColor([float(x) for x in rgb]).to_hex()
        else:
            shell_color = color
        for d in shell_directions(count, spin=j * golden / 3.0):
            length = field_length(
                radius, r_inner, r_outer, length_inner, length_outer
            )
            point = center + radius * d
            arr = arrow3d(
                point - d * length / 2.0,
                d,
                length,
                color=shell_color,
                thickness=thickness,
                tip_height=tip_height,
                tip_radius=tip_radius,
                opacity=depth_opacity(d, view_dir, min_opacity),
                shaft_resolution=(6, 8),
                head_resolution=(4, 14),
            )
            arr.sample_direction = d
            group.add(arr)
    return group


def field_line3d(
    direction,
    inner_radius=0.38,
    outer_radius=2.35,
    center=ORIGIN,
    color=FIELD,
    thickness=0.013,
    opacity=0.55,
    head_height=0.11,
    head_radius=0.042,
):
    """One smooth, depth-sortable radial field line with an arrow head."""
    d = unit(direction)
    c = np.asarray(center, dtype=float)
    start = c + d * inner_radius
    end = c + d * outer_radius

    shaft = Line3D(
        start, end - d * head_height,
        thickness=thickness, color=color, resolution=(6, 12),
    )
    head = Cone(
        base_radius=head_radius,
        height=head_height,
        direction=d,
        resolution=(4, 14),
        fill_color=color,
        fill_opacity=1.0,
        checkerboard_colors=False,
    )
    head.shift(end)
    head.set_stroke(width=0)

    line = VGroup(shaft, head)
    line.set_opacity(opacity)
    line.arrow_direction = d
    line.arrow_tail = start
    line.line_start = start
    line.line_end = end
    return line


def radial_field_lines(
    directions=None,
    inner_radius=0.38,
    outer_radius=2.35,
    center=ORIGIN,
    color=FIELD,
    view_dir=None,
    min_opacity=0.28,
    max_opacity=0.62,
    **kwargs,
):
    """Continuous radial field lines distributed over the whole sphere."""
    if directions is None:
        directions = shell_directions(14, spin=0.35)
    group = VGroup()
    for d in directions:
        d = unit(d)
        line = field_line3d(
            d, inner_radius, outer_radius, center=center, color=color,
            opacity=depth_opacity(d, view_dir, min_opacity, max_opacity),
            **kwargs,
        )
        line.sample_direction = d
        group.add(line)
    return group


def dot3d(point, color=D_COLOR, radius=0.055):
    return Dot3D(
        point=np.asarray(point, dtype=float),
        radius=radius,
        color=color,
        resolution=(8, 8),
    )


def point_labels_3d(pairs, size=30, color=INK):
    """Billboard labels placed at 3-D points.  Returns (labels, positions)."""
    labels = VGroup()
    for tex, pos in pairs:
        m = math(tex, size, color)
        m.move_to(np.asarray(pos, dtype=float))
        labels.add(m)
    return labels


# ---------------------------------------------------------------------------
# Charges
# ---------------------------------------------------------------------------
def charge_symbol(sign, size=34, color="#FFF9F0"):
    return Text(
        "+" if sign > 0 else "−",
        font=TEXT_FONT,
        font_size=size,
        color=color,
        weight="BOLD",
    )


class Charge3D(VGroup):
    """A shaded 3-D charge sphere with a camera-facing + or - sign."""

    def __init__(self, sign=1, radius=0.34, position=ORIGIN, color=None,
                 symbol_size=None, resolution=(16, 16)):
        super().__init__()
        self.sign = sign
        self.radius = radius
        base = color if color is not None else (POS if sign > 0 else NEG)
        self.sphere = Sphere(
            radius=radius,
            resolution=resolution,
            fill_color=base,
            fill_opacity=1.0,
            checkerboard_colors=False,
        )
        self.sphere.set_stroke(width=0)
        self.sphere.move_to(position)
        self.symbol = charge_symbol(
            sign,
            symbol_size if symbol_size is not None else int(radius * 108),
        )
        self.symbol.move_to(position)
        self.symbol.set_z_index(12)
        self.add(self.sphere, self.symbol)

    def halo(self, opacity=0.22, scale=1.65):
        h = Sphere(
            radius=self.radius * scale,
            resolution=(12, 12),
            fill_color=POS if self.sign > 0 else NEG,
            fill_opacity=opacity,
            checkerboard_colors=False,
        )
        h.set_stroke(width=0)
        h.move_to(self.sphere.get_center())
        return h


# ---------------------------------------------------------------------------
# Closed radial surfaces
# ---------------------------------------------------------------------------
class RadialShape:
    """A closed star-shaped surface described by R(direction)."""

    def __init__(self, radius_fn, center=ORIGIN):
        self.radius_fn = radius_fn
        self.center = np.asarray(center, dtype=float)

    def radius(self, direction):
        return float(self.radius_fn(unit(np.asarray(direction, dtype=float))))

    def point(self, direction):
        d = unit(np.asarray(direction, dtype=float))
        return self.center + self.radius(d) * d

    def normal(self, direction, eps=2e-3):
        """Numeric outward normal (robust for cube / blob / morph shapes)."""
        d = unit(np.asarray(direction, dtype=float))
        e1, e2 = tangent_basis(d)
        p0 = self.point(d)
        p1 = self.point(unit(d + eps * e1))
        p2 = self.point(unit(d + eps * e2))
        n = np.cross(p1 - p0, p2 - p0)
        if np.linalg.norm(n) < 1e-12:
            n = d
        n = unit(n)
        if float(np.dot(n, p0 - self.center)) < 0:
            n = -n
        return n

    def sphere_surface(self, **kwargs):
        return surface_mobject(self, **kwargs)


def sphere_shape(radius=2.0, center=ORIGIN):
    return RadialShape(lambda d: radius, center=center)


def cube_shape(half=2.0, center=ORIGIN):
    def r(d):
        m = max(abs(d[0]), abs(d[1]), abs(d[2]))
        return half / max(m, 1e-9)

    return RadialShape(r, center=center)


def blob_shape(radius=2.2, center=ORIGIN):
    """A genuinely closed, smooth irregular surface (poles stay single points)."""
    def r(d):
        u = float(np.arctan2(d[1], d[0]))
        v = float(np.arcsin(np.clip(d[2], -1.0, 1.0)))
        cv = np.cos(v)
        return radius * (
            1.0
            + 0.17 * cv ** 3 * np.cos(3 * u + 0.55)
            + 0.11 * cv ** 2 * np.sin(2 * u - 0.30)
            + 0.10 * np.sin(v)
        )

    return RadialShape(r, center=center)


def surface_mobject(
    shape,
    resolution=(32, 16),
    fill_opacity=0.055,
    stroke_opacity=0.42,
    stroke_width=0.8,
    fill_color=SURFACE,
    stroke_color=SURFACE_DARK,
):
    """A transparent closed surface, drawn as a faint fill + sparse mesh."""
    center = shape.center

    def f(u, v):
        d = dir_uv(u, v)
        return center + shape.radius(d) * d

    s = Surface(
        f,
        u_range=(0, TAU),
        v_range=(-PI / 2, PI / 2),
        resolution=resolution,
        fill_color=fill_color,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_width=stroke_width,
        checkerboard_colors=False,
    )
    s.set_stroke(opacity=stroke_opacity)
    s.shape = shape
    return s


def silhouette_rings(shape, n_lat=3, n_lon=3, color=SURFACE_DARK,
                     stroke_width=1.2, opacity=0.55, n=72):
    """A few structural rings that read as 3-D even without a dense mesh."""
    rings = VGroup()
    for v in np.linspace(-PI / 3, PI / 3, n_lat):
        pts = [
            np.asarray(shape.point(dir_uv(u, v)), dtype=float)
            for u in np.linspace(0, TAU, n)
        ]
        m = VMobject(color=color, stroke_width=stroke_width)
        m.set_points_smoothly(pts)
        m.set_stroke(opacity=opacity)
        rings.add(m)
    for u in np.linspace(0, PI, n_lon):
        pts = [
            np.asarray(shape.point(dir_uv(u, v)), dtype=float)
            for v in np.linspace(-PI / 2, PI / 2, n // 2)
        ]
        m = VMobject(color=color, stroke_width=stroke_width)
        m.set_points_smoothly(pts)
        m.set_stroke(opacity=opacity)
        rings.add(m)
    return rings


# ---------------------------------------------------------------------------
# Patches, normals, crossing markers
# ---------------------------------------------------------------------------
def patch_quad(shape, direction, half_u=0.42, half_v=0.42,
               fill_color=PATCH, fill_opacity=0.32, stroke_color=NORMAL,
               stroke_width=1.4):
    p = shape.point(direction)
    n = shape.normal(direction)
    e1, e2 = tangent_basis(n)
    pts = [
        p - half_u * e1 - half_v * e2,
        p + half_u * e1 - half_v * e2,
        p + half_u * e1 + half_v * e2,
        p - half_u * e1 + half_v * e2,
    ]
    return Polygon(
        *pts,
        fill_color=fill_color,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_width=stroke_width,
    )


def surface_patch(
    shape,
    direction,
    half_u=0.42,
    half_v=0.42,
    normal_len=0.85,
    normal_label=r"d\vec S",
    fill_opacity=0.32,
    show_normal=True,
    label_color=NORMAL,
):
    """Gold patch + outward normal.  Returns (group, quad, normal, label)."""
    quad = patch_quad(
        shape, direction, half_u, half_v, fill_opacity=fill_opacity
    )
    p = shape.point(direction)
    n = shape.normal(direction)
    group = VGroup(quad)
    normal = None
    label = None
    if show_normal:
        normal = arrow3d(
            p, n, normal_len, color=label_color,
            thickness=0.020, tip_height=0.15, tip_radius=0.055,
        )
        label = math(normal_label, 28, label_color)
        label.move_to(p + n * (normal_len + 0.24))
        group.add(normal, label)
    return group, quad, normal, label


def crossing_marker(direction, radius, length=0.24, color=D_COLOR,
                    thickness=0.008, tip_height=0.11, tip_radius=0.042):
    """A small outward arrow whose tail sits on a surface of given radius."""
    d = unit(np.asarray(direction, dtype=float))
    return arrow3d(
        d * radius, d, length, color=color, thickness=thickness,
        tip_height=tip_height, tip_radius=tip_radius,
    )


# ---------------------------------------------------------------------------
# Text / overlay components
# ---------------------------------------------------------------------------
def legend_chip(symbol_tex, label, symbol_color, width=2.9, height=0.86):
    symbol = math(symbol_tex, 34, symbol_color)
    text = txt(label, 17, INK_MUTED, "MEDIUM")
    content = VGroup(symbol, text).arrange(RIGHT, buff=0.20)
    if content.width > width - 0.30:
        content.scale_to_fit_width(width - 0.30)
    card = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.10,
        fill_color=PANEL,
        fill_opacity=1.0,
        stroke_color=BORDER,
        stroke_width=1.2,
    ).move_to(content)
    return VGroup(card, content)


def note_card(lines, size=23, color=INK, accent=BORDER, width=None,
              align=LEFT, pad=0.34):
    """A warm card holding one or a few short lines."""
    if isinstance(lines, str):
        lines = [lines]
    body = VGroup(*[txt(line, size, color) for line in lines])
    body.arrange(DOWN, aligned_edge=align, buff=0.10)
    if width is not None and body.width > width - 2 * pad:
        body.scale_to_fit_width(width - 2 * pad)
    card = RoundedRectangle(
        width=(body.width + 2 * pad) if width is None else width,
        height=body.height + 2 * pad,
        corner_radius=0.10,
        fill_color=PANEL,
        fill_opacity=1.0,
        stroke_color=accent,
        stroke_width=1.2,
    )
    card.move_to(body)
    bar = Line(
        card.get_corner(UL) + RIGHT * 0.16 + DOWN * 0.10,
        card.get_corner(DL) + RIGHT * 0.16 + UP * 0.10,
        color=accent,
        stroke_width=3.0,
    )
    bar.set_opacity(0.0 if accent == BORDER else 1.0)
    return VGroup(card, bar, body)


def tally_chip(label, value, color=RUST, width=2.55, height=0.90):
    a = txt(label, 15, INK_MUTED, "MEDIUM")
    b = txt(value, 26, color, "MEDIUM")
    body = VGroup(a, b).arrange(DOWN, buff=0.04)
    card = RoundedRectangle(
        width=width, height=height, corner_radius=0.10,
        fill_color=PANEL, fill_opacity=1.0,
        stroke_color=BORDER, stroke_width=1.2,
    ).move_to(body)
    return VGroup(card, body)


def gauss_equation(size=46):
    """The integral statement with its colour code.

    Submobjects: 0 ∮_S, 1 D, 2 ·, 3 dS, 4 =, 5 Q_enclosed.
    """
    eq = MathTex(
        r"\oint_{S}",
        r"\vec{D}",
        r"\cdot",
        r"d\vec{S}",
        "=",
        r"Q_{\mathrm{enclosed}}",
        font_size=size,
        color=INK,
    )
    eq[1].set_color(D_COLOR)
    eq[3].set_color(NORMAL)
    eq[5].set_color(RUST)
    return eq


def math_card(tex, size=26, color=INK, accent=BORDER, width=None, pad=0.34):
    """A warm card holding a single formula."""
    formula = MathTex(tex, font_size=size, color=color)
    card = RoundedRectangle(
        width=(formula.width + 2 * pad) if width is None else width,
        height=formula.height + 2 * pad,
        corner_radius=0.10,
        fill_color=PANEL,
        fill_opacity=1.0,
        stroke_color=accent,
        stroke_width=1.2,
    ).move_to(formula)
    group = VGroup(card, formula)
    return group


def equation_card(eq, pad_x=0.58, pad_y=0.38):
    card = RoundedRectangle(
        width=eq.width + 2 * pad_x,
        height=eq.height + 2 * pad_y,
        corner_radius=0.11,
        fill_color=PANEL,
        fill_opacity=1.0,
        stroke_color=BORDER,
        stroke_width=1.3,
    ).move_to(eq)
    return VGroup(card, eq)


def close_up_panel(width=7.4, height=4.1):
    return RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.14,
        fill_color="#FFF9F0",
        fill_opacity=1.0,
        stroke_color=BORDER,
        stroke_width=1.4,
    )


def callout_row(
    symbol_tex,
    label,
    symbol_color=INK,
    width=4.2,
    height=0.62,
    symbol_size=27,
    label_size=18,
    pad=0.28,
    accent=BORDER,
):
    """A left-aligned symbol + explanation row on a warm card."""
    symbol = math(symbol_tex, symbol_size, symbol_color)
    text = txt(label, label_size, INK)
    content = VGroup(symbol, text).arrange(RIGHT, buff=0.20, aligned_edge=DOWN)
    max_w = width - 2 * pad
    if content.width > max_w:
        content.scale_to_fit_width(max_w)
    card = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.09,
        fill_color=PANEL,
        fill_opacity=1.0,
        stroke_color=accent,
        stroke_width=1.1,
    )
    content.move_to(card.get_center())
    content.set_x(card.get_left()[0] + pad + content.width / 2.0)
    return VGroup(card, content)


# ---------------------------------------------------------------------------
# Cylinders, sheets and ray intersections
# ---------------------------------------------------------------------------
def disk_cap(center, radius, normal=Z_AXIS, fill_opacity=0.05,
             stroke_opacity=0.42, stroke_width=1.0):
    """A flat circular cap in the plane perpendicular to ``normal``."""
    cap = Circle(
        radius=radius,
        fill_color=SURFACE,
        fill_opacity=fill_opacity,
        stroke_color=SURFACE_DARK,
        stroke_width=stroke_width,
    )
    cap.apply_matrix(z_to_vector(unit(np.asarray(normal, dtype=float))))
    cap.move_to(np.asarray(center, dtype=float))
    cap.set_stroke(opacity=stroke_opacity)
    return cap


def cylinder_surface(
    center=ORIGIN,
    radius=1.3,
    height=2.4,
    direction=Z_AXIS,
    fill_opacity=0.05,
    stroke_opacity=0.42,
    resolution=(6, 48),
    cap_opacity=None,
    cap_stroke_opacity=None,
):
    """A transparent closed cylinder (curved side + two caps)."""
    d = unit(np.asarray(direction, dtype=float))
    c = np.asarray(center, dtype=float)
    side = Cylinder(
        radius=radius,
        height=height,
        direction=d,
        show_ends=False,
        resolution=resolution,
        fill_color=SURFACE,
        fill_opacity=fill_opacity,
        stroke_color=SURFACE_DARK,
        stroke_width=1.0,
        checkerboard_colors=False,
    )
    side.move_to(c)
    side.set_stroke(opacity=stroke_opacity)

    co = fill_opacity if cap_opacity is None else cap_opacity
    cso = stroke_opacity if cap_stroke_opacity is None else cap_stroke_opacity
    top = disk_cap(c + d * height / 2, radius, d, co, cso)
    bottom = disk_cap(c - d * height / 2, radius, d, co, cso)

    group = VGroup(side, top, bottom)
    group.side, group.top, group.bottom = side, top, bottom
    return group


def plane_quad(
    center=ORIGIN,
    u_axis=RIGHT,
    v_axis=UP,
    half_u=4.0,
    half_v=3.0,
    fill_color=PATCH,
    fill_opacity=0.12,
    stroke_color=NORMAL,
    stroke_width=1.0,
    stroke_opacity=0.50,
):
    """A flat rectangular sheet in the plane spanned by two directions."""
    c = np.asarray(center, dtype=float)
    u = unit(np.asarray(u_axis, dtype=float))
    v = unit(np.asarray(v_axis, dtype=float))
    pts = [
        c - half_u * u - half_v * v,
        c + half_u * u - half_v * v,
        c + half_u * u + half_v * v,
        c - half_u * u + half_v * v,
    ]
    quad = Polygon(
        *pts,
        fill_color=fill_color,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_width=stroke_width,
    )
    quad.set_stroke(opacity=stroke_opacity)
    return quad


def cylinder_patch(center, radius, angle, z, half_ang=0.11, half_h=0.28,
                   fill_opacity=0.38):
    """A patch on a Z-axis cylinder.  Returns (quad, point, outward normal)."""
    c = np.asarray(center, dtype=float)

    def pt(a, zz):
        return c + np.array([radius * np.cos(a), radius * np.sin(a), zz])

    quad = Polygon(
        pt(angle - half_ang, z - half_h),
        pt(angle + half_ang, z - half_h),
        pt(angle + half_ang, z + half_h),
        pt(angle - half_ang, z + half_h),
        fill_color=PATCH,
        fill_opacity=fill_opacity,
        stroke_color=NORMAL,
        stroke_width=1.4,
    )
    p = pt(angle, z)
    n = np.array([np.cos(angle), np.sin(angle), 0.0])
    return quad, p, n


def plane_patch(center, u_axis=RIGHT, v_axis=UP, half_u=0.22, half_v=0.22,
                fill_opacity=0.40, stroke_color=NORMAL, stroke_width=1.4):
    """A small square patch on a flat face (caps of cylinders and boxes)."""
    c = np.asarray(center, dtype=float)
    u = unit(np.asarray(u_axis, dtype=float))
    v = unit(np.asarray(v_axis, dtype=float))
    return Polygon(
        c - half_u * u - half_v * v,
        c + half_u * u - half_v * v,
        c + half_u * u + half_v * v,
        c - half_u * u + half_v * v,
        fill_color=PATCH,
        fill_opacity=fill_opacity,
        stroke_color=stroke_color,
        stroke_width=stroke_width,
    )


def right_angle_3d(vertex, a, b, size=0.16, color=RUST, stroke_width=2.0):
    """A small right-angle mark in the plane spanned by ``a`` and ``b``."""
    v = np.asarray(vertex, dtype=float)
    a = unit(np.asarray(a, dtype=float))
    b = unit(np.asarray(b, dtype=float))
    m = VMobject(color=color, stroke_width=stroke_width)
    m.set_points_as_corners([v + a * size, v + a * size + b * size, v + b * size])
    return m


def ray_sphere(origin, direction, center=ORIGIN, radius=1.0):
    """Forward intersection points of a ray with a sphere (0, 1 or 2)."""
    o = np.asarray(origin, dtype=float)
    d = unit(np.asarray(direction, dtype=float))
    c = np.asarray(center, dtype=float)
    oc = o - c
    b = 2.0 * float(np.dot(d, oc))
    cc = float(np.dot(oc, oc)) - radius * radius
    disc = b * b - 4.0 * cc
    if disc <= 1e-9:
        return []
    s = np.sqrt(disc)
    ts = sorted([(-b - s) / 2.0, (-b + s) / 2.0])
    return [o + t * d for t in ts if t > 1e-6]


# ---------------------------------------------------------------------------
# Base scene
# ---------------------------------------------------------------------------
class GaussScene(ThreeDScene):
    """ThreeDScene with a shared camera, overlays and pause scaling."""

    def setup(self):
        super().setup()
        self.camera_home()

    # -- camera ---------------------------------------------------------
    def camera_home(self):
        self.set_camera_orientation(**CAM_MAIN)

    def orbit(self, d_theta=0.0, d_phi=0.0, d_zoom=0.0, run_time=4.0,
              rate_func=smooth):
        # NOTE: the ValueTrackers ``camera.phi`` / ``camera.theta`` /
        # ``camera.zoom`` are not kept in sync by set_camera_orientation in
        # this Manim version, so read the live values through the getters.
        cam = self.camera
        self.move_camera(
            phi=cam.get_phi() + d_phi,
            theta=cam.get_theta() + d_theta,
            zoom=cam.get_zoom() + d_zoom,
            run_time=run_time,
            rate_func=rate_func,
        )

    # -- screen-space helpers -------------------------------------------
    def screen_offset(self, right=0.0, up=0.0):
        """World offset whose projection is (right, up) frame units."""
        return screen_offset(
            right, up,
            phi=self.camera.get_phi(),
            theta=self.camera.get_theta(),
            zoom=self.camera.get_zoom(),
        )

    # -- timing ---------------------------------------------------------
    def pause(self, seconds=1.0):
        s = max(0.0, float(seconds) * PAUSE_SCALE)
        if s > 1e-4:
            self.wait(s)

    # -- fixed-in-frame overlays ---------------------------------------
    def overlay_in(self, mob, run_time=0.7, shift=None):
        mob.set_opacity(0.0)
        self.add_fixed_in_frame_mobjects(mob)
        mob.set_z_index(30)
        if shift is None:
            anim = mob.animate.set_opacity(1.0)
        else:
            target = mob.copy()
            mob.shift(shift)
            anim = AnimationGroup(
                mob.animate.set_opacity(1.0).shift(-shift),
                lag_ratio=0.0,
            )
        self.play(anim, run_time=run_time)

    def overlay_out(self, mob, run_time=0.55):
        if mob not in self.mobjects:
            self.unfix(mob)
            return
        self.play(mob.animate.set_opacity(0.0), run_time=run_time)
        self.remove(mob)
        self.unfix(mob)

    def unfix(self, *mobjects):
        for m in mobjects:
            for sub in m.get_family():
                self.camera.fixed_orientation_mobjects.pop(sub, None)
                self.camera.fixed_in_frame_mobjects.discard(sub)

    # -- billboards -----------------------------------------------------
    def billboard(self, mob, position=None):
        if position is not None:
            mob.move_to(np.asarray(position, dtype=float))
        self.add(mob)
        self.add_fixed_orientation_mobjects(mob)
        return mob

    def billboards(self, mobs):
        for m in mobs:
            self.billboard(m)
        return mobs

    def fade_out_3d(self, *mobjects, run_time=0.6):
        for m in mobjects:
            m.clear_updaters()
        self.play(*[FadeOut(m) for m in mobjects], run_time=run_time)
        for m in mobjects:
            if m in self.mobjects:
                self.remove(m)
        self.unfix(*mobjects)

    def add_charge(self, charge, fade_in=False, run_time=0.8):
        self.add(charge)
        self.add_fixed_orientation_mobjects(charge.symbol)
        if fade_in:
            self.play(FadeIn(charge, shift=UP * 0.10), run_time=run_time)
        return charge

    # -- convenience ----------------------------------------------------
    def show_header(self, kicker, title, title_size=30, run_time=0.8):
        head = header(kicker, title, title_size=title_size)
        self.overlay_in(head, run_time=run_time)
        return head

    def caption(self, text, size=22, color=INK_MUTED):
        m = txt(text, size, color)
        m.move_to(DOWN * 3.35)
        self.add_fixed_in_frame_mobjects(m)
        m.set_z_index(30)
        return m

    def bottom_card(self, mob, buff=0.55):
        mob.to_edge(DOWN, buff=buff)
        return mob
