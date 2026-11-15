"""Scene 3 — flux per unit normal area, and the scalar/vector distinction."""

from manim import *
from ef_common import *


class ElectricFluxDensity(Scene):
    def construct(self):
        head = header("Lecture 2 · Electric Flux Density", "Flux per Unit Area")
        self.play(FadeIn(head, shift=DOWN * 0.12), run_time=0.8)

        # ------------------------------------------------------------------
        # The same uniform field through two surfaces of different area
        # ------------------------------------------------------------------
        ys = [-0.90, -0.30, 0.30, 0.90]
        field = uniform_field(ys, -4.35, 4.00, color=D_COLOR, stroke_width=2.8)
        d_label = math(r"\vec D", 36, D_COLOR).move_to(v(-4.85, 1.28))

        small_plane = make_plane(
            v(-1.65, 0.0),
            RIGHT * 0.62,
            UP * 1.20,
            fill_opacity=0.20,
            stroke_width=2.5,
        )
        large_plane = make_plane(
            v(1.65, 0.0),
            RIGHT * 0.62,
            UP * 2.40,
            fill_opacity=0.20,
            stroke_width=2.5,
        )
        s1 = math("S_1", 28, SURFACE_DARK).move_to(v(-1.65, -1.53))
        s2 = math("S_2 = 2S_1", 28, SURFACE_DARK).move_to(v(1.65, -1.53))

        state = caption("same uniform field, different areas", 22).move_to(
            v(0, -2.22)
        )
        self.play(
            LaggedStart(
                *[GrowArrow(a) for a in field],
                lag_ratio=0.08,
            ),
            FadeIn(d_label),
            run_time=1.8,
        )
        self.play(
            FadeIn(small_plane, scale=0.9),
            FadeIn(large_plane, scale=0.9),
            FadeIn(s1),
            FadeIn(s2),
            run_time=0.9,
        )
        self.play(FadeIn(state, shift=UP * 0.06), run_time=0.5)
        self.wait(1.3)

        # Highlight the area comparison without adding more labels.
        self.play(
            Indicate(small_plane, color=RUST_SOFT, scale_factor=1.04),
            Indicate(s1, color=RUST_SOFT, scale_factor=1.04),
            run_time=1.0,
        )
        self.wait(0.5)
        self.play(
            Indicate(large_plane, color=RUST_SOFT, scale_factor=1.04),
            Indicate(s2, color=RUST_SOFT, scale_factor=1.04),
            run_time=1.0,
        )
        more = caption(
            "twice the area intercepts twice the flux", 22
        ).move_to(v(0, -2.22))
        self.play(Transform(state, more), run_time=0.7)
        self.wait(1.8)

        # ------------------------------------------------------------------
        # Definition; then the scalar/vector and unit summary
        # ------------------------------------------------------------------
        self.play(
            FadeOut(
                VGroup(
                    field,
                    d_label,
                    small_plane,
                    large_plane,
                    s1,
                    s2,
                    state,
                ),
                shift=DOWN * 0.10,
            ),
            run_time=0.9,
        )

        definition = formula_card(
            r"D = \frac{\Psi}{S}",
            size=52,
            cap="uniform field perpendicular to a flat surface",
        ).move_to(v(0, 1.36))
        self.play(FadeIn(definition, scale=0.96), run_time=0.9)
        self.wait(3.0)

        flux_card = info_card(
            r"\Psi",
            "electric flux",
            "scalar",
            symbol_color=RUST,
            symbol_size=58,
        )
        density_card = info_card(
            r"\vec D",
            "flux density",
            "vector · along field lines",
            symbol_color=D_COLOR,
            symbol_size=54,
        )
        cards = VGroup(flux_card, density_card).arrange(RIGHT, buff=0.62)
        cards.move_to(v(0, -0.88))
        self.play(FadeIn(cards, shift=UP * 0.08), run_time=1.0)
        self.wait(2.8)

        unit = formula_card(
            r"\left[\vec D\right] = \mathrm{C/m^2}",
            size=42,
            color=D_COLOR,
            cap="SI unit of electric flux density",
        ).move_to(v(0, -2.64))
        self.play(FadeIn(unit, shift=UP * 0.08), run_time=0.8)
        self.wait(4.0)

        # Leave a quiet final emphasis on the vector nature of D.
        self.play(Indicate(density_card, color=D_SOFT, scale_factor=1.03), run_time=1.2)
        self.wait(1.4)
