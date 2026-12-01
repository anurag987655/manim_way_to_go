"""Scene 4 — Question 3: can we read the enclosed charge from the flux?

An off-centre charge makes D meet the spherical surface at a genuine
angle, so the dot product is visible rather than trivially normal.
The equation is built in stages, with a 2-D close-up for D . dS and then
a sum over patches of the whole closed surface.

Nothing is derived here: every step is a reading of the symbols.
"""

from gl_common import *


class FluxAndEnclosedCharge(GaussScene):
    KICKER = "Lecture 3 · From Flux to Charge"
    TITLE = "Question 3 · Can We Measure the Enclosed Charge?"

    R = 1.90
    C = np.array([1.52, 0.0, 0.10])
    RAY_START = 0.44
    RAY_OVER = 0.36

    def construct(self):
        T = dict(
            q_in=0.8,
            charge_in=1.0,
            field_in=2.0,
            panel_in=0.8,
            step=0.8,
            patch_in=1.2,
            close_in=1.2,
            close_out=0.8,
            answer=1.0,
            orbit=4.0,
        )

        self.show_header(self.KICKER, self.TITLE, title_size=25, run_time=0.8)

        question = question_text(
            [
                "Can we determine the charge enclosed simply by",
                "measuring the total electric flux through a closed surface?",
            ],
            size=24,
            width=9.4,
        )
        question.move_to(DOWN * 2.95)
        self.overlay_in(question, run_time=T["q_in"])
        self.pause(3.6)

        # ------------------------------------------------------------------
        # Off-centre charge inside a spherical Gaussian surface
        # ------------------------------------------------------------------
        shape = sphere_shape(self.R)
        surf = surface_mobject(shape, fill_opacity=0.045,
                               stroke_opacity=0.42)

        charge = Charge3D(+1, radius=0.28, position=self.C)
        self.add_charge(charge)

        dirs = fibonacci_directions(24)
        rays = VGroup()
        hits = []
        for d in dirs:
            d = unit(d)
            b = float(np.dot(self.C, d))
            disc = b * b + self.R ** 2 - float(np.dot(self.C, self.C))
            t = -b + np.sqrt(max(disc, 0.0))
            hits.append(t)
            tail = self.C + self.RAY_START * d
            length = (t - self.RAY_START) + self.RAY_OVER
            rays.add(arrow3d(
                tail, d, length, color=D_COLOR, thickness=0.009,
                tip_height=0.14, tip_radius=0.048, opacity=0.92,
            ))

        dots = VGroup(*[
            Dot3D(point=self.C + t * d, radius=0.045, color=D_COLOR,
                  resolution=(8, 8))
            for d, t in zip(dirs, hits)
        ])

        self.play(
            FadeIn(charge, shift=UP * 0.06),
            FadeIn(surf),
            run_time=T["charge_in"],
        )
        self.play(
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in rays],
                        lag_ratio=0.015),
            FadeIn(dots),
            run_time=T["field_in"],
        )
        self.pause(2.6)

        # ------------------------------------------------------------------
        # Equation panel, revealed in stages
        # ------------------------------------------------------------------
        self.overlay_out(question, run_time=0.5)

        eq = gauss_equation(42)
        eq.move_to(DOWN * 2.86)
        eq.set_opacity(0.0)
        panel = RoundedRectangle(
            width=eq.width + 1.16,
            height=eq.height + 0.76,
            corner_radius=0.11,
            fill_color=PANEL,
            fill_opacity=1.0,
            stroke_color=BORDER,
            stroke_width=1.3,
        ).move_to(eq)
        panel.set_opacity(0.0)
        self.add_fixed_in_frame_mobjects(panel, eq)
        self.play(panel.animate.set_opacity(1.0), run_time=T["panel_in"])

        stage_holder = {}

        def set_stage(text, run_time=0.7):
            new = txt(text, 21, INK_MUTED)
            new.move_to(UP * 2.58)
            if new.width > 8.6:
                new.scale_to_fit_width(8.6)
            self.add_fixed_in_frame_mobjects(new)
            new.set_opacity(0.0)
            old = stage_holder.get("m")
            if old is None:
                self.play(new.animate.set_opacity(1.0), run_time=run_time)
            else:
                self.play(old.animate.set_opacity(0.0),
                          new.animate.set_opacity(1.0), run_time=run_time)
                self.remove(old)
                self.unfix(old)
            stage_holder["m"] = new
            return new

        def clear_stage(run_time=0.5):
            old = stage_holder.get("m")
            if old is not None:
                self.play(old.animate.set_opacity(0.0), run_time=run_time)
                self.remove(old)
                self.unfix(old)
                stage_holder["m"] = None

        # -- A. the closed surface S --------------------------------------
        set_stage("S — a complete closed surface")
        self.play(
            eq[0].animate.set_opacity(1.0),
            surf.animate.set_stroke(opacity=0.92),
            run_time=T["step"],
        )
        self.pause(3.6)

        # -- B. the flux density D ----------------------------------------
        set_stage("D — the flux density at every point of S")
        self.play(eq[1].animate.set_opacity(1.0), run_time=T["step"])
        self.play(rays.animate.set_opacity(1.0),
                  dots.animate.set_opacity(1.0), run_time=0.7)
        self.pause(3.0)

        # -- C. the area vector dS ----------------------------------------
        set_stage("dS — the outward area vector of a small patch")
        # A patch high on the near side: the angle between D and dS stays
        # wide when the camera projects it, so theta is readable in 3-D.
        d_patch = unit(np.array([0.628, 0.330, 0.705]))
        p_patch = shape.point(d_patch)
        patch_group, area_patch, area_normal, patch_lab = surface_patch(
            shape, d_patch, half_u=0.34, half_v=0.34,
            normal_len=0.86, normal_label=r"d\vec S",
        )
        patch_group.remove(patch_lab)
        patch_lab.move_to(p_patch + self.screen_offset(0.86, 0.72))
        patch_lab.set_opacity(0.0)
        self.billboard(patch_lab)
        self.add(patch_group)
        self.play(FadeIn(patch_group), patch_lab.animate.set_opacity(1.0),
                  run_time=T["patch_in"])
        self.play(eq[2].animate.set_opacity(1.0),
                  eq[3].animate.set_opacity(1.0), run_time=T["step"])

        # Local D at the patch, the angle theta, and its normal component.
        n_patch = shape.normal(d_patch)
        d_local = unit(p_patch - self.C)
        cos_here = float(np.dot(n_patch, d_local))

        L_D = 1.85
        d_start = p_patch - 0.95 * d_local
        d_tip = p_patch + d_local * (L_D - 0.95)
        d_arrow = arrow3d(
            d_start, d_local, L_D,
            color=D_COLOR, thickness=0.020,
            tip_height=0.15, tip_radius=0.055,
        )
        d_lab = math(r"\vec D", 30, D_COLOR)
        d_lab.move_to(p_patch + self.screen_offset(0.16, 1.04))
        self.billboard(d_lab)

        theta_patch = math(r"\theta", 30, RUST)
        theta_patch.move_to(p_patch + self.screen_offset(0.36, 0.64))
        self.billboard(theta_patch)
        angle_arc = arc3d(p_patch, n_patch, d_local, radius=0.52,
                          color=RUST, stroke_width=2.2)

        # The normal component: project the tip of D onto the outward normal.
        L = float(np.linalg.norm(d_tip - p_patch))
        proj_end = p_patch + n_patch * (L * cos_here)
        proj = Line(p_patch, proj_end, color=NORMAL, stroke_width=8)
        proj.set_stroke(opacity=0.30)
        drop = DashedLine(
            d_tip, proj_end,
            color=NORMAL_SOFT, stroke_width=1.6, dash_length=0.07,
        )
        self.play(
            FadeIn(angle_arc), FadeIn(theta_patch), FadeIn(d_lab),
            FadeIn(d_arrow),
            run_time=0.9,
        )
        self.play(FadeIn(proj), FadeIn(drop), run_time=0.7)
        self.pause(3.6)

        # ------------------------------------------------------------------
        # 2-D close-up: D, dS, theta and D cos(theta)
        # ------------------------------------------------------------------
        clear_stage(run_time=0.4)

        def set_art_alpha(alpha, run_time):
            """Dim the 3-D context without flattening filled shapes."""
            anims = [
                mob.animate.set_opacity(alpha)
                for mob in (rays, dots, d_arrow, angle_arc, d_lab,
                            theta_patch, patch_lab, proj, drop, area_normal)
            ]
            anims.append(
                area_patch.animate.set_fill(opacity=0.32 * alpha)
                .set_stroke(opacity=alpha)
            )
            anims.append(surf.animate.set_stroke(opacity=0.92 * alpha))
            self.play(*anims, run_time=run_time)

        set_art_alpha(0.10, 0.8)

        pc = UP * 1.05
        panel2 = close_up_panel(width=6.2, height=3.1).move_to(pc)
        sheet_c = pc + LEFT * 0.55 + DOWN * 0.30
        th = 52 * DEGREES
        d_len = 1.60

        sheet = make_sheet(sheet_c, height=1.60, width=0.50,
                           angle=th, fill_opacity=0.22)
        d2 = field_arrow(
            sheet_c, sheet_c + RIGHT * d_len,
            color=D_COLOR, stroke_width=3.0, tip_length=0.18,
        )
        n_dir = rot2(RIGHT, th)
        n2 = normal_arrow(sheet_c, n_dir, length=d_len,
                          color=NORMAL, show_label=False)
        proj2 = Line(
            sheet_c, sheet_c + n_dir * (d_len * np.cos(th)),
            color=NORMAL, stroke_width=8,
        )
        proj2.set_stroke(opacity=0.30)
        drop2 = DashedLine(
            sheet_c + RIGHT * d_len,
            sheet_c + n_dir * (d_len * np.cos(th)),
            color=NORMAL_SOFT, stroke_width=1.7, dash_length=0.08,
        )
        arc2 = Arc(
            radius=0.72, start_angle=0.0, angle=th,
            arc_center=sheet_c, color=RUST, stroke_width=2.3,
        )
        lab_d = math(r"\vec D", 32, D_COLOR).move_to(
            sheet_c + RIGHT * (d_len + 0.34) + UP * 0.18
        )
        lab_ds = math(r"d\vec S", 30, NORMAL).move_to(
            sheet_c + n_dir * (d_len + 0.30)
        )
        lab_th = math(r"\theta", 30, RUST).move_to(
            sheet_c + 0.92 * radial_dir(th / 2)
        )

        base2 = VGroup(
            panel2, sheet, d2, n2, lab_d, lab_ds, arc2, lab_th,
        )
        self.add_fixed_in_frame_mobjects(base2)
        self.play(FadeIn(base2), run_time=T["close_in"])
        self.pause(2.0)

        extra2 = VGroup(proj2, drop2)
        self.add_fixed_in_frame_mobjects(extra2)
        self.play(FadeIn(extra2), run_time=0.9)
        self.pause(2.6)

        formula = MathTex(
            r"d\Psi", "=", r"\vec{D}", r"\cdot", r"d\vec{S}", "=",
            r"D\cos\theta\,dS",
            font_size=32,
            color=INK,
        )
        formula[2].set_color(D_COLOR)
        formula[4].set_color(NORMAL)
        f_center = DOWN * 1.15
        formula.move_to(f_center)
        f_panel = RoundedRectangle(
            width=formula.width + 0.66,
            height=formula.height + 0.48,
            corner_radius=0.10,
            fill_color=PANEL,
            fill_opacity=1.0,
            stroke_color=BORDER,
            stroke_width=1.2,
        ).move_to(f_center)
        f_group = VGroup(f_panel, formula)
        f_group.set_opacity(0.0)
        self.add_fixed_in_frame_mobjects(f_group)
        self.play(f_group.animate.set_opacity(1.0), run_time=0.8)
        self.pause(3.4)

        self.play(f_group.animate.set_opacity(0.0),
                  base2.animate.set_opacity(0.0),
                  extra2.animate.set_opacity(0.0),
                  run_time=T["close_out"])
        for m in (f_group, base2, extra2):
            self.remove(m)
            self.unfix(m)
        set_art_alpha(1.0, 0.8)

        # ------------------------------------------------------------------
        # E. sum over patches of the whole closed surface
        # ------------------------------------------------------------------
        set_stage("Add the signed D·dS contributions over S")

        # Patch directions on the camera-facing hemisphere.
        cam_phi = self.camera.get_phi()
        cam_theta = self.camera.get_theta()
        view_dir = np.array([
            np.sin(cam_phi) * np.cos(cam_theta),
            np.sin(cam_phi) * np.sin(cam_theta),
            np.cos(cam_phi),
        ])
        front = [d for d in fibonacci_directions(34)
                 if float(np.dot(unit(d), view_dir)) > 0.40]
        picks = front[:8]
        others = VGroup()
        pluses = VGroup()
        for d in picks:
            q = patch_quad(shape, d, half_u=0.30, half_v=0.30,
                           fill_opacity=0.40)
            others.add(q)
            pl = txt("+", 20, RUST, "MEDIUM")
            pl.move_to(shape.point(d) + shape.normal(d) * 0.24)
            pl.set_opacity(0.0)
            pluses.add(pl)
            self.billboard(pl)
        self.play(
            LaggedStart(
                *[FadeIn(q, scale=0.6) for q in others],
                lag_ratio=0.10,
            ),
            LaggedStart(
                *[p.animate.set_opacity(1.0) for p in pluses],
                lag_ratio=0.10,
            ),
            run_time=2.8,
        )
        self.pause(4.0)

        # ------------------------------------------------------------------
        # F. the enclosed charge
        # ------------------------------------------------------------------
        set_stage("Q enclosed — the net charge inside S")
        halo = charge.halo(opacity=0.0, scale=1.85)
        self.add(halo)
        self.play(
            surf.animate.set_stroke(opacity=0.18),
            rays.animate.set_opacity(0.35),
            dots.animate.set_opacity(0.35),
            halo.animate.set_opacity(0.26),
            eq[4].animate.set_opacity(1.0),
            eq[5].animate.set_opacity(1.0),
            run_time=T["answer"],
        )
        self.play(halo.animate.scale(1.18), run_time=1.2,
                  rate_func=there_and_back)
        self.pause(4.0)

        # Final reading of the statement.
        set_stage("signed total outward flux  =  net enclosed charge")
        self.pause(5.0)

        self.orbit(d_theta=0.20, d_phi=0.02, run_time=T["orbit"])
        self.pause(1.8)
