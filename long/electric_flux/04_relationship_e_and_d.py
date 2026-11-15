"""Scene 4 — E and D in free space, then inside a linear dielectric."""

from manim import *
from ef_common import *


class RelationshipBetweenEAndD(Scene):
    def construct(self):
        head = header("Lecture 2 · E and D", "Field Intensity and Flux Density")
        self.play(FadeIn(head, shift=DOWN * 0.12), run_time=0.8)

        # ------------------------------------------------------------------
        # Free space: E and D are parallel
        # ------------------------------------------------------------------
        e_arrow = field_arrow(v(-3.75, 2.14), v(3.55, 2.14), FIELD, 3.2, 0.20)
        d_arrow = field_arrow(v(-3.75, 1.56), v(3.55, 1.56), D_COLOR, 3.2, 0.20)
        e_label = math(r"\vec E", 36, FIELD).next_to(
            e_arrow.get_start(), LEFT, buff=0.18
        )
        d_label = math(r"\vec D", 36, D_COLOR).next_to(
            d_arrow.get_start(), LEFT, buff=0.18
        )
        free_label = caption("free space", 22, INK_MUTED).move_to(v(4.55, 1.85))

        free_formula = formula_card(
            r"\vec D = \varepsilon_0 \vec E",
            size=44,
            cap="free space",
        ).move_to(v(0, -2.72))

        self.play(
            GrowArrow(e_arrow),
            GrowArrow(d_arrow),
            FadeIn(e_label),
            FadeIn(d_label),
            FadeIn(free_label, shift=LEFT * 0.08),
            run_time=1.2,
        )
        self.play(FadeIn(free_formula, scale=0.97), run_time=0.8)
        self.wait(3.1)

        # ------------------------------------------------------------------
        # The same region becomes a dielectric; dipoles align with the field
        # ------------------------------------------------------------------
        slab = make_dielectric_slab(6.6, 2.2, center=v(0, -0.55))
        dielectric_label = VGroup(
            txt("dielectric", 23, DIELECTRIC, "MEDIUM"),
            math(r"\varepsilon_r > 1", 25, DIELECTRIC),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        dielectric_label.move_to(v(4.78, -0.50))

        xs = [-2.45, -1.22, 0.0, 1.22, 2.45]
        ys = [-1.16, -0.56, 0.04]
        initial_angles = [
            -55 * DEGREES,
            25 * DEGREES,
            78 * DEGREES,
            -18 * DEGREES,
            42 * DEGREES,
            -72 * DEGREES,
            10 * DEGREES,
            -35 * DEGREES,
            62 * DEGREES,
            -12 * DEGREES,
            38 * DEGREES,
            -58 * DEGREES,
            22 * DEGREES,
            -42 * DEGREES,
            68 * DEGREES,
        ]
        dipoles = VGroup()
        for (x, y), angle in zip(
            [(x, y) for y in ys for x in xs], initial_angles
        ):
            dipoles.add(make_dipole(v(x, y), angle, length=0.44, radius=0.065))

        self.play(
            FadeOut(free_label, shift=UP * 0.06),
            FadeIn(slab, scale=0.98),
            FadeIn(dielectric_label, shift=LEFT * 0.08),
            FadeIn(dipoles, scale=0.85),
            run_time=1.0,
        )
        self.wait(1.0)

        self.play(
            *[
                Rotate(d, -angle, about_point=d.get_center())
                for d, angle in zip(dipoles, initial_angles)
            ],
            run_time=2.4,
        )
        self.wait(1.5)

        dielectric_formula = formula_card(
            r"\vec D = \varepsilon \vec E = \varepsilon_0 \varepsilon_r \vec E",
            size=38,
            cap="linear, isotropic dielectric",
        ).move_to(v(0, -2.72))
        self.play(
            ReplacementTransform(free_formula, dielectric_formula),
            run_time=1.0,
        )
        self.wait(3.4)

        # ------------------------------------------------------------------
        # Summary: keep the three relationships visibly distinct
        # ------------------------------------------------------------------
        summary_items = [
            ("Free space", r"\vec D = \varepsilon_0 \vec E"),
            (
                "Linear dielectric",
                r"\vec D = \varepsilon \vec E = \varepsilon_0 \varepsilon_r \vec E",
            ),
            ("General", r"\vec D = \varepsilon_0 \vec E + \vec P"),
        ]
        rows = VGroup()
        for y, (label, expr) in zip([1.15, 0.0, -1.15], summary_items):
            label_m = txt(label, 23, INK_MUTED, "MEDIUM")
            label_m.move_to(v(-4.20, y))
            formula_m = math(expr, 34, INK)
            formula_m.next_to(v(-1.35, y), RIGHT, buff=0)
            rows.add(VGroup(label_m, formula_m))

        rule = Line(LEFT * 6.0, RIGHT * 6.0, color=RULE, stroke_width=1.2)
        rule.next_to(rows, DOWN, buff=0.55)
        note = small_note(
            "P is the polarisation: the material's bound-charge response.",
            18,
        ).next_to(rule, DOWN, buff=0.18)
        summary = VGroup(rows, rule, note).move_to(v(0, -0.52))

        self.play(
            FadeOut(
                VGroup(
                    e_arrow,
                    d_arrow,
                    e_label,
                    d_label,
                    slab,
                    dielectric_label,
                    dipoles,
                    dielectric_formula,
                ),
                shift=DOWN * 0.12,
            ),
            run_time=1.0,
        )
        self.play(FadeIn(summary, shift=UP * 0.10), run_time=1.1)
        self.wait(6.0)

        self.play(
            Indicate(rows[2], color=RUST_SOFT, scale_factor=1.02),
            run_time=1.2,
        )
        self.wait(1.6)
