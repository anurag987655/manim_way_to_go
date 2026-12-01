"""Scene 7a — the sphere: a surface that matches the symmetry.

A point charge sits at the centre of a spherical Gaussian surface.  Every
patch of the sphere is perpendicular to D, and |D| is the same at every
patch, so the surface integral collapses into a multiplication.  The aim
is to show *how a surface is chosen*, not to grind out an integral.
"""

from gl_common import *


def coloured_math(parts, colours, size):
    m = MathTex(*parts, font_size=size)
    for i, c in enumerate(colours):
        m[i].set_color(c)
    return m


class SphericalSurface(GaussScene):
    KICKER = "Lecture 3 · Choosing a Surface"
    TITLE = "Question 5 · A Sphere for a Point Charge"

    R = 1.45
    N = 14

    # Faint larger shell: area x2, twice as many probes, half as long.
    COMPARE_SCALE = 1.42
    OUTER_PROBES = 28
    PROBE_LEN_R = 0.44

    def construct(self):
        T = dict(
            surf_in=1.0,
            field_in=1.9,
            patch_in=1.4,
            normal_in=0.9,
            row_in=0.65,
            flash=0.85,
            card_in=0.9,
            orbit=4.0,
        )

        phi, theta, zoom = (
            CAM_MAIN["phi"], CAM_MAIN["theta"], CAM_MAIN["zoom"]
        )
        right, up, view = screen_axes(phi, theta)

        self.show_header(self.KICKER, self.TITLE, title_size=26,
                         run_time=0.8)

        prompt = txt("Place the charge at the centre of a sphere.",
                     23, INK_MUTED)
        prompt.move_to(UP * 2.48)
        self.overlay_in(prompt, run_time=0.7)
        self.pause(1.2)

        # ------------------------------------------------------------------
        # The sphere and the charge
        # ------------------------------------------------------------------
        C = screen_offset(-1.95, -0.10, phi=phi, theta=theta, zoom=zoom)
        shape = sphere_shape(self.R, center=C)
        surf = surface_mobject(shape, fill_opacity=0.055,
                               stroke_opacity=0.50)

        charge = Charge3D(+1, radius=0.22, position=C)
        self.add_charge(charge)

        self.play(FadeIn(surf), FadeIn(charge, shift=UP * 0.06),
                  run_time=T["surf_in"])
        self.pause(2.2)

        # ------------------------------------------------------------------
        # Fourteen equal-length radial D arrows
        # ------------------------------------------------------------------
        dirs = fibonacci_directions(self.N)
        rays = radial_arrows(
            C, dirs, tail_radius=0.30, length=1.35,
            color=D_COLOR, thickness=0.009,
            tip_height=0.14, tip_radius=0.048,
            opacity=0.95,
        )
        self.play(
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in rays],
                        lag_ratio=0.035),
            run_time=T["field_in"],
        )
        self.pause(2.6)

        cap1 = txt("A sphere centred on the charge.", 22, INK_MUTED)
        cap1.move_to(DOWN * 3.18)
        self.overlay_in(cap1, run_time=0.6)
        self.pause(1.6)

        # ------------------------------------------------------------------
        # Five patches on the visible side of the sphere
        # ------------------------------------------------------------------
        patch_specs = [
            (0.55, -0.42, 0.42),
            (0.60, 0.50, 0.32),
            (0.60, 0.46, -0.45),
            (0.62, -0.40, -0.52),
            (0.86, 0.02, 0.42),
        ]
        patch_dirs = [
            unit(a * view + b * right + c * up) for a, b, c in patch_specs
        ]
        patches = VGroup(*[
            patch_quad(shape, d, half_u=0.20, half_v=0.20,
                       fill_opacity=0.42)
            for d in patch_dirs
        ])
        self.play(
            LaggedStart(*[FadeIn(p, scale=0.7) for p in patches],
                        lag_ratio=0.18),
            run_time=T["patch_in"],
        )
        self.pause(1.6)

        # A dashed radius so that the 4 pi R^2 in the card has a referent.
        r_dir = unit(screen_offset(-0.62, -0.78, phi=phi, theta=theta,
                                   zoom=zoom))
        r_end = shape.point(r_dir)
        radius_line = DashedLine(
            C, r_end, color=INK_FAINT, stroke_width=1.3,
            dash_length=0.07,
        ).set_opacity(0.55)
        radius_lab = math("R", 24, INK_MUTED)
        radius_lab.move_to(
            (C + r_end) / 2.0 + self.screen_offset(-0.14, 0.16)
        )
        radius_lab.set_opacity(0.0)
        self.billboard(radius_lab)
        self.play(Create(radius_line),
                  radius_lab.animate.set_opacity(1.0), run_time=0.8)
        self.pause(1.6)

        # ------------------------------------------------------------------
        # One patch gets its outward dS, head-on to D
        # ------------------------------------------------------------------
        # Choose a patch with a large screen-plane component.  The old
        # near-view direction foreshortened both D and dS into a stub.
        d_special = patch_dirs[1]
        p_special = shape.point(d_special)
        n_special = shape.normal(d_special)
        ds_arrow = arrow3d(
            p_special, n_special, 0.70, color=NORMAL,
            thickness=0.022, tip_height=0.17, tip_radius=0.062,
        )
        ds_lab = math(r"d\vec S", 26, NORMAL)
        ds_lab.move_to(p_special + n_special * 1.05
                       + self.screen_offset(0.10, 0.12))
        ds_lab.set_opacity(0.0)
        self.billboard(ds_lab)
        self.play(
            GrowFromPoint(ds_arrow, p_special),
            ds_lab.animate.set_opacity(1.0),
            run_time=T["normal_in"],
        )
        self.pause(2.0)

        s_lab = math("S", 30, SURFACE_DARK)
        s_lab.move_to(C + self.screen_offset(-1.30, -1.42))
        s_lab.set_opacity(0.0)
        self.billboard(s_lab)

        cap2 = txt("D meets every patch head-on.", 22, INK_MUTED)
        cap2.move_to(DOWN * 3.18)
        self.add_fixed_in_frame_mobjects(cap2)
        cap2.set_opacity(0.0)
        self.play(cap1.animate.set_opacity(0.0),
                  cap2.animate.set_opacity(1.0),
                  s_lab.animate.set_opacity(1.0), run_time=0.5)
        self.remove(cap1)
        self.unfix(cap1)
        self.pause(1.8)

        # A faint outer sphere makes the distance dependence visible:
        # twice the area carries twice as many equal-area probes, but each
        # D arrow is half as long.  The crossing count is not being changed.
        r_out = self.R * self.COMPARE_SCALE
        outer_surf = surface_mobject(
            sphere_shape(r_out, center=C),
            fill_opacity=0.022, stroke_opacity=0.28,
        )
        outer_len = inverse_square_length(
            r_out, self.R, self.PROBE_LEN_R, min_length=0.18,
        )
        outer_probes = VGroup(*[
            arrow3d(
                C + r_out * d, d, outer_len, color=D_COLOR,
                thickness=0.009, tip_height=0.11, tip_radius=0.045,
                opacity=0.62,
            )
            for d in progressive_directions(self.OUTER_PROBES, spin=0.30)
        ])
        cap_compare = txt("Farther out: more equal patches, weaker D.",
                          21, INK_MUTED)
        cap_compare.move_to(DOWN * 3.18)
        self.add_fixed_in_frame_mobjects(cap_compare)
        cap_compare.set_opacity(0.0)
        self.play(
            FadeIn(outer_surf),
            LaggedStart(*[FadeIn(p) for p in outer_probes], lag_ratio=0.02),
            cap2.animate.set_opacity(0.0),
            cap_compare.animate.set_opacity(1.0),
            run_time=1.2,
        )
        self.pause(1.8)
        self.play(
            FadeOut(outer_surf),
            FadeOut(outer_probes),
            cap_compare.animate.set_opacity(0.0),
            cap2.animate.set_opacity(1.0),
            run_time=0.8,
        )
        self.remove(cap_compare)
        self.unfix(cap_compare)

        # ------------------------------------------------------------------
        # Why this surface is convenient
        # ------------------------------------------------------------------
        rows = VGroup(
            callout_row(r"\vec D\parallel d\vec S",
                        "no angle to worry about", NORMAL, width=5.0),
            callout_row(r"|D| = \mathrm{const}",
                        "same strength everywhere on S", D_COLOR,
                        width=5.0),
        )
        x_left = 0.80
        top = 2.10
        rows[0].move_to(np.array([x_left + 2.50, top - 0.31, 0.0]))
        rows[1].move_to(np.array([x_left + 2.50, top - 1.09, 0.0]))

        self.overlay_in(rows[0], run_time=T["row_in"])
        self.play(Indicate(patches, color=PATCH, scale_factor=1.05),
                  run_time=T["flash"])
        self.pause(1.6)

        self.overlay_in(rows[1], run_time=T["row_in"])
        self.play(Indicate(rays, color=D_SOFT, scale_factor=1.05),
                  run_time=T["flash"])
        self.pause(1.6)

        # Card A: the dot product loses its angle.
        fA = coloured_math(
            [r"\vec D", r"\cdot", r"d\vec S", "=", r"D\,dS"],
            [D_COLOR, INK, NORMAL, INK, INK], 26,
        )
        cA = txt("no angle factor to carry", 16, INK_MUTED)
        contentA = VGroup(fA, cA).arrange(DOWN, buff=0.10)
        cardA = RoundedRectangle(
            width=contentA.width + 0.90,
            height=contentA.height + 0.50,
            corner_radius=0.10,
            fill_color=PANEL,
            fill_opacity=1.0,
            stroke_color=NORMAL,
            stroke_width=1.2,
        )
        contentA.move_to(cardA)
        cardA = VGroup(cardA, contentA)
        cardA.move_to(np.array([x_left + cardA.width / 2.0,
                                top - 1.40 - 0.30 - cardA.height / 2.0,
                                0.0]))
        self.overlay_in(cardA, run_time=T["card_in"])
        self.pause(2.1)

        # Card B: the whole chain, with D already factored out.
        fB = coloured_math(
            [r"\oint_S", r"\vec D", r"\cdot", r"d\vec S", "=",
             r"D", r"\,(4\pi R^2)", "=", r"Q_{\mathrm{enc}}"],
            [INK, D_COLOR, INK, NORMAL, INK,
             D_COLOR, INK, INK, RUST],
            22,
        )
        cardB = RoundedRectangle(
            width=fB.width + 1.00,
            height=fB.height + 0.60,
            corner_radius=0.10,
            fill_color=PANEL,
            fill_opacity=1.0,
            stroke_color=RUST,
            stroke_width=1.3,
        )
        fB.move_to(cardB)
        cardB = VGroup(cardB, fB)
        cardB.move_to(np.array([
            x_left + cardB.width / 2.0,
            cardA.get_bottom()[1] - 0.22 - cardB.height / 2.0,
            0.0,
        ]))
        self.overlay_in(cardB, run_time=T["card_in"])
        self.play(
            Indicate(fB[8], color=RUST, scale_factor=1.16),
            run_time=T["flash"],
        )
        self.pause(3.2)

        # A slow orbit confirms that S is genuinely closed.
        self.orbit(d_theta=0.18, d_phi=0.02, run_time=T["orbit"])
        self.pause(2.0)
