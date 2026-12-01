"""Scene 7b — the cylinder: a surface matched to a line of charge.

D of a line charge points radially away from the line.  A coaxial cylinder
therefore has two kinds of face: the curved side, which D pierces head-on,
and the two flat caps, which D runs along.  Only the side contributes.
"""

from gl_common import *


def coloured_math(parts, colours, size):
    m = MathTex(*parts, font_size=size)
    for i, c in enumerate(colours):
        m[i].set_color(c)
    return m


class CylindricalSurface(GaussScene):
    KICKER = "Lecture 3 · Choosing a Surface"
    TITLE = "A Cylinder for a Line of Charge"

    R = 1.30
    H = 2.50
    ROD_H = 4.20

    # Faint outer cylinder: side area x1.5, 1.5x probes, D reduced by 1.5.
    COMPARE_SCALE = 1.50
    OUTER_PROBES = 18
    PROBE_LEN_R = 0.42

    def construct(self):
        T = dict(
            rod_in=1.2,
            surf_in=1.0,
            field_in=1.8,
            patch_in=1.2,
            cap_in=1.3,
            row_in=0.65,
            flash=0.85,
            card_in=0.9,
            orbit=4.0,
        )

        phi, theta, zoom = (
            CAM_MAIN["phi"], CAM_MAIN["theta"], CAM_MAIN["zoom"]
        )
        right, up, view = screen_axes(phi, theta)

        self.show_header(self.KICKER, self.TITLE, title_size=28,
                         run_time=0.8)

        C = screen_offset(-1.95, 0.0, phi=phi, theta=theta, zoom=zoom)

        # ------------------------------------------------------------------
        # The line of charge
        # ------------------------------------------------------------------
        rod = Cylinder(
            radius=0.060,
            height=self.ROD_H,
            fill_color=POS,
            fill_opacity=1.0,
            checkerboard_colors=False,
            resolution=(12, 24),
        )
        rod.move_to(C)
        rod.set_stroke(width=0)
        self.play(GrowFromCenter(rod), run_time=T["rod_in"])

        rod_lab = txt("line of charge", 19, INK_MUTED)
        rod_lab.move_to(np.array([-1.95, -2.06, 0.0]))
        self.overlay_in(rod_lab, run_time=0.5)
        self.pause(1.8)

        # ------------------------------------------------------------------
        # The coaxial Gaussian cylinder
        # ------------------------------------------------------------------
        gauss = cylinder_surface(
            center=C, radius=self.R, height=self.H,
            fill_opacity=0.050, stroke_opacity=0.50,
            resolution=(6, 48),
        )
        self.play(FadeIn(gauss), run_time=T["surf_in"])
        self.pause(2.2)

        # ------------------------------------------------------------------
        # Eight radial D arrows in a horizontal slice
        # ------------------------------------------------------------------
        z0 = 0.15
        dirs = [
            np.array([np.cos(TAU * i / 8), np.sin(TAU * i / 8), 0.0])
            for i in range(8)
        ]
        rays = VGroup(*[
            arrow3d(
                C + d * 0.10 + np.array([0.0, 0.0, z0]), d, 1.55,
                color=D_COLOR, thickness=0.009,
                tip_height=0.14, tip_radius=0.048,
            )
            for d in dirs
        ])
        self.play(
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in rays],
                        lag_ratio=0.06),
            run_time=T["field_in"],
        )
        self.pause(2.4)

        # ------------------------------------------------------------------
        # Three patches on the curved side
        # ------------------------------------------------------------------
        patch_specs = [(-70, 0.15), (-15, 0.15), (25, 0.15)]
        patches = VGroup()
        patch_points = []
        patch_normals = []
        for a_deg, z in patch_specs:
            quad, p, n = cylinder_patch(
                C, self.R, np.radians(a_deg), z,
                half_ang=0.10, half_h=0.26, fill_opacity=0.45,
            )
            patches.add(quad)
            patch_points.append(p)
            patch_normals.append(n)

        self.play(
            LaggedStart(*[FadeIn(p, scale=0.7) for p in patches],
                        lag_ratio=0.22),
            run_time=T["patch_in"],
        )
        self.pause(1.8)

        # The +25 degree patch has a much larger screen-plane component.
        # The old -70 degree patch foreshortened dS into a short stub.
        ds_side = arrow3d(
            patch_points[2], patch_normals[2], 0.52, color=NORMAL,
            thickness=0.020, tip_height=0.15, tip_radius=0.058,
        )
        ds_side_lab = math(r"d\vec S", 25, NORMAL)
        ds_side_lab.move_to(
            patch_points[2] + patch_normals[2] * 0.82
            + self.screen_offset(-0.16, 0.12)
        )
        ds_side_lab.set_opacity(0.0)
        self.billboard(ds_side_lab)
        self.play(
            GrowFromPoint(ds_side, patch_points[2]),
            ds_side_lab.animate.set_opacity(1.0),
            run_time=0.8,
        )
        self.pause(2.0)

        # ------------------------------------------------------------------
        # The top cap: D runs along the face, dS stands straight up
        # ------------------------------------------------------------------
        a_cap = 0.0
        r_cap = 0.85
        p_cap = C + np.array([
            r_cap * np.cos(a_cap), r_cap * np.sin(a_cap), self.H / 2.0
        ])
        rad = np.array([np.cos(a_cap), np.sin(a_cap), 0.0])
        tang = np.array([-np.sin(a_cap), np.cos(a_cap), 0.0])

        cap_patch = plane_patch(
            p_cap, rad, tang, half_u=0.19, half_v=0.19,
            fill_opacity=0.48,
        )
        cap_d = arrow3d(
            p_cap, rad, 0.40, color=D_COLOR,
            thickness=0.011, tip_height=0.14, tip_radius=0.048,
        )
        cap_ds = arrow3d(
            p_cap, Z_AXIS, 0.58, color=NORMAL,
            thickness=0.020, tip_height=0.15, tip_radius=0.058,
        )
        angle_mark = right_angle_3d(p_cap, rad, Z_AXIS, size=0.13)
        angle_lab = math(r"90^\circ", 21, RUST)
        angle_lab.move_to(
            p_cap + rad * 0.20 + Z_AXIS * 0.20
            + self.screen_offset(0.16, 0.02)
        )
        angle_lab.set_opacity(0.0)
        self.billboard(angle_lab)

        cap_ds_lab = math(r"d\vec S", 25, NORMAL)
        cap_ds_lab.move_to(
            p_cap + Z_AXIS * 0.90 + self.screen_offset(0.20, 0.06)
        )
        cap_ds_lab.set_opacity(0.0)
        self.billboard(cap_ds_lab)

        self.play(
            FadeIn(cap_patch, scale=0.7),
            GrowFromPoint(cap_d, p_cap),
            GrowFromPoint(cap_ds, p_cap),
            Create(angle_mark),
            angle_lab.animate.set_opacity(1.0),
            cap_ds_lab.animate.set_opacity(1.0),
            run_time=T["cap_in"],
        )
        self.pause(2.6)

        cap1 = txt("A cylinder matches the symmetry of a line of charge.",
                   21, INK_MUTED)
        cap1.move_to(DOWN * 3.18)
        self.overlay_in(cap1, run_time=0.6)

        cap2 = txt("The flat caps are edge-on to D, so they add nothing.",
                   21, INK_MUTED)
        cap2.move_to(DOWN * 3.18)
        self.add_fixed_in_frame_mobjects(cap2)
        cap2.set_opacity(0.0)
        self.play(cap1.animate.set_opacity(0.0),
                  cap2.animate.set_opacity(1.0), run_time=0.5)
        self.remove(cap1)
        self.unfix(cap1)
        self.pause(1.8)

        # A faint wider cylinder shows the line-charge scaling: side area
        # grows like r, so there are more equal-area side patches, while
        # D falls like 1/r.  This is not the inverse-square point-charge law.
        r_out = self.R * self.COMPARE_SCALE
        outer_surf = cylinder_surface(
            C, radius=r_out, height=self.H,
            fill_opacity=0.018, stroke_opacity=0.24,
            cap_opacity=0.0, cap_stroke_opacity=0.0,
        )
        outer_len = self.PROBE_LEN_R / self.COMPARE_SCALE
        outer_probes = VGroup()
        per_ring = self.OUTER_PROBES // 2
        for j, z in enumerate((-0.48, 0.48)):
            for i in range(per_ring):
                a = 2 * PI * (i + 0.5) / per_ring + 0.10 + 0.16 * j
                n = np.array([np.cos(a), np.sin(a), 0.0])
                p = C + r_out * n + z * Z_AXIS
                outer_probes.add(arrow3d(
                    p, n, outer_len, color=D_COLOR,
                    thickness=0.009, tip_height=0.11, tip_radius=0.045,
                    opacity=0.62,
                ))
        cap_compare = txt("Farther from the line: more patches, D falls as 1/r.",
                          21, INK_MUTED)
        cap_compare.move_to(DOWN * 3.18)
        self.add_fixed_in_frame_mobjects(cap_compare)
        cap_compare.set_opacity(0.0)
        self.play(
            FadeIn(outer_surf),
            LaggedStart(*[FadeIn(p) for p in outer_probes], lag_ratio=0.018),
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

        # A quiet label for the surface itself.
        s_lab = math("S", 29, SURFACE_DARK)
        s_lab.move_to(C + self.screen_offset(1.42, -1.22))
        s_lab.set_opacity(0.0)
        self.billboard(s_lab)
        self.play(s_lab.animate.set_opacity(1.0), run_time=0.5)

        # ------------------------------------------------------------------
        # Why only the side contributes
        # ------------------------------------------------------------------
        rows = VGroup(
            callout_row(r"\vec D\parallel d\vec S", "on the curved side",
                        NORMAL, width=5.0),
            callout_row(r"\vec D\perp d\vec S", "on the two flat caps",
                        D_COLOR, width=5.0),
            callout_row("0", "flux through those caps", INK_MUTED,
                        width=5.0, symbol_size=24),
        )
        x_left = 0.80
        top = 2.10
        for i, row in enumerate(rows):
            row.move_to(np.array([
                x_left + 2.50,
                top - 0.31 - i * 0.78,
                0.0,
            ]))

        self.overlay_in(rows[0], run_time=T["row_in"])
        self.play(Indicate(patches, color=PATCH, scale_factor=1.05),
                  run_time=T["flash"])
        self.pause(1.6)

        cap_group = VGroup(cap_patch, cap_d, cap_ds, angle_mark)
        self.overlay_in(rows[1], run_time=T["row_in"])
        self.play(Indicate(cap_group, color=PATCH, scale_factor=1.06),
                  run_time=T["flash"])
        self.pause(1.6)

        self.overlay_in(rows[2], run_time=T["row_in"])
        self.pause(1.6)

        # ------------------------------------------------------------------
        # The surviving piece of the surface integral
        # ------------------------------------------------------------------
        f = coloured_math(
            [r"\oint_S", r"\vec D", r"\cdot", r"d\vec S", "=",
             r"D", r"\,(2\pi r L)", "=", r"Q_{\mathrm{enc}}"],
            [INK, D_COLOR, INK, NORMAL, INK,
             D_COLOR, INK, INK, RUST],
            22,
        )
        note = txt("only the curved side contributes", 16, INK_MUTED)
        content = VGroup(f, note).arrange(DOWN, buff=0.10)
        card = RoundedRectangle(
            width=f.width + 1.00,
            height=content.height + 0.56,
            corner_radius=0.10,
            fill_color=PANEL,
            fill_opacity=1.0,
            stroke_color=RUST,
            stroke_width=1.3,
        )
        content.move_to(card)
        card = VGroup(card, content)
        card.move_to(np.array([
            x_left + card.width / 2.0,
            rows[2].get_bottom()[1] - 0.30 - card.height / 2.0,
            0.0,
        ]))
        self.overlay_in(card, run_time=T["card_in"])
        self.play(Indicate(f[8], color=RUST, scale_factor=1.14),
                  run_time=T["flash"])
        self.pause(3.2)

        self.orbit(d_theta=0.20, d_phi=0.02, run_time=T["orbit"])
        self.pause(2.0)
