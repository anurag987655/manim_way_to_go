"""Electric Field and Electric Field Intensity
=============================================

A six-act, continuous 3D lecture animation for Manim Community Edition.

Acts
----
1. Coulomb's law: force vectors between two point charges (2D front view).
2. The electric field: a positive source charge and a 3D vector field.
3. A test charge: the field vector E and the force vector F at one point.
4. Source sign flip: a negative source reverses the field and the force.
5. Attraction and repulsion: positive and negative test charges.
6. Electric field intensity: E = lim(q0 -> 0) F / q0, built progressively.

Physics conventions
--------------------
* A point charge Q at the origin produces E(r) = k Q r_hat / r^2.
  Positive Q gives outward vectors; negative Q gives inward vectors.
* A test charge q0 feels F = q0 E. A negative test charge therefore feels
  a force opposite to E.
* Arrow lengths encode relative magnitude qualitatively:
    - field arrows scale as 1/r^2;
    - force arrows scale as q0 * E.
  The absolute scale is arbitrary and is documented by the constants below.
* The test charge is small enough that its own field is neglected. The
  source charge is held fixed by an external agent.
* Motion is illustrative. The electric field determines force and
  acceleration, but the actual motion also depends on mass and time.
  Speed is therefore NOT used to encode field strength.

Render
------
Preview:
    manim -ql long/ElectricField.py ElectricFieldLecture

Final (not run until approved):
    manim -qh long/ElectricField.py ElectricFieldLecture
"""

from manim import *
from manim.utils.rate_functions import ease_in_sine
import numpy as np

# ---------------------------------------------------------------------------
# Palette: warm cream paper, dark ink, teal field, burnt-orange force
# ---------------------------------------------------------------------------
config.background_color = "#F7F1E3"

BG = "#F7F1E3"
TEXT = "#2B2B2B"
TEXT_MUTED = "#6B6259"
POS = "#C0392B"          # positive charge
NEG = "#2E6DA4"          # negative charge
FIELD = "#1F7A6B"        # sampled field vectors
FIELD_HI = "#0E8C7A"     # highlighted field vector at the test charge
FORCE = "#D35400"        # force vectors
FORCE_HI = "#E67E22"     # force highlight
GUIDE = "#B9AC97"        # dashed distance guide
PANEL = "#FFFBF2"        # formula panel
BORDER = "#D9CDBA"       # formula panel border

# ---------------------------------------------------------------------------
# Layout and physics constants
# ---------------------------------------------------------------------------
CHARGE_R = 0.45          # source / Scene-1 charge radius
TEST_R = 0.18            # test charge radius
SOURCE_R = 0.45

EDGE_BUFF = 0.08         # gap between a 2D charge and its force arrow

R_START = 3.2            # Scene 1 initial separation
R_REPEL_END = 4.6        # after like-charge repulsion
R_ATTRACT_END = 3.0      # after unlike-charge attraction (avoids overlap)

F_LEN_MIN = 0.55         # Scene 1 force-arrow length range
F_LEN_MAX = 1.90
F_R_NEAR = 2.6
F_R_FAR = 4.8

FIELD_REF_R = 1.6        # field arrow length is L_REF at this radius
FIELD_REF_LEN = 0.80
FIELD_INNER_R = 1.6
FIELD_INNER_N = 12
FIELD_OUTER_R = 2.7
FIELD_OUTER_N = 18

# Direction of the test charge.  Chosen so that, from the final camera
# angle, the charge sits in the upper-right quadrant and its radial
# direction projects diagonally (easier to read than a horizontal line).
TEST_DIR = np.array([0.497, 0.543, 0.676])
TEST_DIR = TEST_DIR / np.linalg.norm(TEST_DIR)
TEST_R_START = 2.15
TEST_R_END = 2.80
TEST_R_LIKE_END = 2.55
TEST_R_UNLIKE_END = 1.90

F_SCALE = 0.62           # force arrow length relative to E at q0 = 1

# Camera presets
CAM_2D = dict(phi=0, theta=-90 * DEGREES, zoom=1.0)
CAM_3D_IN = dict(phi=68 * DEGREES, theta=-50 * DEGREES, zoom=0.90)
CAM_3D_REVEAL = dict(phi=74 * DEGREES, theta=-25 * DEGREES, zoom=0.86)

# ---------------------------------------------------------------------------
# Timing: every beat is named so the lecturer can stretch/shorten it
# ---------------------------------------------------------------------------
T = {
    "s1_intro": 2.2,
    "s1_arrows": 1.6,
    "s1_hold": 1.6,
    "s1_repel": 5.0,
    "s1_flip": 2.2,
    "s1_attract": 5.0,
    "s1_end_hold": 2.0,
    "s1_out": 0.9,

    "s2_orbit_in": 3.0,
    "s2_source": 1.5,
    "s2_hold": 1.0,
    "s2_inner": 3.4,
    "s2_outer": 4.0,
    "s2_orbit": 6.5,
    "s2_end_hold": 3.0,

    "s3_test_in": 1.4,
    "s3_E": 1.3,
    "s3_F": 1.3,
    "s3_hold": 2.4,
    "s3_note_in": 0.6,
    "s3_motion": 5.2,
    "s3_end_hold": 1.8,
    "s3_note_out": 0.6,

    "s4_labels_out": 0.4,
    "s4_flip": 2.6,
    "s4_labels_in": 0.8,
    "s4_hold": 3.0,

    "s5_setup": 1.6,
    "s5_like_hold": 2.8,
    "s5_out": 3.0,
    "s5_flip_out": 0.4,
    "s5_flip": 1.2,
    "s5_flip_in": 0.6,
    "s5_hold": 2.4,
    "s5_caption_in": 0.6,
    "s5_relation_in": 0.8,
    "s5_relation_hold": 2.4,
    "s5_relation_out": 0.5,
    "s5_in": 3.6,
    "s5_end_hold": 2.2,

    "s6_reset_out": 0.4,
    "s6_reset": 1.3,
    "s6_reset_in": 0.7,
    "s6_highlight_in": 0.8,
    "s6_highlight_hold": 0.7,
    "s6_highlight_out": 0.6,
    "s6_formula_in": 1.2,
    "s6_formula_hold": 1.2,
    "s6_shrink": 3.6,
    "s6_stage": 1.0,
    "s6_stage_hold": 0.7,
    "s6_final_hold": 6.5,
}

