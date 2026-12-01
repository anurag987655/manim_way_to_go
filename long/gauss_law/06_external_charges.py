"""Scene 6 — charges outside the surface.

An external charge sends its field lines through the closed surface:
every line that enters also leaves.  The two crossings have opposite
signs, so the net contribution is zero.  The right-hand side therefore
counts only the enclosed charge -- never the total charge in the room.
"""

from gl_common import *


class ExternalCharges(GaussScene):
    KICKER = "Lecture 3 · Charges Outside"
    TITLE = "Question 4 · What About Charges Outside?"

    R = 1.75
    N_EXT = 3

    def construct(self):
        T = dict(
            setup=2.2,
            chords=1.2,
            crossing=1.8,
            tally=1.2,
            note_in=0.9,
            field_in=2.0,
            eq_in=0.9,
            orbit=5.0,
        )

        self.show_header(self.KICKER, self.TITLE, title_size=26, run_time=0.8)

        # ------------------------------------------------------------------
        # A. A closed surface, one charge inside, one charge outside
        # ------------------------------------------------------------------
        shape = sphere_shape(self.R, center=ORIGIN)
        surf = surface_mobject(shape, fill_opacity=0.050, stroke_opacity=0.50)
        self.play(FadeIn(surf), run_time=0.9)

        cin = screen_offset(-0.55, -0.35,
                            phi=CAM_MAIN["phi"], theta=CAM_MAIN["theta"],
                            zoom=CAM_MAIN["zoom"])
        cext = screen_offset(3.15, 0.45,
                             phi=CAM_MAIN["phi"], theta=CAM_MAIN["theta"],
                             zoom=CAM_MAIN["zoom"])

        q_in = Charge3D(+1, radius=0.24, position=cin)
        q_out = Charge3D(+1, radius=0.26, position=cext)
        self.add_charge(q_in)
        self.add_charge(q_out)
        self.play(
            FadeIn(q_in, shift=UP * 0.06),
            FadeIn(q_out, shift=UP * 0.06),
            run_time=T["setup"],
        )

        lab_in = txt("inside", 18, INK_MUTED)
        lab_in.move_to(cin + self.screen_offset(-0.02, -0.58))
        self.billboard(lab_in)
        lab_out = txt("outside", 18, INK_MUTED)
        lab_out.move_to(cext + self.screen_offset(0.0, 0.56))
        self.billboard(lab_out)

        question = question_text(
            [
                "A charge sits outside the closed surface.",
                "Does it change the total flux through S?",
            ],
            size=24,
            width=8.8,
        )
        question.move_to(DOWN * 2.92)
        self.overlay_in(question, run_time=0.9)
        self.pause(4.0)

        # ------------------------------------------------------------------
        # B. The external field lines cross S twice
        # ------------------------------------------------------------------
        stage = txt("An outside charge sends lines both in and out.",
                    20, INK_MUTED)
        stage.move_to(UP * 2.55)
        self.overlay_in(stage, run_time=0.6)
        self.overlay_out(question, run_time=0.5)

        u0 = unit(ORIGIN - cext)
        e1, e2 = tangent_basis(u0)
        offsets = [
            (-0.22, -0.12), (0.0, 0.14), (0.22, -0.12),
        ]
        ext_dirs = [
            unit(np.cos(a) * u0
                 + np.sin(a) * (np.cos(b) * e1 + np.sin(b) * e2))
            for a, b in offsets
        ]
        hits = [ray_sphere(cext, d, ORIGIN, self.R) for d in ext_dirs]

        chords = VGroup()
        entry = VGroup()
        exit_grp = VGroup()
        signs = VGroup()
        middle = None
        for i, (d, hit) in enumerate(zip(ext_dirs, hits)):
            if len(hit) < 2:
                continue
            p0, p1 = hit
            chords.add(DashedLine(
                p0, p1, color=D_SOFT, stroke_width=1.5,
                dash_length=0.09,
            ).set_opacity(0.45))

            # Field line crossing at entry (D opposes dS) and at exit.
            arr_in = arrow3d(
                p0 - 0.20 * d, d, 0.40, color=D_COLOR,
                thickness=0.009, tip_height=0.11, tip_radius=0.040,
            )
            arr_out = arrow3d(
                p1 - 0.20 * d, d, 0.40, color=D_COLOR,
                thickness=0.009, tip_height=0.11, tip_radius=0.040,
            )
            n_in = unit(p0)
            n_out = unit(p1)
            patch_in = patch_quad(shape, n_in, half_u=0.13, half_v=0.13,
                                  fill_opacity=0.42)
            patch_out = patch_quad(shape, n_out, half_u=0.13, half_v=0.13,
                                   fill_opacity=0.42)
            entry.add(VGroup(patch_in, arr_in))
            exit_grp.add(VGroup(patch_out, arr_out))
            if i == 1:
                middle = (p0, p1)

        # One sign for the whole entry bundle and one for the exit bundle.
        # From a single outside charge the crossings are physically close
        # together, so per-line signs would be unreadable.
        p0m, p1m = middle
        s_in = math("-", 36, NEG)
        s_in.move_to(p0m + self.screen_offset(0.55, 0.80))
        self.billboard(s_in)
        s_out = math("+", 34, RUST)
        s_out.move_to(p1m + self.screen_offset(-0.55, -0.80))
        self.billboard(s_out)
        lead_in = DashedLine(s_in.get_center(), p0m, color=NORMAL_SOFT,
                             stroke_width=1.3, dash_length=0.07)
        lead_in.set_opacity(0.55)
        lead_out = DashedLine(s_out.get_center(), p1m, color=NORMAL_SOFT,
                              stroke_width=1.3, dash_length=0.07)
        lead_out.set_opacity(0.55)
        self.add(lead_in, lead_out)
        signs.add(s_in, s_out, lead_in, lead_out)

        self.play(FadeIn(chords), run_time=T["chords"])
        self.play(
            LaggedStart(*[FadeIn(g, scale=0.75) for g in entry],
                        lag_ratio=0.14),
            run_time=T["crossing"],
        )
        self.play(
            LaggedStart(*[FadeIn(g, scale=0.75) for g in exit_grp],
                        lag_ratio=0.14),
            run_time=T["crossing"],
        )
        self.pause(3.0)

        # Bookkeeping on the left: equal counts, opposite signs.
        t_in = tally_chip("inward crossings", f"-{self.N_EXT}", NEG,
                          width=3.1, height=0.92)
        t_out = tally_chip("outward crossings", f"+{self.N_EXT}", RUST,
                           width=3.1, height=0.92)
        t_zero = tally_chip("net from outside", "0", INK,
                            width=3.1, height=0.92)
        tallies = VGroup(t_in, t_out, t_zero).arrange(DOWN, buff=0.18)
        tallies.move_to(np.array([-4.62, 0.55, 0.0]))
        self.overlay_in(tallies, run_time=T["tally"])
        self.pause(2.4)
        self.play(
            Indicate(t_zero, color=RUST, scale_factor=1.08),
            run_time=1.0,
        )
        self.pause(4.5)

        # ------------------------------------------------------------------
        # C. Q_total is the wrong bookkeeping
        # ------------------------------------------------------------------
        stage2 = txt("The right-hand side is not the total charge.",
                     20, INK_MUTED)
        stage2.move_to(UP * 2.55)
        self.overlay_in(stage2, run_time=0.5)
        self.overlay_out(stage, run_time=0.4)
        stage = stage2

        wrong = math_card(r"Q_{\mathrm{total}} = q + Q_{\mathrm{out}}",
                          26, INK_FAINT, width=4.7, accent=BORDER)
        right = math_card(r"Q_{\mathrm{enclosed}} = q",
                          26, INK, width=4.7, accent=RUST)
        comp = VGroup(wrong, right).arrange(RIGHT, buff=0.30)
        comp.move_to(DOWN * 2.55)
        self.overlay_in(wrong, run_time=0.7)
        self.overlay_in(right, run_time=0.7)
        self.pause(1.8)

        f = wrong[1]
        strike = Line(
            f.get_left() + LEFT * 0.05 + DOWN * 0.02,
            f.get_right() + RIGHT * 0.05 + UP * 0.02,
            color=RUST, stroke_width=4.0,
        )
        self.play(Create(strike), run_time=0.7)
        self.pause(4.0)
        self.overlay_out(wrong, run_time=0.6)
        self.overlay_out(right, run_time=0.6)
        self.remove(strike)

        # ------------------------------------------------------------------
        # D. Only the enclosed charge survives
        # ------------------------------------------------------------------
        stage3 = txt("Only the enclosed charge contributes.",
                     20, INK_MUTED)
        stage3.move_to(UP * 2.55)
        self.overlay_in(stage3, run_time=0.5)
        self.overlay_out(stage, run_time=0.4)
        stage = stage3

        dim_anims = [
            m.animate.set_opacity(0.12)
            for m in (chords, entry, exit_grp, signs)
        ]
        dim_anims.append(q_out.sphere.animate.set_fill(opacity=0.28))
        dim_anims.append(q_out.symbol.animate.set_opacity(0.28))
        dim_anims.append(lab_out.animate.set_opacity(0.28))
        self.play(*dim_anims, run_time=0.9)

        dirs = fibonacci_directions(12)
        inner = VGroup()
        for d in dirs:
            d = unit(d)
            hit = ray_sphere(cin, d, ORIGIN, self.R)
            if not hit:
                continue
            length = float(np.linalg.norm(hit[0] - (cin + 0.31 * d))) - 0.02
            if length < 0.25:
                continue
            inner.add(arrow3d(
                cin + 0.31 * d, d, length, color=D_COLOR,
                thickness=0.008, tip_height=0.12, tip_radius=0.042,
            ))
        self.play(
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in inner],
                        lag_ratio=0.05),
            run_time=T["field_in"],
        )
        self.pause(2.2)

        self.overlay_out(tallies, run_time=0.5)
        tallies2 = VGroup(
            tally_chip("from outside", "0", INK_MUTED,
                       width=3.1, height=0.92),
            tally_chip("from enclosed charge", "+q", RUST,
                       width=3.1, height=0.92),
            tally_chip("total flux", "+q", RUST,
                       width=3.1, height=0.92),
        ).arrange(DOWN, buff=0.18)
        tallies2.move_to(np.array([-4.62, 0.55, 0.0]))
        self.overlay_in(tallies2, run_time=0.9)
        self.pause(3.4)

        eq = gauss_equation(40)
        eq.move_to(DOWN * 2.62)
        eq_card = equation_card(eq)
        self.overlay_in(eq_card, run_time=T["eq_in"])
        self.play(
            Indicate(eq[5], color=RUST, scale_factor=1.12),
            run_time=1.0,
        )
        self.pause(5.5)

        self.orbit(d_theta=0.20, d_phi=0.02, run_time=T["orbit"])
        self.pause(4.0)
