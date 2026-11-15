"""Scene 8 — an open sheet becomes a closed surface around a charge."""

from manim import *
from ef_common import *


class OpenAndClosedSurfaces(Scene):
    def construct(self):
        head = header("Lecture 2 · Open and Closed Surfaces", "Inside and Outside")
        self.play(FadeIn(head, shift=DOWN * 0.12), run_time=0.8)

        center = v(0, 0.12)

        # ------------------------------------------------------------------
        # Open rectangular surface in a uniform field
        # ------------------------------------------------------------------
        open_sheet = make_plane(
            center,
            RIGHT * 4.35,
            UP * 2.35,
            fill_opacity=0.16,
            stroke_width=2.6,
        )
        open_field = uniform_field(
            [-0.82, 0.0, 0.82],
            -4.25,
            4.05,
            color=FIELD,
            stroke_width=2.5,
        )
        open_label = txt("open surface", 24, SURFACE_DARK, "MEDIUM").move_to(
            v(0, -1.58)
        )
        open_note = caption("the field crosses a single sheet", 20).move_to(
            v(0, -2.12)
        )

        self.play(FadeIn(open_sheet, scale=0.96), FadeIn(open_label), run_time=0.9)
        self.play(
            LaggedStart(
                *[GrowArrow(a) for a in open_field],
                lag_ratio=0.10,
            ),
            run_time=1.5,
        )
        self.play(FadeIn(open_note, shift=UP * 0.05), run_time=0.5)
        self.wait(2.4)

        # ------------------------------------------------------------------
        # Close the surface: it becomes a sphere around a point charge
        # ------------------------------------------------------------------
        sphere = make_sphere(center, radius=1.82, fill_opacity=0.08)
        closed_label = txt(
            "closed surface", 24, SURFACE_DARK, "MEDIUM"
        ).move_to(v(0, -2.06))
        closed_note = caption(
            "the field crosses from inside to outside", 20
        ).move_to(v(0, -2.60))

        self.play(FadeOut(open_field), FadeOut(open_note), run_time=0.7)
        self.play(
            ReplacementTransform(open_sheet, sphere),
            Transform(open_label, closed_label),
            run_time=1.5,
        )
        self.wait(0.6)

        charge = make_charge(0.30, +1).move_to(center)
        self.play(FadeIn(charge, scale=0.55), run_time=0.6)
        self.play(FadeIn(closed_note, shift=UP * 0.05), run_time=0.5)

        radial = radial_field(
            center,
            0.46,
            2.46,
            n=8,
            sign=+1,
            start_angle=PI / 8,
            color=FIELD,
            stroke_width=2.6,
        )
        crossings = VGroup(
            *[
                Dot(
                    center + radial_dir(PI / 8 + TAU * k / 8) * 1.82,
                    radius=0.045,
                    color=NORMAL,
                )
                for k in range(8)
            ]
        )

        self.play(
            LaggedStart(
                *[GrowArrow(a) for a in radial],
                lag_ratio=0.055,
            ),
            FadeIn(crossings, scale=0.7),
            run_time=2.2,
        )
        self.wait(1.4)

        # A single outward normal makes the positive side explicit.
        normal = field_arrow(
            center + UP * 1.82,
            center + UP * 2.18,
            NORMAL,
            2.5,
            0.12,
        )
        normal_label = math(r"\hat{a}_N", 26, NORMAL).move_to(center + UP * 2.42)
        normal_note = small_note("outward normal: positive side", 18, NORMAL).move_to(
            v(3.55, 1.60)
        )
        self.play(
            GrowArrow(normal),
            FadeIn(normal_label),
            FadeIn(normal_note, shift=LEFT * 0.05),
            run_time=0.8,
        )
        self.wait(4.0)

        self.play(
            Indicate(sphere, color=SURFACE_DARK, scale_factor=1.015),
            run_time=1.2,
        )
        self.wait(1.5)
