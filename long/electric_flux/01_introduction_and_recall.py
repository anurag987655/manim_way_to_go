"""Scene 1 — recall the electric field, then ask the flux question."""

from manim import *
from ef_common import *


class IntroductionAndRecall(Scene):
    def construct(self):
        head = header("Electromagnetism · Lecture 2", "Electric Flux & Flux Density")
        self.play(FadeIn(head, shift=DOWN * 0.12), run_time=0.8)

        # ------------------------------------------------------------------
        # Positive and negative point charges with their radial fields
        # ------------------------------------------------------------------
        plus_pos = v(-3.0, 0.25)
        minus_pos = v(3.0, 0.25)

        plus = make_charge(0.38, +1).move_to(plus_pos)
        plus_label = math("+Q", 31, POS).next_to(plus, DOWN, buff=0.18)

        minus = make_charge(0.38, -1).move_to(minus_pos)
        minus_label = math("-Q", 31, NEG).next_to(minus, DOWN, buff=0.18)

        plus_field = radial_field(
            plus_pos,
            0.56,
            2.45,
            n=8,
            sign=+1,
            start_angle=PI / 8,
            color=FIELD,
            stroke_width=2.7,
        )
        minus_field = radial_field(
            minus_pos,
            0.56,
            2.45,
            n=8,
            sign=-1,
            start_angle=PI / 8,
            color=FIELD,
            stroke_width=2.7,
        )

        plus_caption = caption("field points away", 20).move_to(v(-3.0, -1.90))
        minus_caption = caption("field terminates on charge", 20).move_to(
            v(3.0, -1.90)
        )

        self.play(FadeIn(plus, scale=0.85), FadeIn(plus_label), run_time=0.6)
        self.play(
            LaggedStart(
                *[GrowArrow(a) for a in plus_field],
                lag_ratio=0.055,
            ),
            run_time=2.2,
        )
        self.play(FadeIn(plus_caption, shift=UP * 0.08), run_time=0.5)
        self.wait(1.1)

        self.play(FadeIn(minus, scale=0.85), FadeIn(minus_label), run_time=0.6)
        self.play(
            LaggedStart(
                *[GrowArrow(a) for a in minus_field],
                lag_ratio=0.055,
            ),
            run_time=2.2,
        )
        self.play(FadeIn(minus_caption, shift=UP * 0.08), run_time=0.5)
        self.wait(1.8)

        # ------------------------------------------------------------------
        # Replace the charges with an imaginary surface in a field
        # ------------------------------------------------------------------
        old_scene = VGroup(
            plus,
            plus_label,
            plus_field,
            plus_caption,
            minus,
            minus_label,
            minus_field,
            minus_caption,
        )
        self.play(FadeOut(old_scene, shift=DOWN * 0.15), run_time=1.0)

        plane = make_plane(
            ORIGIN,
            RIGHT * 1.15,
            UP * 3.05,
            fill_opacity=0.18,
            stroke_width=2.6,
        )
        plane_label = math("S", 33, SURFACE_DARK).next_to(plane, DOWN, buff=0.18)
        imaginary = caption("imaginary surface", 20, SURFACE_DARK).next_to(
            plane_label, DOWN, buff=0.12
        )
        crossing_field = uniform_field(
            [-1.35, -0.80, -0.27, 0.27, 0.80, 1.35],
            -4.15,
            3.85,
            stroke_width=2.6,
        )
        self.play(
            FadeIn(plane, scale=0.9),
            FadeIn(plane_label),
            FadeIn(imaginary),
            run_time=0.8,
        )
        self.play(
            LaggedStart(
                *[GrowArrow(a) for a in crossing_field],
                lag_ratio=0.06,
            ),
            run_time=1.7,
        )
        self.wait(1.0)

        # ------------------------------------------------------------------
        # The motivating question
        # ------------------------------------------------------------------
        ask = question_text(
            [
                "How much electric field passes",
                "through a surface?",
            ],
            size=28,
            width=8.4,
        )
        ask.move_to(v(0, -2.75))
        self.play(FadeIn(ask, shift=UP * 0.12), run_time=0.9)
        self.wait(3.4)

        # Keep the question visible while the lecture title is restated.
        self.play(FadeOut(VGroup(plane, plane_label, imaginary, crossing_field)), run_time=0.8)
        topic = VGroup(
            math(r"\Psi", 88, RUST),
            txt("Electric flux", 33, INK, "MEDIUM"),
            caption("and how it is measured through a surface", 22),
        ).arrange(DOWN, buff=0.16)
        topic.move_to(v(0, 0.55))
        self.play(FadeIn(topic, shift=UP * 0.12), run_time=1.0)
        self.wait(2.2)
        self.play(FadeOut(topic), FadeOut(ask), run_time=0.8)