# Suggested voiceover beats.  The code does not render these; they are a
# timing guide for recording the lecturer's narration.
NARRATION = {
    "scene_1": (
        "Coulomb's law: the force between two point charges acts along the "
        "line joining them. Like charges repel; unlike charges attract. The "
        "two forces are equal and opposite."
    ),
    "scene_2": (
        "Instead of forces acting at a distance, think of the source charge "
        "filling space with an electric field. At every point the field "
        "vector points away from a positive charge. Each arrow is a sample "
        "of the field at one point, not a physical string."
    ),
    "scene_3": (
        "Place a small positive test charge at a point. The field there "
        "determines the force on it: F equals q0 E. The charge accelerates "
        "along the force. The motion is illustrative; speed is not field "
        "strength."
    ),
    "scene_4": (
        "Reverse the source charge. The field now points inward everywhere. "
        "A positive test charge feels a force in the direction of the field."
    ),
    "scene_5": (
        "Like charges repel; unlike charges attract. Keep the source positive "
        "and make the test charge negative: the field still points away from "
        "the source, because the source alone sets the field. But the force "
        "now points toward the source. F equals q E with q negative, so F is "
        "opposite to E, and the charge accelerates along F."
    ),
    "scene_6": (
        "Electric field intensity is the force per unit charge in the limit "
        "of a vanishingly small test charge: E equals the limit of F over q0 "
        "as q0 goes to zero."
    ),
}


# ---------------------------------------------------------------------------
# Small vector / sampling helpers
# ---------------------------------------------------------------------------
def unit(v):
    """Return a unit vector, or the zero vector for a zero input."""
    v = np.asarray(v, dtype=float)
    n = np.linalg.norm(v)
    return v / n if n > 1e-12 else np.zeros(3)


def fibonacci_directions(n):
    """Evenly distributed directions on a sphere (no pole clustering)."""
    ga = PI * (3.0 - np.sqrt(5.0))
    dirs = []
    for i in range(n):
        z = 1.0 - 2.0 * (i + 0.5) / n
        r = np.sqrt(max(0.0, 1.0 - z * z))
        theta = ga * i
        dirs.append(np.array([r * np.cos(theta), r * np.sin(theta), z]))
    return dirs


def field_length(r):
    """Qualitative field-arrow length: L = L_ref (r_ref / r)^2."""
    r = max(float(r), 0.15)
    return FIELD_REF_LEN * (FIELD_REF_R / r) ** 2


def force_length(r):
    """Clamped inverse-square length for the Scene-1 force arrows."""
    r = max(float(r), 0.2)
    f = 1.0 / (r * r)
    f_min = 1.0 / (F_R_FAR * F_R_FAR)
    f_max = 1.0 / (F_R_NEAR * F_R_NEAR)
    frac = (f - f_min) / (f_max - f_min)
    frac = max(0.0, min(1.0, frac))
    return F_LEN_MIN + (F_LEN_MAX - F_LEN_MIN) * frac


