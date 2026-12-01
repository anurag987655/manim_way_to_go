"""Scene 5 — the law, written precisely.

The intuition of Scenes 2-4 is now condensed into one statement.  Each
symbol is read in place: the loop means a closed surface, dS points
outward, and the right-hand side counts only the charge inside.  A short
note explains why no epsilon_0 appears: D already contains it.

Nothing is proved here.
"""

from gl_common import *


class FormalStatement(GaussScene):
    KICKER = "Lecture 3 · The Statement"
    TITLE = "Gauss's Law, Written Precisely"

    R = 1.15

    def construct(self):
        T = dict(
            charge_in=1.0,
            field_in=1.6,
            surf_in=1.1,
            eq_in=1.0,
            row_in=0.6,
            flash=0.9,
            orbit=4.2,
        )

        self.show_header(self.KICKER, self.TITLE, title_size=29, run_time=0.8)

        # ------------------------------------------------------------------
        # A closed surface around a charge, placed left of the equation
        # ------------------------------------------------------------------
        off = screen_offset(
            -2.28, -0.55,
            phi=CAM_MAIN["phi"], theta=CAM_MAIN["theta"],
            zoom=CAM_MAIN["zoom"],
        )
        shape = sphere_shape(self.R, center=off)
        surf = surface_mobject(shape, fill_opacity=0.055,
                               stroke_opacity=0.50)

        charge = Charge3D(+1, radius=0.26, position=off)
        self.add_charge(charge)

        dirs = fibonacci_directions(16)
        rays = radial_arrows(
            off, dirs, tail_radius=0.40, length=0.84,
            color=D_COLOR, thickness=0.009,
            tip_height=0.14, tip_radius=0.048,
            opacity=0.92,
        )

        self.play(
            FadeIn(charge, shift=UP * 0.08),
            FadeIn(surf),
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in rays],
                        lag_ratio=0.025),
            run_time=T["field_in"],
        )

        patch_dir = unit(np.array([0.55, 0.35, 0.76]))
        patch_group, area_patch, area_normal, patch_lab = surface_patch(
            shape, patch_dir, half_u=0.28, half_v=0.28,
            normal_len=0.56, normal_label=r"d\vec S",
        )
        patch_group.remove(patch_lab)
        patch_lab.move_to(
            shape.point(patch_dir) + shape.normal(patch_dir) * 0.82
            + self.screen_offset(0.10, 0.10)
        )
        patch_lab.set_opacity(0.0)
        self.billboard(patch_lab)
        self.add(patch_group)
        self.play(FadeIn(patch_group),
                  patch_lab.animate.set_opacity(1.0), run_time=0.9)

        s_lab = math(r"S", 34, SURFACE_DARK)
        s_lab.move_to(off + self.screen_offset(-1.05, -1.25))
        self.billboard(s_lab)

        cap1 = txt("A closed surface, with every dS pointing outward.",
                   22, INK_MUTED)
        cap1.move_to(DOWN * 3.35)
        self.overlay_in(cap1, run_time=0.6)
        self.pause(3.4)

        # ------------------------------------------------------------------
        # The equation
        # ------------------------------------------------------------------
        eq = gauss_equation(44)
        eq.move_to(UP * 1.92)
        eq_card = equation_card(eq)
        self.overlay_in(eq_card, run_time=T["eq_in"])
        self.pause(4.0)

        # ------------------------------------------------------------------
        # Read the symbols one by one
        # ------------------------------------------------------------------
        rows = VGroup(
            callout_row(r"\oint_S", "any closed surface S", RUST),
            callout_row(r"d\vec S", "outward normal area", NORMAL),
            callout_row(r"Q_{\mathrm{enc}}", "net charge inside only", RUST),
            callout_row(r"\epsilon_0", "already inside D", D_COLOR),
        )
        rows.arrange(DOWN, buff=0.16)
        rows.move_to(np.array([2.92, -0.55, 0.0]))

        targets = [eq[0], eq[1:4], eq[5], eq[1]]
        highlight = [RUST, NORMAL, RUST, D_COLOR]
        for row, target, color in zip(rows, targets, highlight):
            self.overlay_in(row, run_time=T["row_in"])
            self.play(
                Indicate(target, color=color, scale_factor=1.14),
                run_time=T["flash"],
            )
            self.pause(2.6)

        # A quiet summary line replaces the first caption.
        cap2 = txt("The right-hand side counts only the enclosed charge.",
                   22, INK_MUTED)
        cap2.move_to(DOWN * 3.35)
        self.add_fixed_in_frame_mobjects(cap2)
        cap2.set_opacity(0.0)
        self.play(cap1.animate.set_opacity(0.0),
                  cap2.animate.set_opacity(1.0), run_time=0.5)
        self.remove(cap1)
        self.unfix(cap1)
        self.pause(4.2)

        # A slow orbit confirms that S really is a closed 3-D surface.
        self.orbit(d_theta=0.16, d_phi=0.02, run_time=T["orbit"])
        self.pause(3.0)
