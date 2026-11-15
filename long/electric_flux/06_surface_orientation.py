"""Scene 6 — theta is measured between D and the surface normal."""

from manim import *
from ef_common import *


class SurfaceOrientation(Scene):
    def construct(self):
        head = header("Lecture 2 · Surface Orientation", "The Angle That Matters")
        self.play(FadeIn(head, shift=DOWN * 0.12), run_time=0.8)

        center = v(0, 0.45)
        d_len = 1.75

        # Fixed uniform field lines, all pointing to the right.
        field = uniform_field(
            [center[1] - 1.35, center[1] - 0.65, center[1] + 0.65, center[1] + 1.35],
            -4.55,
            3.85,
            color=FIELD,
            stroke_width=2.1,
            opacity=0.55,
        )
        self.play(
            LaggedStart(*[GrowArrow(a) for a in field], lag_ratio=0.08),
            run_time=1.3,
        )

        # The rotating sheet and its normal.
        theta = ValueTracker(0.0)

        def sheet():
            return make_sheet(
                center,
                height=3.0,
                width=0.56,
                angle=theta.get_value(),
                fill_opacity=0.18,
            )

        def normal():
            return normal_arrow(
                center,
                rot2(RIGHT, theta.get_value()),
                length=d_len,
                color=NORMAL,
                show_label=False,
            )

        surface = always_redraw(sheet)
        normal_arrow_m = always_redraw(normal)

        normal_label = math(r"\hat{a}_N", 29, NORMAL)
        def place_normal_label(m):
            d = rot2(RIGHT, theta.get_value())
            m.move_to(center + d * (d_len + 0.28))
        normal_label.add_updater(place_normal_label)
        place_normal_label(normal_label)

        # The D reference vector at the surface point.
        d_arrow = field_arrow(
            center,
            center + RIGHT * d_len,
            color=D_COLOR,
            stroke_width=3.2,
            tip_length=0.19,
        )
        d_label = math(r"\vec D", 33, D_COLOR).move_to(
            center + RIGHT * (d_len + 0.24) + UP * 0.55
        )

        # The projection of D onto the normal: a soft highlight plus the
        # perpendicular drop from the tip of D.
        def projection():
            th = theta.get_value()
            length = d_len * max(np.cos(th), 0.0)
            if length < 0.02:
                return VGroup()
            return Line(
                center,
                center + rot2(RIGHT, th) * length,
                color=NORMAL,
                stroke_width=8,
                stroke_opacity=0.30,
            )

        def drop():
            th = theta.get_value()
            if th < 0.06 or th > PI / 2 - 0.06:
                return VGroup()
            d_tip = center + RIGHT * d_len
            p_tip = center + rot2(RIGHT, th) * (d_len * np.cos(th))
            return DashedLine(
                d_tip,
                p_tip,
                color=NORMAL_SOFT,
                stroke_width=1.7,
                dash_length=0.08,
            )

        projection_m = always_redraw(projection)
        drop_m = always_redraw(drop)

        # Arc and label for theta, from D toward the normal.
        def arc():
            th = theta.get_value()
            return Arc(
                radius=0.62,
                start_angle=0.0,
                angle=max(th, 0.002),
                arc_center=center,
                color=RUST,
                stroke_width=2.3,
            )

        arc_m = always_redraw(arc)
        theta_label = math(r"\theta", 29, RUST)
        def place_theta_label(m):
            th = theta.get_value()
            m.move_to(center + 0.91 * radial_dir(th / 2))
            m.set_opacity(0.0 if th < 0.04 else min(1.0, (th - 0.04) / 0.12))
        theta_label.add_updater(place_theta_label)
        place_theta_label(theta_label)

        # Live angle readout in the upper-right, away from the artwork.
        live_angle = VGroup(
            math(r"\theta =", 27, RUST),
            DecimalNumber(
                0,
                num_decimal_places=0,
                unit=r"^\circ",
                font_size=28,
                color=RUST,
            ),
        ).arrange(RIGHT, buff=0.10)
        live_angle.move_to(v(5.35, 2.18))
        live_angle[1].add_updater(
            lambda m: m.set_value(theta.get_value() / DEGREES)
        )

        # Formula for the normal component.
        component = formula_card(
            r"D_N = D\cos\theta",
            size=42,
            color=INK,
            cap="normal component of D",
        ).move_to(v(0, -2.85))

        self.add(drop_m)
        self.play(
            FadeIn(surface),
            FadeIn(d_arrow),
            FadeIn(d_label),
            FadeIn(projection_m),
            FadeIn(normal_arrow_m),
            FadeIn(normal_label),
            FadeIn(arc_m),
            FadeIn(theta_label),
            FadeIn(live_angle),
            run_time=1.0,
        )
        self.play(FadeIn(component, shift=UP * 0.05), run_time=0.8)

        # Case 1: D along the normal -> theta = 0.  Keep every statement in
        # terms of the normal, never the surface plane.
        case1 = math(
            r"\vec D \text{ along } \hat{a}_N:\quad \theta=0^\circ,\ \text{maximum flux}",
            size=27,
        ).move_to(v(0, -1.78))
        self.play(FadeIn(case1, shift=UP * 0.06), run_time=0.7)
        self.wait(3.0)

        # Case 2: intermediate angle to the normal.
        self.play(theta.animate.set_value(55 * DEGREES), run_time=3.0)
        case2 = math(
            r"\vec D \text{ tilted from } \hat{a}_N:\quad \theta=55^\circ,\ \text{partial flux}",
            size=27,
        ).move_to(v(0, -1.78))
        self.play(Transform(case1, case2), run_time=0.7)
        self.wait(2.2)

        # Case 3: D perpendicular to the normal -> theta = 90.
        self.play(theta.animate.set_value(90 * DEGREES), run_time=3.0)
        case3 = math(
            r"\vec D \perp \hat{a}_N:\quad \theta=90^\circ,\ \text{zero flux}",
            size=27,
        ).move_to(v(0, -1.78))
        self.play(Transform(case1, case3), run_time=0.7)
        self.wait(3.6)

        # Emphasise that the projection has vanished.
        self.play(
            Indicate(d_arrow, color=D_COLOR, scale_factor=1.03),
            Indicate(surface, color=RUST_SOFT, scale_factor=1.03),
            run_time=1.3,
        )
        self.wait(1.4)
