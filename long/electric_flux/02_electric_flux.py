"""Scene 2 — electric flux as the amount of field through a surface."""

from manim import *
from ef_common import *


class ElectricFlux(Scene):
    def construct(self):
        head = header("Lecture 2 · Electric Flux", "Field Lines Through a Surface")
        self.play(FadeIn(head, shift=DOWN * 0.12), run_time=0.8)

        center_y = 0.42
        plane = make_plane(
            v(0, center_y),
            RIGHT * 1.08,
            UP * 3.10,
            fill_opacity=0.17,
            stroke_width=2.6,
        )
        plane_label = math("S", 31, SURFACE_DARK).next_to(plane, DOWN, buff=0.16)
        plane_note = caption("same area S", 19, SURFACE_DARK).next_to(
            plane_label, DOWN, buff=0.10
        )

        base_ys = [center_y - 1.0, center_y, center_y + 1.0]
        extra_ys = [
            center_y - 1.5,
            center_y - 0.5,
            center_y + 0.5,
            center_y + 1.5,
        ]
        few_lines = uniform_field(base_ys, -4.15, 3.80, stroke_width=2.7)
        more_lines = uniform_field(extra_ys, -4.15, 3.80, stroke_width=2.7)

        self.play(
            FadeIn(plane, scale=0.92),
            FadeIn(plane_label),
            FadeIn(plane_note),
            run_time=0.8,
        )
        self.play(
            LaggedStart(
                *[GrowArrow(a) for a in few_lines],
                lag_ratio=0.10,
            ),
            run_time=1.3,
        )

        state = caption("field lines crossing the surface", 22).move_to(v(0, -2.25))
        self.play(FadeIn(state, shift=UP * 0.08), run_time=0.5)
        self.wait(1.0)

        # ------------------------------------------------------------------
        # More lines through the same area
        # ------------------------------------------------------------------
        self.play(
            LaggedStart(
                *[GrowArrow(a) for a in more_lines],
                lag_ratio=0.07,
            ),
            run_time=1.5,
        )
        more_text = caption(
            "more lines through the same area: greater flux", 22
        ).move_to(v(0, -2.25))
        self.play(Transform(state, more_text), run_time=0.8)
        self.wait(1.4)

        # ------------------------------------------------------------------
        # Fewer lines through the same area
        # ------------------------------------------------------------------
        self.play(FadeOut(more_lines, shift=UP * 0.08), run_time=0.9)
        less_text = caption(
            "fewer lines through the same area: smaller flux", 22
        ).move_to(v(0, -2.25))
        self.play(Transform(state, less_text), run_time=0.8)
        self.wait(1.4)

        caveat = small_note(
            "Field lines are a visual aid — not physical objects.", 18
        ).move_to(v(0, -2.90))
        self.play(FadeIn(caveat, shift=UP * 0.05), run_time=0.6)
        self.wait(1.5)

        # ------------------------------------------------------------------
        # The symbol for electric flux
        # ------------------------------------------------------------------
        self.play(
            FadeOut(
                VGroup(
                    plane,
                    plane_label,
                    plane_note,
                    few_lines,
                    state,
                    caveat,
                ),
                shift=DOWN * 0.10,
            ),
            run_time=0.9,
        )

        psi = math(r"\Psi", 108, RUST)
        name = txt("electric flux", 35, INK, "MEDIUM")
        scalar = txt("scalar quantity", 22, INK_MUTED)
        name_block = VGroup(name, scalar).arrange(
            DOWN, aligned_edge=LEFT, buff=0.09
        )
        content = VGroup(psi, name_block).arrange(RIGHT, buff=0.78)
        card = RoundedRectangle(
            width=content.width + 1.15,
            height=max(content.height + 0.62, 2.0),
            corner_radius=0.13,
            fill_color=PANEL,
            fill_opacity=1.0,
            stroke_color=BORDER,
            stroke_width=1.4,
        ).move_to(content)

        meaning = caption(
            "the amount of electric field passing through a surface", 23
        ).next_to(card, DOWN, buff=0.35)

        self.play(FadeIn(card, scale=0.95), FadeIn(content), run_time=0.9)
        self.play(FadeIn(meaning, shift=UP * 0.08), run_time=0.6)
        self.wait(4.0)

        # A deliberate final beat: the symbol and the scalar idea remain.
        self.play(
            Indicate(psi, color=RUST_SOFT, scale_factor=1.06),
            run_time=1.2,
        )
        self.wait(1.3)
