"""Scene 9 — the unanswered questions that motivate Gauss's law."""

from manim import *
from ef_common import *


class GaussLawTeaser(Scene):
    def construct(self):
        head = header("Lecture 2 · The Next Question", "A Question to Carry Forward")
        self.play(FadeIn(head, shift=DOWN * 0.12), run_time=0.8)

        center = v(0, 0.30)
        radius = ValueTracker(1.28)
        angles = [TAU * k / 12 for k in range(12)]

        field = radial_field(
            center,
            0.44,
            2.40,
            n=12,
            sign=+1,
            start_angle=0.0,
            color=FIELD,
            stroke_width=2.5,
        )
        charge = make_charge(0.29, +1).move_to(center)

        sphere = always_redraw(
            lambda: make_sphere(
                center,
                radius=radius.get_value(),
                fill_opacity=0.065,
            )
        )
        crossings = always_redraw(
            lambda: VGroup(
                *[
                    Dot(
                        center + radial_dir(a) * radius.get_value(),
                        radius=0.042,
                        color=NORMAL,
                    )
                    for a in angles
                ]
            )
        )

        self.play(FadeIn(charge, scale=0.65), FadeIn(sphere), run_time=0.8)
        self.play(
            LaggedStart(
                *[GrowArrow(a) for a in field],
                lag_ratio=0.045,
            ),
            run_time=2.1,
        )
        self.play(FadeIn(crossings, scale=0.7), run_time=0.6)
        self.wait(1.2)

        # The sphere grows while the charge stays fixed.
        self.play(radius.animate.set_value(2.00), run_time=3.4)
        self.wait(1.0)

        q1 = question_text(
            [
                "If the radius of this sphere keeps increasing,",
                "what happens to the total electric flux through it?",
            ],
            size=25,
            width=9.4,
        ).move_to(v(0, -2.58))
        self.play(FadeIn(q1, shift=UP * 0.10), run_time=0.9)
        self.wait(4.4)

        # ------------------------------------------------------------------
        # The same charge, a different closed surface
        # ------------------------------------------------------------------
        # Stop the redrawers so the fade-outs really remove the old sphere
        # and its crossing markers before the cube appears.
        sphere.clear_updaters()
        crossings.clear_updaters()
        cube = make_cube(center, size=3.00, fill_opacity=0.060)
        self.play(
            FadeOut(q1, shift=DOWN * 0.08),
            FadeOut(sphere),
            FadeOut(crossings),
            FadeIn(cube, scale=0.94),
            run_time=1.1,
        )
        self.wait(1.0)

        q2 = question_text(
            [
                "Does the total flux depend on the size",
                "or shape of the closed surface?",
            ],
            size=25,
            width=8.8,
        ).move_to(v(0, -2.58))
        self.play(FadeIn(q2, shift=UP * 0.10), run_time=0.8)
        self.wait(3.6)

        # ------------------------------------------------------------------
        # The final unanswered question
        # ------------------------------------------------------------------
        self.play(FadeOut(q2, shift=DOWN * 0.08), run_time=0.6)
        q3 = question_text(
            [
                "Can we determine the charge enclosed inside",
                "a closed surface just by observing",
                "the electric flux through it?",
            ],
            size=24,
            width=9.2,
        ).move_to(v(0, -2.62))
        self.play(FadeIn(q3, shift=UP * 0.10), run_time=0.9)
        self.wait(6.0)

        # ------------------------------------------------------------------
        # End card — no answer is revealed
        # ------------------------------------------------------------------
        self.play(
            FadeOut(VGroup(charge, field, cube, q3), shift=DOWN * 0.12),
            run_time=1.2,
        )
        end_line = Line(LEFT * 2.2, RIGHT * 2.2, color=RULE, stroke_width=1.5)
        end_title = txt("Next: Gauss's Law", 44, RUST, "MEDIUM")
        end_sub = caption("Lecture 3", 22, INK_MUTED)
        end_card = VGroup(end_line, end_title, end_sub).arrange(
            DOWN, buff=0.30
        ).move_to(v(0, 0.20))
        self.play(FadeIn(end_card, shift=UP * 0.12), run_time=1.2)
        self.wait(3.6)