def make_arrow3d(
    start,
    direction,
    length,
    color,
    thickness=0.016,
    tip_height=0.22,
    tip_radius=0.085,
    opacity=1.0,
):
    """A lightweight 3D arrow (low-poly shaft + cone).

    Manim's built-in ``Arrow3D`` uses a high-resolution cone and a
    24-sided shaft, which is far too slow when ~30 arrows are on screen
    at once.  Building the same geometry by hand with a 6-sided shaft and
    a low-poly cone renders roughly 25x faster at this scale while
    looking identical on screen.  The tip is kept geometrically valid
    even for very short arrows (important while q0 -> 0).

    NOTE on the cone resolution: ``Cone`` is a ``Surface`` whose second
    resolution entry is the azimuthal (v) subdivision count.  Passing
    ``(8, 1)`` therefore samples the circle at 0 and 2*pi only -- the
    same point -- collapsing every face to zero area and making the
    arrowhead invisible.  Use at least two v subdivisions; (1, 12) is a
    single straight band in u with 12 sides around the axis, which is
    all a cone needs and stays cheap.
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
        resolution=(2, 6),
    )
    cone = Cone(
        base_radius=tr,
        height=th,
        direction=d,
        resolution=(1, 12),
        fill_color=color,
        fill_opacity=1.0,
    )
    cone.shift(end)
    cone.set_stroke(width=0)

    arrow = VGroup(shaft, cone)
    # Remember the exact axis so later code can flip the arrow without
    # inferring the direction from its bounding box.
    arrow.arrow_direction = d
    arrow.arrow_tail = start
    arrow.set_opacity(opacity)
    return arrow


def make_field_arrow(point, direction, length, color=FIELD, opacity=0.92):
    """One sampled field vector plus a small dot marking its sample point."""
    d = unit(direction)
    arrow = make_arrow3d(
        point,
        d,
        length,
        color=color,
        thickness=0.016,
        tip_height=0.22,
        tip_radius=0.085,
        opacity=opacity,
    )
    dot = Dot3D(
        point=np.asarray(point, dtype=float),
        radius=0.035,
        color=color,
        resolution=(6, 6),
    )
    dot.set_opacity(min(1.0, opacity + 0.05))
    return VGroup(dot, arrow)


def make_field_shell(
    radius,
    n,
    source_sign=1,
    exclude_dirs=(),
    exclude_angle=14 * DEGREES,
    color=FIELD,
    opacity=0.92,
):
    """A spherical shell of sampled field vectors.

    source_sign = +1 -> outward, -1 -> inward.
    exclude_dirs opens a small gap around a direction (used so the test
    charge's motion does not pass through a field arrow).
    """
    group = VGroup()
    cos_cut = np.cos(exclude_angle)
    for d in fibonacci_directions(n):
        if any(np.dot(d, e) > cos_cut for e in exclude_dirs):
            continue
        point = d * radius
        length = field_length(radius)
        group.add(make_field_arrow(point, d * source_sign, length, color, opacity))
    return group


def make_2d_charge(sign):
    """A flat charge marker for Scene 1."""
    color = POS if sign > 0 else NEG
    circle = Circle(
        radius=CHARGE_R,
        fill_color=color,
        fill_opacity=1.0,
        stroke_width=0,
    )
    plus = MathTex("+", color=WHITE, font_size=40).move_to(circle)
    minus = MathTex("-", color=WHITE, font_size=40).move_to(circle)
    plus.set_opacity(1.0 if sign > 0 else 0.0)
    minus.set_opacity(0.0 if sign > 0 else 1.0)
    return VGroup(circle, plus, minus)


def coulomb_force_segments(r, q2_sign):
    """Return the (start, end) points of the force arrow on each charge.

    q2_sign animates smoothly from +1 to -1.
    Force on the left charge: direction -q2_sign.
    Force on the right charge: direction +q2_sign.
    Both arrows have the same length (Newton's third law).  In the
    attractive case the length is capped so the two arrows never overlap.
    """
    r = max(float(r), 0.2)
    base_len = force_length(r) * abs(q2_sign)
    segments = []

    for side in (-1, +1):
        charge_x = side * r / 2.0
        direction = (-q2_sign) if side == -1 else q2_sign
        length = base_len
        if q2_sign < 0:
            # Keep a visible gap between the two inward-pointing arrows.
            length = min(length, 0.38 * max(0.0, r - 2.0 * CHARGE_R))
        length = max(length, 0.02)

        start_x = charge_x + direction * (CHARGE_R + EDGE_BUFF)
        end_x = start_x + direction * length
        segments.append(
            (np.array([start_x, 0.0, 0.0]), np.array([end_x, 0.0, 0.0]))
        )
    return segments


def make_coulomb_arrow(start, end, opacity=1.0):
    """A single 2D force arrow for Coulomb's-law act."""
    arrow = Arrow(
        start=start,
        end=end,
        buff=0,
        color=FORCE,
        stroke_width=7,
        max_tip_length_to_length_ratio=0.35,
    )
    arrow.set_opacity(opacity)
    return arrow


def build_distance_guide(r, opacity=1.0):
    """Subtle dashed separation guide (line and ticks only)."""
    y = -2.15
    line = DashedLine(
        [-r / 2.0, y, 0],
        [r / 2.0, y, 0],
        color=GUIDE,
        dash_length=0.12,
        stroke_width=2,
    )
    tick_l = Line([-r / 2.0, y - 0.12, 0], [-r / 2.0, y + 0.12, 0],
                  color=GUIDE, stroke_width=2)
    tick_r = Line([r / 2.0, y - 0.12, 0], [r / 2.0, y + 0.12, 0],
                  color=GUIDE, stroke_width=2)
    group = VGroup(line, tick_l, tick_r)
    group.set_opacity(opacity)
    return group


def reveal_shell(shell, lag_ratio=0.06):
    """Reveal field samples one by one, growing each arrow from its tail."""
    anims = [
        AnimationGroup(
            FadeIn(g[0], scale=0.5),
            GrowFromPoint(g[1], point=g[0].get_center()),
        )
        for g in shell
    ]
    return LaggedStart(*anims, lag_ratio=lag_ratio)


def field_rotations(field_group):
    """Rotate every field arrow by 180 degrees about its own tail.

    A central field changes from E to -E everywhere when the source sign
    flips, so the tips must move to the opposite side of each sample point.
    ``field_group`` is a group of shells; each shell is a group of
    (sample dot, arrow) pairs.
    """
    rotations = []
    for shell in field_group:
        for g in shell:
            dot, arrow = g[0], g[1]
            tail = getattr(arrow, "arrow_tail", dot.get_center())
            d = getattr(arrow, "arrow_direction", None)
            if d is None:
                # Fallback for safety: the bounding-box centre of a
                # symmetric arrow lies on its axis.
                d = unit(arrow.get_center() - tail)
            axis = np.cross(d, UP)
            if np.linalg.norm(axis) < 1e-6:
                axis = np.cross(d, RIGHT)
            axis = unit(axis)
            rotations.append(
                Rotate(arrow, PI, axis=axis, about_point=tail)
            )
    return rotations


# ---------------------------------------------------------------------------
# Reusable rigs
# ---------------------------------------------------------------------------
class SourceRig:
    """A source charge with billboard + / - signs.

    The sign ValueTracker is shared with the test-charge rig so that the
    field and force vectors update at the same time as the source changes.
    """

    def __init__(self, scene, sign=1):
        self.scene = scene
        self.sign = ValueTracker(sign)
        color = POS if sign > 0 else NEG
        # NOTE: Surface subclasses ignore the generic ``color`` kwarg; the
        # fill must be set explicitly.
        self.sphere = Sphere(
            radius=SOURCE_R,
            resolution=(16, 16),
            fill_color=color,
            fill_opacity=1.0,
            checkerboard_colors=False,
        )
        self.sphere.set_stroke(width=0)

        self.plus = MathTex("+", color=WHITE, font_size=40)
        self.minus = MathTex("-", color=WHITE, font_size=40)
        for m in (self.plus, self.minus):
            m.move_to(ORIGIN)
            m.set_z_index(20)
            # Start hidden; each act fades the appropriate sign in.  These
            # must be added to the scene explicitly: registering a mobject
            # with ``add_fixed_orientation_mobjects`` does not add it, and
            # ``mob.animate`` is not an introducer animation.
            m.set_opacity(0.0)
        scene.add(self.plus, self.minus)

        scene.add_fixed_orientation_mobjects(self.plus, self.minus)
        self.mobjects = [self.sphere, self.plus, self.minus]


class TestChargeRig:
    """Small test charge plus the E and F vectors at its location.

    Only the position/size of the test charge and the positions of its
    labels are updated per frame.  The E/F arrows are the only rebuilt
    mobjects; this keeps the rest of the field static and efficient.

    E and F are drawn parallel but slightly offset vertically so that both
    remain visible even though a positive test charge makes them point in
    the same direction.  World-space UP projects almost vertically from
    the final camera angle, so the two arrows read as separate parallel
    vectors.  Their tails are still inside the test charge, so they read
    as acting at the same point.
    """

    SIDE_OFFSET = 0.09       # vertical separation between the E and F tails
    LABEL_OFFSET = 0.30      # extra clearance for the vector labels

    def __init__(self, scene, source_sign, sign=1, r=TEST_R_START):
        self.scene = scene
        self.source_sign = source_sign
        self.test_sign = ValueTracker(sign)
        self.r = ValueTracker(r)
        self.q0 = ValueTracker(1.0)
        self.e_opacity = ValueTracker(0.0)
        self.f_opacity = ValueTracker(0.0)

        color = POS if sign > 0 else NEG
        self.sphere = Sphere(
            radius=TEST_R,
            resolution=(10, 10),
            fill_color=color,
            fill_opacity=1.0,
            checkerboard_colors=False,
        )
        self.sphere.set_stroke(width=0)
        # Use lambdas (not bound methods) for updaters: Manim deep-copies
        # mobjects while preparing animations, and a bound method would drag
        # the whole Scene (including the renderer's thread lock) along with it.
        self.sphere.add_updater(lambda m: self._update_sphere(m))

        self.plus = MathTex("+", color=WHITE, font_size=18)
        self.minus = MathTex("-", color=WHITE, font_size=18)
        self.q0_label = MathTex("q_0", color=TEXT, font_size=28)
        # Signed label used when the test charge is negative in Scene 5.
        # It is a separate mobject (rather than retypesetting q0_label) so
        # the position updater can be shared and the swap is a clean fade.
        self.signed_label = MathTex("-q", color=NEG, font_size=28)
        for m in (self.plus, self.minus, self.q0_label, self.signed_label):
            m.set_z_index(20)
        self.plus.set_opacity(1.0 if sign > 0 else 0.0)
        self.minus.set_opacity(0.0 if sign > 0 else 1.0)
        self.signed_label.set_opacity(0.0)
        self.plus.add_updater(lambda m: self._update_plus_pos(m))
        self.minus.add_updater(lambda m: self._update_minus_pos(m))
        self.q0_label.add_updater(lambda m: self._update_q0_pos(m))
        self.signed_label.add_updater(
            lambda m: self._update_signed_label_pos(m)
        )
        # Add explicitly: add_fixed_orientation_mobjects only registers the
        # billboard transform, and ``mob.animate`` does not add mobjects to
        # the scene (it is not an introducer animation).
        scene.add(self.plus, self.minus, self.q0_label, self.signed_label)
        scene.add_fixed_orientation_mobjects(
            self.plus, self.minus, self.q0_label, self.signed_label
        )

        self.pair = always_redraw(self._build_pair)

        self.e_label = MathTex(r"\vec{E}", color=FIELD_HI, font_size=40)
        self.f_label = MathTex(r"\vec{F}", color=FORCE, font_size=40)
        for m in (self.e_label, self.f_label):
            m.set_z_index(20)
            m.set_opacity(0.0)
        self.e_label.add_updater(lambda m: self._update_e_label_pos(m))
        self.f_label.add_updater(lambda m: self._update_f_label_pos(m))
        scene.add(self.e_label, self.f_label)
        scene.add_fixed_orientation_mobjects(self.e_label, self.f_label)

        self.mobjects = [
            self.sphere,
            self.plus,
            self.minus,
            self.q0_label,
            self.signed_label,
            self.pair,
            self.e_label,
            self.f_label,
        ]

    # -- geometry ---------------------------------------------------------
    def _point(self):
        return TEST_DIR * self.r.get_value()

    def _e_geometry(self):
        rr = self.r.get_value()
        s = self.source_sign.get_value()
        start = TEST_DIR * rr + TEST_DIR * s * (TEST_R + 0.02)
        start = start + UP * self.SIDE_OFFSET
        return start, TEST_DIR * s, field_length(rr)

    def _f_geometry(self):
        rr = self.r.get_value()
        s = self.source_sign.get_value()
        ts = self.test_sign.get_value()
        q = self.q0.get_value()
        start = TEST_DIR * rr + TEST_DIR * s * ts * (TEST_R + 0.02)
        start = start - UP * self.SIDE_OFFSET
        return start, TEST_DIR * s * ts, F_SCALE * field_length(rr) * q

    def _update_sphere(self, m):
        scale = 0.35 + 0.65 * self.q0.get_value()
        m.scale_to_fit_height(2.0 * TEST_R * scale)
        m.move_to(self._point())

    def _update_plus_pos(self, m):
        m.move_to(self._point())

    def _update_minus_pos(self, m):
        m.move_to(self._point())

    def _update_q0_pos(self, m):
        # Keep the label clear of the E/F vectors, which point radially
        # outward (up-right on screen) for a positive source.
        m.move_to(self._point() + DOWN * 0.34 + RIGHT * 0.26)

    def _update_signed_label_pos(self, m):
        # For a negative test charge, F points inward (down-left on
        # screen) and E points outward (up-right).  Put "-q" on the
        # screen-perpendicular up-left side so it clears both arrows.
        # The OUT component brings the billboard slightly toward the
        # camera so the sphere cannot occlude it.
        m.move_to(
            self._point() + LEFT * 0.23 + DOWN * 0.24 + OUT * 0.35
        )

    def _update_e_label_pos(self, m):
        start, d, length = self._e_geometry()
        m.move_to(start + d * length + UP * self.LABEL_OFFSET)

    def _update_f_label_pos(self, m):
        start, d, length = self._f_geometry()
        m.move_to(start + d * length - UP * self.LABEL_OFFSET)

    # -- vectors ----------------------------------------------------------
    def _build_pair(self):
        s = self.source_sign.get_value()
        ts = self.test_sign.get_value()
        q = self.q0.get_value()

        e_arrow = VGroup()
        f_arrow = VGroup()

        if abs(s) > 0.02 and self.e_opacity.get_value() > 0.01:
            start, d, length = self._e_geometry()
            e_arrow = make_arrow3d(
                start,
                d,
                length,
                color=FIELD_HI,
                thickness=0.028,
                tip_height=0.18,
                tip_radius=0.085,
                opacity=self.e_opacity.get_value() * abs(s),
            )

        if (
            abs(s) > 0.02
            and abs(ts) > 0.02
            and q > 0.01
            and self.f_opacity.get_value() > 0.01
        ):
            start, d, length = self._f_geometry()
            f_arrow = make_arrow3d(
                start,
                d,
                length,
                color=FORCE,
                thickness=0.040,
                tip_height=min(0.12, 0.45 * max(length, 0.001)),
                tip_radius=min(0.075, 0.30 * max(length, 0.001)),
                opacity=self.f_opacity.get_value()
                * abs(s)
                * min(1.0, 2.0 * q),
            )

        return VGroup(e_arrow, f_arrow)


# ---------------------------------------------------------------------------
# Main scene
# ---------------------------------------------------------------------------
class ElectricFieldLecture(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(**CAM_2D)

        self.next_section("1_coulomb")
        self.scene_1_coulomb()

        self.next_section("2_field")
        self.scene_2_field()

        self.next_section("3_test_charge")
        self.scene_3_test_charge()

        self.next_section("4_source_sign")
        self.scene_4_source_sign()

        self.next_section("5_attraction_repulsion")
        self.scene_5_attraction_repulsion()

        self.next_section("6_field_intensity")
        self.scene_6_field_intensity()

    # -- generic helpers --------------------------------------------------
    def unfix_mobjects(self, *mobjects):
        """Drop camera bookkeeping for mobjects that leave the scene.

        ``ThreeDCamera`` keeps its own dictionaries of billboard / fixed
        mobjects.  Entries are not removed when the mobject is faded out,
        so they would keep being transformed every frame for the rest of
        the lecture.
        """
        for m in mobjects:
            for sub in m.get_family():
                self.camera.fixed_orientation_mobjects.pop(sub, None)
                self.camera.fixed_in_frame_mobjects.discard(sub)

    def fade_mobjects(self, *mobjects, run_time=0.8):
        for m in mobjects:
            m.clear_updaters()
        self.play(*[FadeOut(m) for m in mobjects], run_time=run_time)
        self.unfix_mobjects(*mobjects)

    def show_motion_note(
        self,
        text="motion illustrative  |  speed is not field strength",
    ):
        note = Text(
            text,
            font="Latin Modern Roman",
            font_size=24,
            color=TEXT_MUTED,
        )
        note.to_edge(DOWN, buff=0.45)
        note.set_opacity(0.0)
        self.add_fixed_in_frame_mobjects(note)
        self.play(note.animate.set_opacity(1.0), run_time=T["s3_note_in"])
        return note

    def remove_field_near(self, direction, angle=14 * DEGREES):
        """Open a gap in the outer field so the test charge can move through."""
        if not hasattr(self, "outer_field"):
            return
        to_remove = []
        for g in self.outer_field:
            d = unit(g[0].get_center())
            if np.dot(d, direction) > np.cos(angle):
                to_remove.append(g)
        if to_remove:
            self.play(*[FadeOut(g) for g in to_remove], run_time=0.6)

    # ===================================================================
    # Scene 1 - Coulomb's law: force vectors only
    # ===================================================================
    def scene_1_coulomb(self):
        self.set_camera_orientation(**CAM_2D)

        r = ValueTracker(R_START)
        q2_sign = ValueTracker(1.0)
        arrow_opacity = ValueTracker(0.0)
        guide_opacity = ValueTracker(0.0)

        q1 = make_2d_charge(+1)
        q2 = make_2d_charge(+1)
        q1.add_updater(lambda m: m.move_to([-r.get_value() / 2.0, 0, 0]))
        q2.add_updater(lambda m: m.move_to([r.get_value() / 2.0, 0, 0]))

        def update_q2(m):
            s = q2_sign.get_value()
            t = (1.0 - s) / 2.0
            col = interpolate_color(ManimColor(POS), ManimColor(NEG), t)
            m[0].set_fill(col, opacity=1.0)
            m[0].set_stroke(width=0)
            m[1].set_opacity(max(0.0, s))
            m[2].set_opacity(max(0.0, -s))

        q2.add_updater(update_q2)

        def force_arrows():
            segs = coulomb_force_segments(r.get_value(), q2_sign.get_value())
            op = arrow_opacity.get_value() * min(
                1.0, abs(q2_sign.get_value()) * 2.0
            )
            return VGroup(*[make_coulomb_arrow(a, b, op) for a, b in segs])

        arrows = always_redraw(force_arrows)

        # The F labels are static TeX; only their positions and opacity are
        # updated.  Rebuilding MathTex every frame would be very expensive.
        f_labels = VGroup(
            MathTex(r"\vec{F}", color=FORCE, font_size=38),
            MathTex(r"\vec{F}", color=FORCE, font_size=38),
        )
        f_labels.set_opacity(0.0)

        def update_f_labels(m):
            segs = coulomb_force_segments(r.get_value(), q2_sign.get_value())
            op = arrow_opacity.get_value() * min(
                1.0, abs(q2_sign.get_value()) * 2.0
            )
            for (a, b), lab, side in zip(segs, m, (-1, 1)):
                lab.move_to(
                    [(a[0] + b[0]) / 2.0, 0.42 if side == -1 else -0.42, 0]
                )
                lab.set_opacity(op)

        f_labels.add_updater(update_f_labels)

        distance = always_redraw(
            lambda: build_distance_guide(r.get_value(), guide_opacity.get_value())
        )
        r_label = MathTex("r", color=GUIDE, font_size=32)
        r_label.move_to([0, -2.45, 0])
        r_label.set_opacity(0.0)

        def update_r_label(m):
            m.set_opacity(guide_opacity.get_value())

        r_label.add_updater(update_r_label)

        # No field vectors or field lines appear in this act.
        self.play(
            FadeIn(q1, shift=UP * 0.2),
            FadeIn(q2, shift=UP * 0.2),
            run_time=T["s1_intro"],
        )
        self.add(arrows, distance, f_labels, r_label)
        self.play(
            arrow_opacity.animate.set_value(1.0),
            guide_opacity.animate.set_value(1.0),
            run_time=T["s1_arrows"],
        )
        self.wait(T["s1_hold"])

        # Like charges repel: separation grows, force arrows shorten.
        self.play(
            r.animate.set_value(R_REPEL_END),
            run_time=T["s1_repel"],
            rate_func=ease_in_sine,
        )
        self.wait(T["s1_hold"])

        # Smoothly change the right charge through neutral to negative.
        # At q2 = 0 the force vanishes; at q2 < 0 it reverses.
        self.play(
            q2_sign.animate.set_value(-1.0),
            run_time=T["s1_flip"],
            rate_func=smooth,
        )
        self.wait(T["s1_hold"])

        # Unlike charges attract: separation shrinks, arrows grow.
        self.play(
            r.animate.set_value(R_ATTRACT_END),
            run_time=T["s1_attract"],
            rate_func=ease_in_sine,
        )
        self.wait(T["s1_end_hold"])

        self.fade_mobjects(
            q1, q2, arrows, distance, f_labels, r_label,
            run_time=T["s1_out"],
        )

    # ===================================================================
    # Scene 2 - the field exists throughout 3D space
    # ===================================================================
    def scene_2_field(self):
        # Introduce the single source charge while still in the front view:
        # the sphere looks like a red disc, so the following camera orbit is
        # what reveals its depth.  This avoids a long empty-screen transition.
        source = SourceRig(self, +1)
        self.add(source.sphere)
        self.play(
            FadeIn(source.sphere, scale=0.55),
            source.plus.animate.set_opacity(1.0),
            run_time=T["s2_source"],
        )
        self.move_camera(**CAM_3D_IN, run_time=T["s2_orbit_in"])
        self.wait(0.3)

        inner = make_field_shell(FIELD_INNER_R, FIELD_INNER_N, +1)
        outer = make_field_shell(FIELD_OUTER_R, FIELD_OUTER_N, +1)

        self.play(reveal_shell(inner, lag_ratio=0.07), run_time=T["s2_inner"])
        self.wait(0.4)
        self.play(reveal_shell(outer, lag_ratio=0.05), run_time=T["s2_outer"])
        self.wait(T["s2_hold"])

        # A slow orbit provides the depth cue: the samples fill space, not
        # a single plane.
        self.move_camera(**CAM_3D_REVEAL, run_time=T["s2_orbit"])
        self.wait(T["s2_end_hold"])

        self.source_rig = source
        self.field_group = VGroup(inner, outer)
        self.inner_field = inner
        self.outer_field = outer

    # ===================================================================
    # Scene 3 - test charge, E and F at one point
    # ===================================================================
    def scene_3_test_charge(self):
        # Open a gap where the test charge will move through the outer shell.
        self.remove_field_near(TEST_DIR, angle=15 * DEGREES)

        test = TestChargeRig(self, self.source_rig.sign, sign=+1, r=TEST_R_START)
        self.add(test.sphere, test.pair)
        self.play(
            FadeIn(test.sphere, scale=0.5),
            FadeIn(test.plus),
            FadeIn(test.q0_label),
            # Dim the background field so the highlighted E/F vectors read
            # clearly; the field is still visible for context.
            self.field_group.animate.set_opacity(0.45),
            run_time=T["s3_test_in"],
        )
        self.wait(0.4)

        # Highlight E first, then F.  Both point outward for a positive
        # source and a positive test charge.
        self.play(
            test.e_opacity.animate.set_value(1.0),
            test.e_label.animate.set_opacity(1.0),
            run_time=T["s3_E"],
        )
        self.wait(0.4)
        self.play(
            test.f_opacity.animate.set_value(1.0),
            test.f_label.animate.set_opacity(1.0),
            run_time=T["s3_F"],
        )
        self.wait(T["s3_hold"])

        note = self.show_motion_note()

        # Illustrative acceleration from rest.  E and F shrink as 1/r^2,
        # while the charge speeds up.  This is deliberately not a claim
        # that speed equals field strength.
        self.play(
            test.r.animate.set_value(TEST_R_END),
            run_time=T["s3_motion"],
            rate_func=ease_in_sine,
        )
        self.wait(T["s3_end_hold"])
        self.play(FadeOut(note), run_time=T["s3_note_out"])
        self.unfix_mobjects(note)

        self.test_rig = test

    # ===================================================================
    # Scene 4 - source sign flip reverses the field
    # ===================================================================
    def scene_4_source_sign(self):
        test = self.test_rig
        source = self.source_rig

        # Fade the vector labels while the vectors themselves flip through
        # zero length; this avoids labels jumping across the charge.
        self.play(
            FadeOut(test.e_label),
            FadeOut(test.f_label),
            run_time=T["s4_labels_out"],
        )

        rotations = field_rotations(self.field_group)
        self.play(
            source.sign.animate.set_value(-1.0),
            source.sphere.animate.set_color(NEG),
            source.plus.animate.set_opacity(0.0),
            source.minus.animate.set_opacity(1.0),
            *rotations,
            run_time=T["s4_flip"],
            rate_func=smooth,
        )

        self.play(
            FadeIn(test.e_label),
            FadeIn(test.f_label),
            run_time=T["s4_labels_in"],
        )
        self.wait(T["s4_hold"])

    # ===================================================================
    # Scene 5 - attraction and repulsion
    # ===================================================================
    def scene_5_attraction_repulsion(self):
        # Clear the previous act.
        self.fade_mobjects(
            *self.test_rig.mobjects,
            *self.source_rig.mobjects,
            self.field_group,
            run_time=T["s5_setup"],
        )
        self.wait(0.3)

        # Fresh positive source and outward field.  The field is dimmed
        # once, here, and then never touched again: the source's field must
        # not appear to react to the test charge's sign or motion.  Dimming
        # also lets the highlighted E and F vectors read clearly.
        source = SourceRig(self, +1)
        self.add(source.sphere)

        # Name the source so the "+Q" in the narration is explicit.
        source_label = MathTex("+Q", color=POS, font_size=30)
        source_label.move_to(LEFT * 0.62 + DOWN * 0.80)
        source_label.set_z_index(20)
        self.add(source_label)
        self.add_fixed_orientation_mobjects(source_label)

        inner = make_field_shell(
            FIELD_INNER_R, FIELD_INNER_N, +1, opacity=0.40
        )
        outer = make_field_shell(
            FIELD_OUTER_R,
            FIELD_OUTER_N,
            +1,
            exclude_dirs=[TEST_DIR],
            opacity=0.40,
        )
        field = VGroup(inner, outer)
        self.add(field)

        self.play(
            FadeIn(source.sphere, scale=0.6),
            source.plus.animate.set_opacity(1.0),
            FadeIn(source_label),
            FadeIn(field),
            run_time=T["s5_setup"],
        )
        self.wait(0.4)

        test = TestChargeRig(self, source.sign, sign=+1, r=TEST_R_START)
        self.add(test.sphere, test.pair)
        self.play(
            FadeIn(test.sphere, scale=0.5),
            FadeIn(test.plus),
            FadeIn(test.q0_label),
            test.e_opacity.animate.set_value(1.0),
            test.f_opacity.animate.set_value(1.0),
            test.e_label.animate.set_opacity(1.0),
            test.f_label.animate.set_opacity(1.0),
            run_time=T["s5_setup"],
        )
        self.wait(T["s5_like_hold"])

        # Like charges repel: a short outward drift.
        note = self.show_motion_note()
        self.play(
            test.r.animate.set_value(TEST_R_LIKE_END),
            run_time=T["s5_out"],
            rate_func=ease_in_sine,
        )
        self.play(FadeOut(note), run_time=0.4)
        self.unfix_mobjects(note)
        self.wait(0.8)

        # Change the test charge to negative.  E stays outward; F flips.
        self.play(
            FadeOut(test.f_label),
            test.f_opacity.animate.set_value(0.0),
            run_time=T["s5_flip_out"],
        )
        self.play(
            test.test_sign.animate.set_value(-1.0),
            test.sphere.animate.set_color(NEG),
            test.plus.animate.set_opacity(0.0),
            test.minus.animate.set_opacity(1.0),
            run_time=T["s5_flip"],
            rate_func=smooth,
        )
        self.play(
            test.f_opacity.animate.set_value(1.0),
            FadeIn(test.f_label),
            # The sphere now carries a minus sign; swap the q0 label for
            # an explicitly signed "-q" label.
            test.q0_label.animate.set_opacity(0.0),
            test.signed_label.animate.set_opacity(1.0),
            run_time=T["s5_flip_in"],
        )
        self.wait(T["s5_hold"])

        # The field at the test charge is produced by +Q alone.  Say this
        # explicitly while both vectors are on screen: flipping the test
        # charge changed F, not E.
        source_note = Text(
            "E depends only on the source +Q",
            font="Latin Modern Roman",
            font_size=24,
            color=TEXT_MUTED,
        )
        source_note.to_edge(UP, buff=0.35)
        source_note.set_opacity(0.0)
        self.add_fixed_in_frame_mobjects(source_note)
        self.play(
            source_note.animate.set_opacity(1.0),
            run_time=T["s5_caption_in"],
        )

        # F = qE with q < 0.  Colour q with the negative-charge colour and
        # keep F/E matched to their arrows so the formula can be read
        # directly against the scene.
        relation_line1 = MathTex(
            r"\vec{F}", "=", "q", r"\vec{E}",
            font_size=48,
            color=TEXT,
            substrings_to_isolate=[r"\vec{F}", "q", r"\vec{E}"],
            tex_to_color_map={
                r"\vec{F}": FORCE,
                "q": NEG,
                r"\vec{E}": FIELD,
            },
        )
        relation_line2 = MathTex(
            "q", "<", "0", r"\;\Rightarrow\;",
            r"\vec{F}", r"\text{ opposite }", r"\vec{E}",
            font_size=32,
            color=TEXT,
            substrings_to_isolate=["q", "0", r"\vec{F}", r"\vec{E}"],
            tex_to_color_map={
                "q": NEG,
                "0": NEG,
                r"\vec{F}": FORCE,
                r"\vec{E}": FIELD,
            },
        )
        relation = VGroup(relation_line1, relation_line2).arrange(
            DOWN, buff=0.18
        )
        relation_panel = RoundedRectangle(
            corner_radius=0.12,
            width=relation.width + 0.9,
            height=relation.height + 0.5,
            fill_color=PANEL,
            fill_opacity=0.97,
            stroke_color=BORDER,
            stroke_width=1.5,
        )
        relation_panel.to_edge(DOWN, buff=0.28)
        relation.move_to(relation_panel.get_center())
        relation_panel.set_opacity(0.0)
        relation.set_opacity(0.0)
        self.add_fixed_in_frame_mobjects(relation_panel, relation)
        self.play(
            relation_panel.animate.set_opacity(1.0),
            relation.animate.set_opacity(1.0),
            run_time=T["s5_relation_in"],
        )
        self.wait(T["s5_relation_hold"])

        # Clear the formula before the motion note (both use the bottom
        # of the frame).  Keep the "E depends only on +Q" caption up
        # through the motion so the growing E arrow is not mistaken for
        # the test charge altering the source's field.
        self.play(
            FadeOut(relation_panel),
            FadeOut(relation),
            run_time=T["s5_relation_out"],
        )
        self.unfix_mobjects(relation_panel, relation)

        # Unlike charges attract: a visible inward drift.  The motion is
        # along F, which points opposite to E for a negative test charge.
        note = self.show_motion_note(
            "motion illustrative  |  acceleration follows F"
        )
        self.play(
            test.r.animate.set_value(TEST_R_UNLIKE_END),
            run_time=T["s5_in"],
            rate_func=ease_in_sine,
        )
        self.play(
            FadeOut(note),
            FadeOut(source_note),
            run_time=0.4,
        )
        self.unfix_mobjects(note, source_note)
        self.wait(T["s5_end_hold"])

        self.source_rig = source
        self.field_group = field
        self.test_rig = test

    # ===================================================================
    # Scene 6 - electric field intensity
    # ===================================================================
    def scene_6_field_intensity(self):
        test = self.test_rig
        source = self.source_rig

        # Return to a positive test charge at the reference point.
        self.play(
            FadeOut(test.f_label),
            test.f_opacity.animate.set_value(0.0),
            run_time=T["s6_reset_out"],
        )
        self.play(
            test.test_sign.animate.set_value(1.0),
            test.sphere.animate.set_color(POS),
            test.plus.animate.set_opacity(1.0),
            test.minus.animate.set_opacity(0.0),
            # Restore the neutral q0 label now that the test charge is
            # positive again.
            test.q0_label.animate.set_opacity(1.0),
            test.signed_label.animate.set_opacity(0.0),
            test.r.animate.set_value(TEST_R_START),
            run_time=T["s6_reset"],
            rate_func=smooth,
        )
        self.play(
            test.f_opacity.animate.set_value(1.0),
            FadeIn(test.f_label),
            run_time=T["s6_reset_in"],
        )
        self.wait(0.5)

        # Highlight the force vector.
        rr = test.r.get_value()
        f_len = F_SCALE * field_length(rr)
        f_start = (
            TEST_DIR * rr
            + TEST_DIR * (TEST_R + 0.02)
            - UP * TestChargeRig.SIDE_OFFSET
        )
        f_hi = make_arrow3d(
            f_start,
            TEST_DIR,
            f_len,
            color=FORCE_HI,
            thickness=0.055,
            tip_height=min(0.16, 0.45 * f_len),
            tip_radius=min(0.10, 0.30 * f_len),
            opacity=1.0,
        )
        self.play(FadeIn(f_hi, scale=1.05), run_time=T["s6_highlight_in"])
        self.wait(T["s6_highlight_hold"])
        self.play(FadeOut(f_hi), run_time=T["s6_highlight_out"])

        # Stage 1: finite test charge.
        stage1 = MathTex(
            "E", "=", r"\frac{F}{q_0}",
            font_size=56, color=TEXT,
            substrings_to_isolate=["E", "F"],
            tex_to_color_map={"E": FIELD, "F": FORCE},
        )

        # Stage 2: insert the limit.
        stage2 = MathTex(
            "E", "=", r"\lim_{q_0 \to 0}", r"\frac{F}{q_0}",
            font_size=56, color=TEXT,
            substrings_to_isolate=["E", "F"],
            tex_to_color_map={"E": FIELD, "F": FORCE},
        )

        # Stage 3: final vector notation.
        stage3 = MathTex(
            r"\vec{E}", "=", r"\lim_{q_0 \to 0}", r"\frac{\vec{F}}{q_0}",
            font_size=56, color=TEXT,
            substrings_to_isolate=[r"\vec{E}", r"\vec{F}"],
            tex_to_color_map={r"\vec{E}": FIELD, r"\vec{F}": FORCE},
        )

        panel = RoundedRectangle(
            corner_radius=0.12,
            width=stage3.width + 0.9,
            height=stage3.height + 0.5,
            fill_color=PANEL,
            fill_opacity=0.97,
            stroke_color=BORDER,
            stroke_width=1.5,
        )
        panel.to_edge(DOWN, buff=0.30)
        stage1.move_to(panel.get_center())
        stage2.move_to(panel.get_center())
        stage3.move_to(panel.get_center())

        self.add_fixed_in_frame_mobjects(panel, stage1)
        self.play(FadeIn(panel), FadeIn(stage1), run_time=T["s6_formula_in"])
        self.wait(T["s6_formula_hold"])

        # q0 -> 0: the test charge and force arrow shrink while E stays.
        self.play(
            FadeOut(test.plus),
            FadeOut(test.q0_label),
            test.q0.animate.set_value(0.05),
            run_time=T["s6_shrink"],
            rate_func=smooth,
        )
        self.unfix_mobjects(test.plus, test.q0_label)
        self.wait(0.5)

        # Insert the limit notation.
        stage2.set_opacity(0.0)
        self.add_fixed_in_frame_mobjects(stage2)
        self.play(
            FadeOut(stage1),
            stage2.animate.set_opacity(1.0),
            run_time=T["s6_stage"],
        )
        self.wait(T["s6_stage_hold"])

        # Final vector form.
        stage3.set_opacity(0.0)
        self.add_fixed_in_frame_mobjects(stage3)
        self.play(
            FadeOut(stage2),
            stage3.animate.set_opacity(1.0),
            run_time=T["s6_stage"],
        )

        # End with the expression clearly visible.  No fade-out.
        self.wait(T["s6_final_hold"])
