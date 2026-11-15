"""Scene 7 — from one patch to the surface integral and its uniform case."""

from manim import *
from ef_common import *


class FluxThroughSurface(Scene):
    def construct(self):
        head = header("Lecture 2 · Flux Through a Surface", "Adding Up the Contributions")
        self.play(FadeIn(head, shift=DOWN * 0.12), run_time=0.8)

        # ------------------------------------------------------------------
        # A surface cut into patches, with D crossing it
        # ------------------------------------------------------------------
        plane_center = v(0, 0.32)
        u = RIGHT * 4.80
        w = UP * 2.40
        plane_group, patches = make_surface_grid(
            plane_center, u, w, nu=4, nv=3, patch_fill=SURFACE
        )
        surface_label = caption("surface S", 22, SURFACE_DARK).next_to(
            plane_group, DOWN, buff=0.22
        )

        d_dir = rot2(UP, -55 * DEGREES)
        field_arrows = VGroup()
        for x in [-1.85, -0.60, 0.65, 1.90]:
            for y in [-0.42, 0.84]:
                c = v(x, y)
                field_arrows.add(
                    field_arrow(
                        c - d_dir * 0.62,
                        c + d_dir * 0.62,
                        D_COLOR,
                        2.2,
                        0.14,
                        0.90,
                    )
                )
        d_label = math(r"\vec D", 33, D_COLOR).move_to(v(3.10, 1.95))

        self.play(FadeIn(plane_group), FadeIn(surface_label), run_time=0.9)
        self.play(
            LaggedStart(
                *[GrowArrow(a) for a in field_arrows],
                lag_ratio=0.07,
            ),
            FadeIn(d_label),
            run_time=1.6,
        )
        caption_one = caption(
            "each small patch contributes a little flux", 22
        ).move_to(v(0, -2.02))
        self.play(FadeIn(caption_one, shift=UP * 0.06), run_time=0.6)
        self.play(
            LaggedStart(
                *[
                    p.animate.set_fill(SURFACE, opacity=0.28)
                    for p in patches
                ],
                lag_ratio=0.06,
            ),
            run_time=1.7,
        )
        self.wait(1.0)

        # ------------------------------------------------------------------
        # Zoom into one patch and read the dot product
        # ------------------------------------------------------------------
        patch_center = v(-3.05, 0.40)
        patch = make_plane(
            patch_center,
            RIGHT * 2.85,
            UP * 2.20,
            fill_opacity=0.20,
            stroke_width=2.7,
        )
        patch_label = caption("one patch", 19, SURFACE_DARK).next_to(
            patch, DOWN, buff=0.18
        )
        ds_label = math(r"d\vec S", 29, NORMAL).move_to(
            patch_center + v(-0.46, 0.78)
        )

        normal = field_arrow(
            patch_center,
            patch_center + UP * 1.55,
            NORMAL,
            3.2,
            0.18,
        )
        normal_label = math(r"\hat{a}_N", 28, NORMAL).move_to(
            patch_center + UP * 1.83
        )

        d_tip = patch_center + d_dir * 2.00
        d_vec = field_arrow(patch_center, d_tip, D_COLOR, 3.2, 0.20)
        d_vec_label = math(r"\vec D", 31, D_COLOR).move_to(
            d_tip + d_dir * 0.30
        )

        proj_length = 2.00 * np.cos(55 * DEGREES)
        proj_tip = patch_center + UP * proj_length
        projection = Line(
            patch_center,
            proj_tip,
            color=NORMAL,
            stroke_width=8,
            stroke_opacity=0.30,
        )
        drop = DashedLine(
            d_tip,
            proj_tip,
            color=NORMAL_SOFT,
            stroke_width=1.7,
            dash_length=0.08,
        )
        angle = angle_mark(
            patch_center,
            UP,
            d_dir,
            radius=0.62,
            color=RUST,
            label=r"\theta",
            label_size=28,
        )

        local = VGroup(
            patch,
            patch_label,
            ds_label,
            projection,
            drop,
            normal,
            normal_label,
            d_vec,
            d_vec_label,
            angle,
        )

        dot_formula = formula_card(
            r"d\Psi = \vec D\cdot d\vec S",
            size=46,
            cap="dot product = normal component",
        ).move_to(v(2.62, 0.86))

        self.play(
            FadeOut(plane_group),
            FadeOut(surface_label),
            FadeOut(field_arrows),
            FadeOut(d_label),
            FadeOut(caption_one),
            run_time=0.9,
        )
        self.play(FadeIn(local, shift=RIGHT * 0.10), run_time=1.1)
        self.play(FadeIn(dot_formula, scale=0.96), run_time=0.8)
        self.wait(3.7)

        # ------------------------------------------------------------------
        # The general integral, then the uniform-field special case
        # ------------------------------------------------------------------
        self.play(
            FadeOut(local, shift=DOWN * 0.10),
            FadeOut(dot_formula),
            run_time=0.9,
        )

        integral = formula_card(
            r"\Psi = \int_S \vec D \cdot d\vec S",
            size=46,
            cap="general definition: sum every patch",
        ).move_to(v(0, 0.48))
        self.play(FadeIn(integral, scale=0.96), run_time=1.0)
        self.wait(3.8)

        uniform = formula_card(
            r"\Psi = D S\cos\theta",
            size=46,
            cap="uniform field over a flat surface",
        ).move_to(v(3.02, 0.48))

        self.play(
            integral.animate.move_to(v(-3.00, 0.48)),
            FadeIn(uniform, shift=UP * 0.06),
            run_time=1.2,
        )
        distinction = small_note(
            "The right-hand form is the special case of a uniform field over a flat surface.",
            18,
        ).move_to(v(0, -1.18))
        self.play(FadeIn(distinction, shift=UP * 0.05), run_time=0.6)
        self.wait(5.0)

        self.play(
            Indicate(uniform, color=RUST_SOFT, scale_factor=1.02),
            run_time=1.2,
        )
        self.wait(1.8)
