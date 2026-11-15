"""Scene 5 — a surface patch carries both area and orientation."""

from manim import *
from ef_common import *


class SurfaceVector(Scene):
    def construct(self):
        head = header("Lecture 2 · Surface Vector", "Area with a Direction")
        self.play(FadeIn(head, shift=DOWN * 0.12), run_time=0.8)

        # ------------------------------------------------------------------
        # A flat surface, divided into small patches
        # ------------------------------------------------------------------
        plane_center = v(0, 0.20)
        u = RIGHT * 4.60
        w = UP * 2.25
        plane_group, patches = make_surface_grid(
            plane_center,
            u,
            w,
            nu=5,
            nv=3,
            patch_fill=SURFACE,
        )
        plane_label = caption("flat surface S", 22, SURFACE_DARK).next_to(
            plane_group, DOWN, buff=0.26
        )

        self.play(FadeIn(plane_group), FadeIn(plane_label), run_time=0.9)
        self.wait(1.0)

        # Choose the central patch and make it the object of the zoom.
        patch = parallelogram(
            plane_center,
            u / 5 * 0.94,
            w / 3 * 0.94,
            fill_color=RUST,
            fill_opacity=0.22,
            stroke_color=RUST,
            stroke_width=2.2,
        )
        self.play(FadeIn(patch), run_time=0.5)
        self.play(Indicate(patch, color=RUST_SOFT, scale_factor=1.06), run_time=0.9)
        self.wait(0.7)

        # ------------------------------------------------------------------
        # Zoom the patch; the rest of the surface recedes
        # ------------------------------------------------------------------
        zoom_center = v(-1.85, 0.15)
        zoom_patch = make_plane(
            zoom_center,
            RIGHT * 3.0,
            UP * 2.40,
            fill_opacity=0.20,
            stroke_width=2.8,
        )
        inner_grid = VGroup(
            Line(zoom_patch.get_left(), zoom_patch.get_right(), color=SURFACE_DARK, stroke_width=0.9),
            Line(zoom_patch.get_top(), zoom_patch.get_bottom(), color=SURFACE_DARK, stroke_width=0.9),
        )
        inner_grid.set_opacity(0.45)
        zoom_group = VGroup(zoom_patch, inner_grid)

        self.play(
            FadeOut(plane_group, scale=0.94),
            FadeOut(plane_label),
            ReplacementTransform(patch, zoom_group),
            run_time=1.4,
        )
        self.wait(0.8)

        # ------------------------------------------------------------------
        # Normal, area magnitude, and the surface-vector definition
        # ------------------------------------------------------------------
        normal = normal_arrow(
            zoom_center,
            UP,
            length=1.52,
            color=NORMAL,
            label=r"\hat{a}_N",
            label_size=30,
        )
        area_label = math("dS", 32, RUST).move_to(zoom_center + v(-0.66, -0.42))

        self.play(GrowArrow(normal[0]), FadeIn(normal[1]), run_time=0.8)
        self.play(FadeIn(area_label, scale=0.9), run_time=0.5)
        self.wait(1.2)

        formula = formula_card(
            r"d\vec S = \hat{a}_N\,dS",
            size=46,
            cap="area magnitude and orientation",
        ).move_to(v(3.72, 0.36))
        note = VGroup(
            small_note("The chosen normal fixes", 18),
            small_note("the positive side of the surface.", 18),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        note.next_to(formula, DOWN, buff=0.28)

        self.play(FadeIn(formula, scale=0.96), run_time=0.9)
        self.play(FadeIn(note, shift=UP * 0.06), run_time=0.5)
        self.wait(4.2)

        self.play(
            Indicate(normal, color=NORMAL_SOFT, scale_factor=1.04),
            Indicate(area_label, color=RUST_SOFT, scale_factor=1.05),
            run_time=1.2,
        )
        self.wait(1.8)
