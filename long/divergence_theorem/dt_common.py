"""Shared visual language for the Divergence Theorem lecture (Lecture 8).

This module imports the Gauss's Law visual language (``../gauss_law``)
read-only and adds only the new vocabulary the lecture needs.  Every scene
imports this module, so palette, typography, camera and geometry stay
identical across all seven independently renderable clips.

Physics conventions
-------------------
* Electric flux density **D** points away from positive charge and toward
  negative charge.  Its colour is the same violet as in the previous lectures.
* d**S** on any closed surface is always the *outward* normal.
* Outward flux is positive; inward flux is negative.
* Divergence is the net outward flux per unit volume in the infinitesimal
  limit.  Field-line density is never used as a measure of divergence.
* In the cancellation scene the vector field stays continuous: only the
  signed surface-integral contributions cancel.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import numpy as np
from manim import *

# ---------------------------------------------------------------------------
# Import the Lecture 3 visual language read-only
# ---------------------------------------------------------------------------
_HERE = Path(__file__).resolve().parent
_GL_DIR = _HERE.parent / "gauss_law"
if str(_GL_DIR) not in sys.path:
    sys.path.insert(0, str(_GL_DIR))

import gl_common as _gl  # noqa: E402
from gl_common import *  # noqa: E402,F401,F403

config.background_color = BG

# ---------------------------------------------------------------------------
# Palette additions — Lecture 3 continuity plus divergence semantics
# ---------------------------------------------------------------------------
SOURCE = "#D97642"               # positive divergence: warm orange
SINK = NEG                       # negative divergence: muted blue
ZERO = "#5F8A6B"                 # zero divergence: complementary green

FLUX_IN = SINK                   # signed incoming contribution
FLUX_OUT = SOURCE                # signed outgoing contribution

try:
    PAUSE_SCALE = max(0.0, float(os.environ.get("DT_PAUSE_SCALE", "1.0")))
except ValueError:
    PAUSE_SCALE = 1.0

# Face table: name, outward normal, first tangent, second tangent.
FACE_DEFS = (
    ("+x", np.array([1.0, 0.0, 0.0]), np.array([0.0, 1.0, 0.0]), np.array([0.0, 0.0, 1.0])),
    ("-x", np.array([-1.0, 0.0, 0.0]), np.array([0.0, 1.0, 0.0]), np.array([0.0, 0.0, 1.0])),
    ("+y", np.array([0.0, 1.0, 0.0]), np.array([1.0, 0.0, 0.0]), np.array([0.0, 0.0, 1.0])),
    ("-y", np.array([0.0, -1.0, 0.0]), np.array([1.0, 0.0, 0.0]), np.array([0.0, 0.0, 1.0])),
    ("+z", np.array([0.0, 0.0, 1.0]), np.array([1.0, 0.0, 0.0]), np.array([0.0, 1.0, 0.0])),
    ("-z", np.array([0.0, 0.0, -1.0]), np.array([1.0, 0.0, 0.0]), np.array([0.0, 1.0, 0.0])),
)


# ---------------------------------------------------------------------------
# Flow arcs — the moving half of the picture (divergence.png)
#
# A flow element is one small, thin arc: a shallow bowed centreline that
# fattens in the middle and tapers to a point at both ends, so it reads as a
# stroke of motion rather than a dot or an arrow.  Everything about it is
# keyed to one number, the local speed |A|:
#   length  = LEN_MIN + LEN_K * |A|        (fast flow leaves a longer arc)
#   colour  = quiet teal -> teal -> burnt  (fast flow is the loud end)
#   motion  = the field velocity itself
#
# Two deliberate departures from the reference (divergence.png), which runs
# dim teal -> bright yellow on black:
#   * this lecture draws on cream (#F7EBE1), where a bright yellow would all
#     but disappear, so the loud end is dark instead — on cream the eye reads
#     *dark* as loud, and dark burnt amber stays ~2.7:1 clear of the orange
#     field arrows, ~2.2:1 clear of the green ones and hue-clear of the blue;
#   * GAMMA lifts the whole ramp so arcs do not spend their lives sitting on
#     the palest stop (the sink's slow arcs were 68% quiet teal).
# ---------------------------------------------------------------------------
ARC_RAMP = ("#6FA49F", "#2C7F77", "#6B4212")   # quiet teal -> teal -> burnt

ARC_FADE = 0.28         # width of the fade band at both ends of a run

FLOW_K = 0.85              # drift rate: arcs move at FLOW_K * |A|
V_REF = 1.35               # speed that maps to full burnt / full length
GAMMA = 0.55               # lifts the speed ramp off the pale end
LEN_MIN = 0.20
LEN_K = 0.26
LEN_MAX = 0.78
N_BANDS = 20               # colour bands; the ramp is only re-sampled per band

ARC_W = 0.030              # half-width at the fattest point of the arc
BOW = 0.105                # bow amplitude as a share of the arc length
ARC_SEGS = 6               # straight samples along the centreline

# (fraction along, half-width, bow) for each sample — constant, so it is
# tabulated once instead of recomputing sqrt/sin for every arc, every frame.
ARC_PROFILE = tuple(
    (i / ARC_SEGS,
     ARC_W * 2.0 * np.sqrt((i / ARC_SEGS) * (1.0 - i / ARC_SEGS)),
     np.sin(np.pi * i / ARC_SEGS))
    for i in range(ARC_SEGS + 1)
)


def speed_t(speed):
    """Map a local speed to a ramp position, lifted by ``GAMMA``."""
    return float(np.clip(speed / V_REF, 0.0, 1.0)) ** GAMMA


def arc_color(t):
    """Three-stop quiet teal -> teal -> burnt ramp; ``t`` in [0, 1]."""
    t = float(np.clip(t, 0.0, 1.0))
    stops = [ManimColor(c) for c in ARC_RAMP]
    if t <= 0.5:
        return interpolate_color(stops[0], stops[1], 2.0 * t)
    return interpolate_color(stops[1], stops[2], 2.0 * (t - 0.5))


def arc_length(speed):
    """Visual length of an arc moving at ``speed``."""
    return float(np.clip(LEN_MIN + LEN_K * speed, LEN_MIN, LEN_MAX))


def layout_arc(mob, centre, speed, fade):
    """Place one flow arc at ``centre``; speed sets length and colour, fade opacity.

    The arc is written straight into the point array: manim's
    ``put_start_and_end_on`` rotates the whole mobject through scipy and
    costs ~110us per call, an order of magnitude more than this.
    """
    d = mob.flow_direction
    s = np.array([-d[1], d[0], 0.0])
    centre = np.asarray(centre, dtype=float)
    length = arc_length(speed)
    bow = BOW * length
    base = centre - d * (0.5 * length)

    up, down = [], []
    for u, hw, sn in ARC_PROFILE:
        line = base + d * (length * u) + s * (bow * sn)
        up.append(line + s * hw)
        down.append(line - s * hw)
    # up the far side, back along the near side, then close on the tail.
    mob.set_points_as_corners(up + down[-2:0:-1] + [up[0]])

    if mob.flow_fixed_colour is not None:
        colour = (None if mob.flow_step is not None
                  else ManimColor(mob.flow_fixed_colour))
        mob.flow_step = -1
    else:
        step = int(speed_t(speed) * (N_BANDS - 1))
        colour = (None if step == mob.flow_step
                  else arc_color(step / (N_BANDS - 1.0)))
        mob.flow_step = step
    if colour is not None:
        mob.set_color(colour)

    fkey = int(round(fade * 63))            # skip the rgba write when unchanged
    if fkey != mob.flow_fade:
        mob.flow_fade = fkey
        mob.set_opacity(fkey / 63.0)


def flow_arc(direction, fixed_colour=None):
    """Build one flow arc; the caller sets its motion attributes.

    ``fixed_colour`` pins the colour instead of deriving it from the local
    speed (used where the speed never changes).
    """
    d = np.asarray(direction, dtype=float)
    norm = float(np.linalg.norm(d))
    d = d / norm if norm > 1e-9 else RIGHT.copy()
    arc = Polygon(
        np.array([0.0, 0.0, 0.0]),
        np.array([0.12, 0.0, 0.0]),
        np.array([0.06, 0.05, 0.0]),
        fill_opacity=1.0,
        stroke_width=0,
    )
    arc.flow_direction = d
    arc.flow_fixed_colour = fixed_colour
    arc.flow_step = None
    arc.flow_fade = None
    return arc


# ---------------------------------------------------------------------------
# Callable vector fields — arrows derive from the field, not from density
# ---------------------------------------------------------------------------
def vector_field_plane(
    field,
    xs=None,
    ys=None,
    z=0.0,
    scale=0.31,
    color=D_COLOR,
    min_length=0.11,
    max_length=0.76,
    thickness=0.019,
    tip_height=0.16,
    tip_radius=0.058,
    opacity=1.0,
    skip_origin=0.05,
):
    """Sample a callable 3-D field on a z = const grid.

    ``field(x, y, z)`` returns a 3-vector.  Each arrow is centred on its
    sample point; its direction is the field direction and its length is
    proportional to the field magnitude (clipped for legibility).  Arrows
    never encode divergence through their *count*.
    """
    if xs is None:
        xs = np.linspace(-2.20, 2.20, 7)
    if ys is None:
        ys = np.linspace(-1.75, 1.75, 5)

    group = VGroup()
    for x in xs:
        for y in ys:
            value = np.asarray(field(float(x), float(y), float(z)), dtype=float)
            mag = float(np.linalg.norm(value))
            if mag < skip_origin:
                continue
            d = unit(value)
            length = float(np.clip(scale * mag, min_length, max_length))
            point = np.array([float(x), float(y), float(z)], dtype=float)
            arrow = arrow3d(
                point - d * length / 2.0,
                d,
                length,
                color=color,
                thickness=thickness,
                tip_height=tip_height,
                tip_radius=tip_radius,
                opacity=opacity,
                shaft_resolution=(5, 8),
                head_resolution=(3, 12),
            )
            arrow.sample_point = point
            arrow.sample_value = value
            group.add(arrow)
    return group


def vector_field_volume(points, field, scale=0.31, color=D_COLOR,
                        min_length=0.13, max_length=0.70,
                        thickness=0.018, tip_height=0.15, tip_radius=0.056):
    """Sample a callable field at explicit 3-D points."""
    group = VGroup()
    for point in points:
        p = np.asarray(point, dtype=float)
        value = np.asarray(field(p[0], p[1], p[2]), dtype=float)
        mag = float(np.linalg.norm(value))
        if mag < 1e-6:
            continue
        d = unit(value)
        length = float(np.clip(scale * mag, min_length, max_length))
        group.add(arrow3d(
            p - d * length / 2.0, d, length,
            color=color, thickness=thickness,
            tip_height=tip_height, tip_radius=tip_radius,
            shaft_resolution=(5, 8), head_resolution=(3, 12),
        ))
    return group


def grid_points(xs, ys, zs):
    """Deterministic Cartesian sample points."""
    return [
        np.array([float(x), float(y), float(z)], dtype=float)
        for x in xs for y in ys for z in zs
    ]


def sample_field(field, point):
    """Convenience: field value at a point, as a numpy vector."""
    p = np.asarray(point, dtype=float)
    return np.asarray(field(p[0], p[1], p[2]), dtype=float)


# ---------------------------------------------------------------------------
# Boxes and faces
# ---------------------------------------------------------------------------
def transparent_cube(
    half=1.0,
    center=ORIGIN,
    color=SURFACE,
    edge_color=SURFACE_DARK,
    face_opacity=0.05,
    stroke_opacity=0.62,
    stroke_width=1.1,
    edge_thickness=0.007,
):
    """Six translucent faces plus a light wireframe of one cube."""
    c = np.asarray(center, dtype=float)
    h = float(half)
    group = VGroup()
    faces = {}
    for name, n, u, v in FACE_DEFS:
        face = plane_quad(
            center=c + h * n,
            u_axis=u,
            v_axis=v,
            half_u=h,
            half_v=h,
            fill_color=color,
            fill_opacity=face_opacity,
            stroke_color=edge_color,
            stroke_width=stroke_width,
            stroke_opacity=stroke_opacity,
        )
        face.face_name = name
        face.outward_normal = n
        face.face_center = c + h * n
        faces[name] = face
        group.add(face)

    # Twelve edges, drawn once (not once per face).
    for s1 in (-h, h):
        for s2 in (-h, h):
            group.add(Line3D(c + [s1, s2, -h], c + [s1, s2, h],
                             thickness=edge_thickness, color=edge_color))
            group.add(Line3D(c + [s1, -h, s2], c + [s1, h, s2],
                             thickness=edge_thickness, color=edge_color))
            group.add(Line3D(c + [-h, s1, s2], c + [h, s1, s2],
                             thickness=edge_thickness, color=edge_color))

    group.faces = faces
    group.half = h
    group.cube_center = c
    return group


def subdivided_cube(half=1.0, center=ORIGIN, **kwargs):
    """A cube split into eight equal volumes (2×2×2)."""
    c = np.asarray(center, dtype=float)
    h = float(half) / 2.0
    cells = VGroup()
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                cell = transparent_cube(
                    half=h,
                    center=c + np.array([sx * h, sy * h, sz * h]),
                    **kwargs,
                )
                cell.cell_index = (sx, sy, sz)
                cells.add(cell)
    cells.cells = list(cells)
    cells.half = float(half)
    cells.cube_center = c
    return cells


def cube_edges(half=1.0, center=ORIGIN, color=SURFACE_DARK,
               thickness=0.010, opacity=0.85):
    """Only the wireframe, for a quiet outer boundary."""
    c = np.asarray(center, dtype=float)
    h = float(half)
    edges = VGroup()
    for s1 in (-h, h):
        for s2 in (-h, h):
            edges.add(Line3D(c + [s1, s2, -h], c + [s1, s2, h],
                             thickness=thickness, color=color))
            edges.add(Line3D(c + [s1, -h, s2], c + [s1, h, s2],
                             thickness=thickness, color=color))
            edges.add(Line3D(c + [-h, s1, s2], c + [h, s1, s2],
                             thickness=thickness, color=color))
    edges.set_opacity(opacity)
    return edges


def face_normal_arrow(face, length=0.62, color=NORMAL, thickness=0.026):
    """Outward normal based at the centre of a cube face."""
    n = np.asarray(face.outward_normal, dtype=float)
    return arrow3d(
        face.face_center, n, length,
        color=color, thickness=thickness,
        tip_height=0.17, tip_radius=0.062,
    )


def flux_crossing(
    point,
    field_direction,
    outward_normal,
    length=0.72,
    in_color=FLUX_IN,
    out_color=FLUX_OUT,
    thickness=0.030,
    tip_height=0.18,
    tip_radius=0.068,
):
    """A **D** arrow crossing a face, coloured by its signed contribution.

    The arrow keeps the true field direction.  Only its colour reports the
    sign of ``D · dS``: warm orange for leaving, muted blue for entering.
    """
    d = unit(field_direction)
    n = unit(outward_normal)
    sign = 1 if float(np.dot(d, n)) >= 0.0 else -1
    p = np.asarray(point, dtype=float)
    arrow = arrow3d(
        p - d * length / 2.0,
        d,
        length,
        color=out_color if sign > 0 else in_color,
        thickness=thickness,
        tip_height=tip_height,
        tip_radius=tip_radius,
    )
    arrow.flux_sign = sign
    arrow.face_point = p
    return arrow


def region_square(half=0.62, center=ORIGIN, color=SOURCE, opacity=0.055,
                  stroke_opacity=0.80):
    """A flat translucent sampling region in the z = 0 plane."""
    return plane_quad(
        center=center,
        u_axis=RIGHT,
        v_axis=UP,
        half_u=half,
        half_v=half,
        fill_color=color,
        fill_opacity=opacity,
        stroke_color=color,
        stroke_width=1.8,
        stroke_opacity=stroke_opacity,
    )


# ---------------------------------------------------------------------------
# Equations and compact labels
# ---------------------------------------------------------------------------
def gauss_recall_equation(size=42):
    """∮_S D · dS = Q_enclosed, with the Lecture 3 colour code."""
    return gauss_equation(size)


def divergence_sign_equation(kind, size=42):
    """``kind`` is 'source', 'sink' or 'zero'."""
    tex = {
        "source": r"\nabla\cdot\vec A>0",
        "sink": r"\nabla\cdot\vec A<0",
        "zero": r"\nabla\cdot\vec A=0",
    }[kind]
    color = {"source": SOURCE, "sink": SINK, "zero": ZERO}[kind]
    eq = MathTex(tex, font_size=size, color=color)
    return eq


def divergence_d_equation(kind, size=44):
    tex = {
        "source": r"\nabla\cdot\vec D>0",
        "sink": r"\nabla\cdot\vec D<0",
        "zero": r"\nabla\cdot\vec D=0",
    }[kind]
    color = {"source": SOURCE, "sink": SINK, "zero": ZERO}[kind]
    return MathTex(tex, font_size=size, color=color)


def divergence_limit_equation(size=36):
    """∇·D = lim(ΔV→0) ΔΨ_out / ΔV."""
    eq = MathTex(
        r"\nabla\cdot\vec D",
        r"=",
        r"\lim_{\Delta V\to 0}",
        r"\frac{\Delta\Psi_{\mathrm{out}}}{\Delta V}",
        font_size=size,
        color=INK,
    )
    eq[0].set_color(SOURCE)
    eq[3].set_color(D_COLOR)
    return eq


def surface_flux_expression(size=42):
    eq = MathTex(r"\oint_S", r"\vec D", r"\cdot", r"d\vec S",
                 font_size=size, color=INK)
    eq[1].set_color(D_COLOR)
    eq[3].set_color(NORMAL)
    return eq


def volume_divergence_expression(size=42):
    eq = MathTex(r"\int_V", r"(", r"\nabla\cdot\vec D", r")", r"\,dv",
                 font_size=size, color=INK)
    eq[2].set_color(SOURCE)
    return eq


def theorem_equation(size=46):
    """∮_S D · dS = ∫_V (∇·D) dv."""
    eq = MathTex(
        r"\oint_S",
        r"\vec D\cdot d\vec S",
        r"=",
        r"\int_V",
        r"(\nabla\cdot\vec D)",
        r"\,dv",
        font_size=size,
        color=INK,
    )
    eq[1].set_color(D_COLOR)
    eq[4].set_color(SOURCE)
    return eq


def key_value(label, value, color=INK, label_size=17, value_size=26,
              width=2.45, height=0.88):
    """A small warm card: a caption above a coloured symbol or value."""
    a = txt(label, label_size, INK_MUTED, "MEDIUM")
    b = txt(value, value_size, color, "MEDIUM")
    body = VGroup(a, b).arrange(DOWN, buff=0.04)
    card = RoundedRectangle(
        width=width, height=height, corner_radius=0.10,
        fill_color=PANEL, fill_opacity=1.0,
        stroke_color=BORDER, stroke_width=1.2,
    ).move_to(body)
    return VGroup(card, body)


def caption_line(text, size=22, color=INK_MUTED, y=-3.34):
    m = txt(text, size, color)
    m.move_to(np.array([0.0, y, 0.0]))
    return m


# ---------------------------------------------------------------------------
# Base scene
# ---------------------------------------------------------------------------
class DivergenceScene(GaussScene):
    """GaussScene with Lecture 8 pause scaling and caption convenience."""

    def pause(self, seconds=1.0):
        s = max(0.0, float(seconds) * PAUSE_SCALE)
        if s > 1e-4:
            self.wait(s)

    def caption(self, text, size=22, color=INK_MUTED, y=-3.34):
        m = caption_line(text, size, color, y)
        self.add_fixed_in_frame_mobjects(m)
        m.set_z_index(30)
        return m

    def swap_caption(self, old, text, size=22, color=INK_MUTED,
                     run_time=0.55, y=-3.34):
        new = caption_line(text, size, color, y)
        self.add_fixed_in_frame_mobjects(new)
        new.set_opacity(0.0)
        new.set_z_index(30)
        self.play(old.animate.set_opacity(0.0),
                  new.animate.set_opacity(1.0), run_time=run_time)
        if old in self.mobjects:
            self.remove(old)
        self.unfix(old)
        return new
