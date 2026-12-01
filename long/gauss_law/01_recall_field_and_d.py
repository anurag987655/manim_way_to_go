"""Scene 1 — recall E and D, then show why the angle matters.

Storyboard beats
----------------
1. Positive charge, radial E vectors, then a negative charge.
2. Crossfade E -> D and state D = eps0 E.
3. A local patch of a closed surface.  A small parallel bundle of D
   arrows crosses it.  The patch rotates; the bundle members that miss
   the patch dim, and the normal component D cos(theta) is shown.
4. The patch and bundle fade, a transparent sphere grows, handing off
   to Scene 2.
"""

from gl_common import *


class RecallFieldAndFluxDensity(GaussScene):
    KICKER = "Lecture 3 · Gauss's Law"
    TITLE = "Recalling Field and Flux Density"

    # Three nested Fibonacci shells sample a genuine 3-D volume.  Length is
    # an affine image of E ∝ 1/r², with a floor so distant arrows stay
    # visible.  Arrows are centred on their sample points, so a long arrow
    # near the charge never cuts through the outer shells.
    FIELD_SHELLS = ((0.85, 12), (1.40, 18), (2.00, 24))
    FIELD_LENGTH_INNER = 0.60
    FIELD_LENGTH_OUTER = 0.12
    FIELD_LINE_COUNT = 14

    def construct(self):
        T = dict(
            intro=1.1,
            lines_in=1.2,
            arrow_in=1.5,
            orbit=3.4,
            flip=1.8,
            d_in=1.3,
            focus=1.1,
            beam_in=1.5,
            rotate=2.8,
            sphere_in=1.6,
        )

        # Start a little wider and settle into the lecture camera.
        self.set_camera_orientation(**CAM_WIDE)
        head = self.show_header(self.KICKER, self.TITLE, run_time=0.8)
        self.move_camera(**CAM_MAIN, run_time=2.2)

        # ------------------------------------------------------------------
        # A. Positive charge: E points outward
        # ------------------------------------------------------------------
        charge = Charge3D(+1, radius=0.34)
        self.add_charge(charge)
        self.play(FadeIn(charge, shift=UP * 0.08), run_time=T["intro"])

        # View direction of the lecture camera (origin -> camera).  It is
        # used only to make arrows and lines nearer the viewer a little
        # brighter; the geometry itself is unaffected.
        ph0, th0 = CAM_MAIN["phi"], CAM_MAIN["theta"]
        view_dir = np.array([
            np.sin(ph0) * np.cos(th0),
            np.sin(ph0) * np.sin(th0),
            np.cos(ph0),
        ])

        line_dirs = shell_directions(self.FIELD_LINE_COUNT, spin=0.35)
        field_lines = radial_field_lines(
            line_dirs, inner_radius=0.38, outer_radius=2.35,
            color=FIELD, view_dir=view_dir,
        )
        e_arrows = radial_field_vectors(
            ORIGIN, self.FIELD_SHELLS, color=FIELD, view_dir=view_dir,
            length_inner=self.FIELD_LENGTH_INNER,
            length_outer=self.FIELD_LENGTH_OUTER,
        )
        self.play(
            LaggedStart(
                *[FadeIn(line) for line in field_lines],
                lag_ratio=0.035,
            ),
            run_time=T["lines_in"],
        )
        self.play(
            LaggedStart(
                *[GrowFromPoint(a, a.arrow_tail) for a in e_arrows],
                lag_ratio=0.018,
            ),
            run_time=T["arrow_in"],
        )

        legend = legend_chip(r"\vec E", "Electric field intensity", FIELD)
        legend.to_corner(UR, buff=0.42)
        self.overlay_in(legend, run_time=0.6)

        cap = txt("E points away from a positive charge.", 22, INK_MUTED)
        cap.move_to(DOWN * 3.35)
        self.overlay_in(cap, run_time=0.6)
        self.pause(1.6)

        # A sizeable sweep makes it unmistakable that the field fills space.
        self.orbit(d_theta=-0.70, d_phi=0.08, run_time=T["orbit"])
        self.pause(1.2)

        # ------------------------------------------------------------------
        # B. Reverse the source: E points inward
        # ------------------------------------------------------------------
        def reverse_field_anims():
            """Turn both vectors and field lines end-for-end."""
            return [
                LaggedStart(
                    *[
                        Rotate(
                            a, PI,
                            axis=tangent_basis(a.sample_direction)[0],
                            about_point=a.get_center(),
                        )
                        for a in e_arrows
                    ],
                    lag_ratio=0.015,
                ),
                LaggedStart(
                    *[
                        Rotate(
                            line, PI,
                            axis=tangent_basis(line.sample_direction)[0],
                            about_point=line.get_center(),
                        )
                        for line in field_lines
                    ],
                    lag_ratio=0.02,
                ),
            ]

        neg_symbol = charge_symbol(-1, int(charge.radius * 108))
        neg_symbol.move_to(charge.sphere.get_center())
        # Return half of the camera sweep while the field reverses.
        cam = self.camera
        self.move_camera(
            phi=cam.get_phi() - 0.04,
            theta=cam.get_theta() + 0.35,
            run_time=T["flip"],
            added_anims=[
                charge.sphere.animate.set_fill(NEG),
                Transform(charge.symbol, neg_symbol),
                *reverse_field_anims(),
            ],
        )

        cap2 = txt("E points toward a negative charge.", 22, INK_MUTED)
        cap2.move_to(DOWN * 3.35)
        self.add_fixed_in_frame_mobjects(cap2)
        cap2.set_opacity(0.0)
        self.play(
            cap.animate.set_opacity(0.0),
            cap2.animate.set_opacity(1.0),
            run_time=0.5,
        )
        self.remove(cap)
        self.unfix(cap)
        cap = cap2
        self.pause(2.4)

        # Back to a positive charge so the D discussion starts cleanly.
        pos_symbol = charge_symbol(+1, int(charge.radius * 108))
        pos_symbol.move_to(charge.sphere.get_center())
        cam = self.camera
        self.move_camera(
            phi=cam.get_phi() - 0.04,
            theta=cam.get_theta() + 0.35,
            run_time=T["flip"],
            added_anims=[
                charge.sphere.animate.set_fill(POS),
                Transform(charge.symbol, pos_symbol),
                *reverse_field_anims(),
            ],
        )
        cap3 = txt("A positive source gives an outward field.", 22, INK_MUTED)
        cap3.move_to(DOWN * 3.35)
        self.add_fixed_in_frame_mobjects(cap3)
        cap3.set_opacity(0.0)
        self.play(cap.animate.set_opacity(0.0),
                  cap3.animate.set_opacity(1.0), run_time=0.5)
        self.remove(cap)
        self.unfix(cap)
        cap = cap3
        self.pause(1.2)

        # ------------------------------------------------------------------
        # C. E -> D
        # ------------------------------------------------------------------
        d_arrows = radial_field_vectors(
            ORIGIN, self.FIELD_SHELLS, color=D_COLOR, view_dir=view_dir,
            length_inner=self.FIELD_LENGTH_INNER,
            length_outer=self.FIELD_LENGTH_OUTER,
        )
        self.play(
            Transform(e_arrows, d_arrows),
            field_lines.animate.set_color(D_COLOR),
            run_time=T["d_in"],
        )
        legend_d = legend_chip(r"\vec D", "Electric flux density", D_COLOR)
        legend_d.to_corner(UR, buff=0.42)
        self.add_fixed_in_frame_mobjects(legend_d)
        legend_d.set_opacity(0.0)
        self.play(legend.animate.set_opacity(0.0),
                  legend_d.animate.set_opacity(1.0), run_time=0.6)
        self.remove(legend)
        self.unfix(legend)
        legend = legend_d

        relation = formula_card(r"\vec D = \epsilon_0 \vec E", 34,
                                cap="in free space")
        relation.move_to(LEFT * 4.35 + UP * 0.55)
        self.overlay_in(relation, run_time=0.7)

        cap4 = txt("Flux density: flux per unit area normal to D.", 22, INK_MUTED)
        cap4.move_to(DOWN * 3.35)
        self.add_fixed_in_frame_mobjects(cap4)
        cap4.set_opacity(0.0)
        self.play(cap.animate.set_opacity(0.0),
                  cap4.animate.set_opacity(1.0), run_time=0.5)
        self.remove(cap)
        self.unfix(cap)
        cap = cap4
        self.pause(2.2)

        # ------------------------------------------------------------------
        # D. A local patch and the angle between D and dS
        # ------------------------------------------------------------------
        self.play(relation.animate.shift(DOWN * 0.15).set_opacity(0.0),
                  run_time=0.6)
        self.remove(relation)
        self.unfix(relation)

        # Camera basis, computed from the lecture camera preset.
        ph, th = CAM_MAIN["phi"], CAM_MAIN["theta"]
        e_r = np.array([
            np.sin(ph) * np.cos(th),
            np.sin(ph) * np.sin(th),
            np.cos(ph),
        ])
        scr_right = np.array([-np.sin(th), np.cos(th), 0.0])
        scr_up = np.array([
            -np.cos(ph) * np.cos(th),
            -np.cos(ph) * np.sin(th),
            np.sin(ph),
        ])
        # Local D direction.  A purely rightward choice projects edge-on;
        # too much screen-up pushes the whole construction into the title.
        # This reads as a clear ~25 degree diagonal and still comes towards
        # the viewer, so the patch and its normal have visible depth.
        k = unit(
            0.88 * scr_right + 0.42 * scr_up + 0.60 * e_r
        )                                          # beam / local D direction
        a = unit(scr_up - np.dot(scr_up, k) * k)  # rotation axis
        b0 = unit(np.cross(k, a))                 # second patch basis

        p0 = 2.55 * k
        ha = hb = 0.80

        def patch_basis(ang):
            n = np.cos(ang) * k - np.sin(ang) * b0
            b = np.cos(ang) * b0 + np.sin(ang) * k
            return n, b

        def make_patch(ang):
            n, b = patch_basis(ang)
            pts = [
                p0 - ha * a - hb * b,
                p0 + ha * a - hb * b,
                p0 + ha * a + hb * b,
                p0 - ha * a + hb * b,
            ]
            return Polygon(
                *pts,
                fill_color=PATCH,
                fill_opacity=0.36,
                stroke_color=NORMAL,
                stroke_width=2.2,
            )

        def make_normal(ang):
            n, _ = patch_basis(ang)
            return arrow3d(
                p0, n, 1.05, color=NORMAL,
                thickness=0.032, tip_height=0.20, tip_radius=0.075,
            )

        # Start slightly tilted so D and dS are never indistinguishable.
        ang_start = 10 * DEGREES
        ang_target = 55 * DEGREES
        n0, _ = patch_basis(ang_start)
        n1, _ = patch_basis(ang_target)

        patch0 = make_patch(ang_start)
        patch1 = make_patch(ang_target)
        normal0 = make_normal(ang_start)
        normal1 = make_normal(ang_target)

        arc0 = arc3d(p0, k, n0, radius=0.50, color=RUST)
        arc1 = arc3d(p0, k, n1, radius=0.50, color=RUST)
        theta_lab0 = math(r"\theta", 32, RUST).move_to(
            p0 + 0.70 * arc_mid_dir(k, n0)
        )
        theta_lab1 = math(r"\theta", 32, RUST).move_to(
            p0 + 0.70 * arc_mid_dir(k, n1)
        )
        ds_lab0 = math(r"d\vec S", 32, NORMAL).move_to(p0 + n0 * 1.34)
        ds_lab1 = math(r"d\vec S", 32, NORMAL).move_to(p0 + n1 * 1.34)
        self.billboards([theta_lab0, ds_lab0])
        theta_lab0.set_opacity(0.0)
        ds_lab0.set_opacity(0.0)

        # A sparse bundle leaves an open channel around the dS arrow.
        # The outer rays are the ones that miss after the patch rotates.
        offsets = [-0.58, 0.0, 0.58]
        beam = []
        for al in offsets:
            for be in offsets:
                if al == 0.0 and be == 0.0:
                    continue
                tail = p0 + al * a + be * b0 - 1.25 * k
                arr = arrow3d(
                    tail, k, 2.00, color=D_COLOR,
                    thickness=0.014, tip_height=0.18, tip_radius=0.064,
                )
                arr.beta = be
                beam.append(arr)
        beam = VGroup(*beam)

        # One bold representative D arrow, drawn beside the patch so it
        # cannot hide underneath the bundle or the surface normal.
        d_bold = arrow3d(
            p0 - 1.05 * a - 0.95 * k, k, 1.45, color=D_COLOR,
            thickness=0.035, tip_height=0.22, tip_radius=0.09,
        )
        d_lab = math(r"\vec D", 34, D_COLOR)
        d_lab.move_to(p0 - 1.13 * a + 0.62 * k)
        self.billboard(d_lab)

        self.play(
            e_arrows.animate.set_opacity(0.10),
            field_lines.animate.set_opacity(0.12),
            LaggedStart(*[GrowFromPoint(x, x.arrow_tail) for x in beam],
                        lag_ratio=0.04),
            GrowFromPoint(d_bold, d_bold.arrow_tail),
            run_time=T["beam_in"],
        )
        self.play(
            FadeIn(patch0),
            FadeIn(arc0),
            FadeIn(normal0),
            theta_lab0.animate.set_opacity(1.0),
            ds_lab0.animate.set_opacity(1.0),
            run_time=0.6,
        )
        self.pause(1.8)

        # Rotate the patch; rays that miss the patch dim as cos(theta) falls.
        miss = [x for x in beam if abs(x.beta) > hb * np.cos(ang_target) + 1e-6]
        self.play(
            Transform(patch0, patch1),
            Transform(normal0, normal1),
            Transform(arc0, arc1),
            Transform(theta_lab0, theta_lab1),
            Transform(ds_lab0, ds_lab1),
            *[x.animate.set_opacity(0.16) for x in miss],
            run_time=T["rotate"],
            rate_func=smooth,
        )
        self.pause(1.4)

        note_text = txt("Only the normal component contributes.", 22, INK)
        note_math = math(r"d\Psi = D\cos\theta\,dS", 30, INK)
        note_body = VGroup(note_text, note_math).arrange(DOWN, buff=0.14)
        note_card_m = RoundedRectangle(
            width=note_body.width + 0.70,
            height=note_body.height + 0.52,
            corner_radius=0.10,
            fill_color=PANEL,
            fill_opacity=1.0,
            stroke_color=BORDER,
            stroke_width=1.2,
        ).move_to(note_body)
        note = VGroup(note_card_m, note_body)
        if note.width > 6.2:
            note.scale_to_fit_width(6.2)
        note.move_to(DOWN * 2.35)
        self.overlay_in(note, run_time=0.7)
        self.pause(3.0)

        # ------------------------------------------------------------------
        # E. Hand-off: everything is enclosed by a closed surface
        # ------------------------------------------------------------------
        self.overlay_out(note, run_time=0.6)
        self.fade_out_3d(patch0, normal0, arc0, d_lab, theta_lab0, ds_lab0,
                         run_time=0.6)
        self.play(
            beam.animate.set_opacity(0.0),
            d_bold.animate.set_opacity(0.0),
            run_time=0.5,
        )
        self.remove(beam, d_bold)
        self.unfix(beam)

        shape = sphere_shape(1.20)
        surf = surface_mobject(shape, fill_opacity=0.05,
                               stroke_opacity=0.50)
        self.play(
            FadeIn(surf),
            e_arrows.animate.set_opacity(0.55),
            field_lines.animate.set_opacity(0.30),
            run_time=T["sphere_in"],
        )

        cap5 = txt("Closed surfaces come next.", 22, INK_MUTED)
        cap5.move_to(DOWN * 3.35)
        self.add_fixed_in_frame_mobjects(cap5)
        cap5.set_opacity(0.0)
        self.play(cap.animate.set_opacity(0.0),
                  cap5.animate.set_opacity(1.0), run_time=0.5)
        self.remove(cap)
        self.unfix(cap)
        cap = cap5
        self.pause(3.2)

        # A gentle orbit and a clean exit.
        self.orbit(d_theta=0.12, d_phi=-0.02, run_time=3.0)
        self.pause(1.0)
