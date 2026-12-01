"""Scene 9 — the recap and the hand-off.

Three sentences carry the lecture: flux counts crossings, only enclosed
charge counts, and symmetry is what makes the integral usable.  The
formal statement returns one last time, then the lecture hands off to
the next topic: using Gauss's law to find fields.
"""

from gl_common import *


def recap_row(index, text, size=21):
    ring = Circle(
        radius=0.185,
        stroke_color=RUST,
        stroke_width=1.3,
        fill_color=RUST,
        fill_opacity=0.10,
    )
    num = txt(str(index), 17, RUST, "BOLD")
    num.move_to(ring)
    body = txt(text, size, INK)
    return VGroup(ring, body).arrange(RIGHT, buff=0.30)


class Recap(GaussScene):
    KICKER = "Lecture 3 · Recap"
    TITLE = "Gauss's Law in Three Lines"

    def construct(self):
        self.show_header(self.KICKER, self.TITLE, title_size=30,
                         run_time=0.8)

        # ------------------------------------------------------------------
        # The three sentences
        # ------------------------------------------------------------------
        panel = RoundedRectangle(
            width=8.70,
            height=2.40,
            corner_radius=0.12,
            fill_color=PANEL,
            fill_opacity=1.0,
            stroke_color=BORDER,
            stroke_width=1.3,
        )
        panel.move_to(np.array([0.0, 1.30, 0.0]))
        self.overlay_in(panel, run_time=0.8)
        self.pause(0.6)

        lines = [
            "Flux counts the field through a closed surface.",
            "Only the enclosed charge changes the net flux.",
            "Symmetry turns the integral into a multiplication.",
        ]
        rows = VGroup(*[
            recap_row(i + 1, text) for i, text in enumerate(lines)
        ])
        for i, row in enumerate(rows):
            row.shift(RIGHT * (-3.52 - row.get_left()[0]))
            row.move_to(np.array([
                row.get_center()[0],
                2.04 - i * 0.76,
                0.0,
            ]))

        for i, row in enumerate(rows):
            self.overlay_in(row, run_time=0.7)
            self.pause(2.0 if i < 2 else 2.6)

        # ------------------------------------------------------------------
        # The law, one last time
        # ------------------------------------------------------------------
        off = screen_offset(-3.55, -1.25, phi=CAM_MAIN["phi"],
                            theta=CAM_MAIN["theta"], zoom=CAM_MAIN["zoom"])
        shape = sphere_shape(0.62, center=off)
        surf = surface_mobject(shape, resolution=(24, 12),
                               fill_opacity=0.06, stroke_opacity=0.50)
        charge = Charge3D(+1, radius=0.13, position=off)
        self.add_charge(charge)
        rays = radial_arrows(
            off, fibonacci_directions(9), tail_radius=0.16, length=0.56,
            color=D_COLOR, thickness=0.008,
            tip_height=0.12, tip_radius=0.042, opacity=0.9,
        )

        eq = gauss_equation(40)
        eq.move_to(np.array([1.55, -1.22, 0.0]))
        eq_card = equation_card(eq)

        self.play(
            FadeIn(surf),
            FadeIn(charge, shift=UP * 0.05),
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in rays],
                        lag_ratio=0.05),
            run_time=1.5,
        )
        self.overlay_in(eq_card, run_time=1.0)
        self.play(Indicate(eq[5], color=RUST, scale_factor=1.10),
                  run_time=0.9)
        self.pause(4.2)

        # ------------------------------------------------------------------
        # Hand-off
        # ------------------------------------------------------------------
        rule = Line(LEFT * 1.15, RIGHT * 1.15, color=BORDER,
                    stroke_width=1.3)
        rule.move_to(np.array([0.0, -2.58, 0.0]))
        teaser = txt("Next  ·  using Gauss's law to find fields", 24,
                     RUST, "MEDIUM")
        teaser.move_to(np.array([0.0, -2.98, 0.0]))

        self.overlay_in(rule, run_time=0.5)
        self.overlay_in(teaser, run_time=0.7)
        self.pause(4.6)
