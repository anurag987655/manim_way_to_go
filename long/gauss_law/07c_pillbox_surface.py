"""Scene 7c — the pillbox: a surface matched to a flat sheet of charge.

D leaves a uniformly charged sheet perpendicular to it, pointing away from
the sheet on both faces.  A small cylinder -- a pillbox -- straddles the
sheet.  D pierces the two flat caps head-on and runs along the curved
side, so only the caps contribute:  ∮ D·dS = 2 D A = Q_enc.

As in 7a and 7b, the point is *why this surface is the convenient one*.
"""

from gl_common import *


def coloured_math(parts, colours, size):
    m = MathTex(*parts, font_size=size)
    for i, c in enumerate(colours):
        m[i].set_color(c)
    return m


class PillboxSurface(GaussScene):
    KICKER = "Lecture 3 · Choosing a Surface"
    TITLE = "A Pillbox for a Charged Sheet"

    R = 1.30          # pillbox radius
    H = 1.60          # pillbox height
    HALF_U = 2.80     # half extent of the sheet, along x
    HALF_V = 1.80     # half extent of the sheet, along y

    # Wider pillbox: cap area x2.25, more probes, but D is distance-independent.
    COMPARE_SCALE = 1.50
    OUTER_PROBES = 18
    PROBE_LEN = 0.34

    def construct(self):
        T = dict(
            sheet_in=1.0,
            disk_in=0.9,
            surf_in=1.0,
            field_in=1.8,
            patch_in=1.2,
            normal_in=0.9,
            side_in=1.3,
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

        prompt = txt("Spread the charge over a large flat sheet.", 23,
                     INK_MUTED)
        prompt.move_to(UP * 2.48)
        self.overlay_in(prompt, run_time=0.7)
        self.pause(1.2)

        C = screen_offset(-2.45, -0.45, phi=phi, theta=theta, zoom=zoom)

        # ------------------------------------------------------------------
        # The charged sheet
        # ------------------------------------------------------------------
        sheet = plane_quad(
            C, RIGHT, UP,
            half_u=self.HALF_U, half_v=self.HALF_V,
            fill_color=PATCH, fill_opacity=0.10,
            stroke_color=NORMAL, stroke_width=1.1,
            stroke_opacity=0.50,
        )
        grid = VGroup()
        for i in range(-2, 3):
            off = i * 0.60
            grid.add(Line3D(
                C + off * UP - self.HALF_U * RIGHT,
                C + off * UP + self.HALF_U * RIGHT,
                thickness=0.0022, color=NORMAL, resolution=(2, 2),
            ))
            off = i * 0.56
            grid.add(Line3D(
                C + off * RIGHT - self.HALF_V * UP,
                C + off * RIGHT + self.HALF_V * UP,
                thickness=0.0022, color=NORMAL, resolution=(2, 2),
            ))
        grid.set_stroke(opacity=0.18)

        self.play(FadeIn(sheet), *[Create(g) for g in grid],
                  run_time=T["sheet_in"])
        self.pause(1.8)

        sheet_lab = txt("charged sheet", 19, INK_MUTED)
        sheet_lab.move_to(np.array([-4.85, -0.64, 0.0]))
        self.overlay_in(sheet_lab, run_time=0.5)
        self.pause(1.4)

        # The part of the sheet inside the pillbox is the enclosed charge.
        disk = disk_cap(C, self.R, Z_AXIS, fill_opacity=0.26,
                        stroke_opacity=0.65, stroke_width=1.2)
        disk.set_fill(PATCH, opacity=0.26)
        self.play(FadeIn(disk), run_time=T["disk_in"])
        self.pause(1.8)

        # ------------------------------------------------------------------
        # The pillbox
        # ------------------------------------------------------------------
        gauss = cylinder_surface(
            center=C, radius=self.R, height=self.H,
            fill_opacity=0.045, stroke_opacity=0.52,
            resolution=(6, 48),
        )
        self.play(FadeIn(gauss), run_time=T["surf_in"])
        self.pause(2.0)

        s_lab = math("S", 29, SURFACE_DARK)
        s_lab.move_to(C + self.screen_offset(1.75, 0.0))
        s_lab.set_opacity(0.0)
        self.billboard(s_lab)

        # ------------------------------------------------------------------
        # The field leaving both faces of the sheet
        # ------------------------------------------------------------------
        cols = [(0.0, 0.0), (0.58, 0.0), (-0.58, 0.0),
                (0.0, 0.58), (0.0, -0.58)]
        field = VGroup()
        for x, y in cols:
            top = C + np.array([x, y, self.H / 2.0 + 0.15])
            field.add(arrow3d(
                top, Z_AXIS, 0.85, color=D_COLOR, thickness=0.009,
                tip_height=0.15, tip_radius=0.050,
            ))
            bot = C + np.array([x, y, -self.H / 2.0 - 0.15])
            field.add(arrow3d(
                bot, -Z_AXIS, 0.85, color=D_COLOR, thickness=0.009,
                tip_height=0.15, tip_radius=0.050,
            ))
        self.play(
            *[GrowFromPoint(a, a.arrow_tail) for a in field],
            run_time=T["field_in"],
        )
        self.pause(2.2)

        cap1 = txt("A pillbox straddles the sheet.", 21, INK_MUTED)
        cap1.move_to(DOWN * 3.18)
        self.overlay_in(cap1, run_time=0.6)
        self.pause(1.8)

        # ------------------------------------------------------------------
        # Three patches on the top cap
        # ------------------------------------------------------------------
        patch_angles = [90, 210, 330]
        cap_patches = VGroup()
        cap_points = []
        for a_deg in patch_angles:
            a = np.radians(a_deg)
            p = C + np.array([
                0.62 * np.cos(a), 0.62 * np.sin(a), self.H / 2.0
            ])
            cap_points.append(p)
            cap_patches.add(plane_patch(
                p, RIGHT, UP, half_u=0.19, half_v=0.19,
                fill_opacity=0.46,
            ))
        self.play(
            LaggedStart(*[FadeIn(p, scale=0.7) for p in cap_patches],
                        lag_ratio=0.20),
            run_time=T["patch_in"],
        )
        self.pause(1.6)

        # One patch gets its outward dS.  On this face dS is vertical,
        # exactly like D.
        p_ds = cap_points[2]
        ds_top = arrow3d(
            p_ds, Z_AXIS, 0.60, color=NORMAL,
            thickness=0.020, tip_height=0.15, tip_radius=0.058,
        )
        ds_top_lab = math(r"d\vec S", 25, NORMAL)
        ds_top_lab.move_to(
            p_ds + Z_AXIS * 0.82 + self.screen_offset(0.22, 0.02)
        )
        ds_top_lab.set_opacity(0.0)
        self.billboard(ds_top_lab)

        # D pierces another patch, so its head-on meeting is visible too.
        p_d = cap_points[0]
        d_through = arrow3d(
            p_d - Z_AXIS * 0.45, Z_AXIS, 1.20, color=D_COLOR,
            thickness=0.010, tip_height=0.15, tip_radius=0.050,
        )
        self.play(
            GrowFromPoint(ds_top, p_ds),
            ds_top_lab.animate.set_opacity(1.0),
            GrowFromPoint(d_through, d_through.arrow_tail),
            s_lab.animate.set_opacity(1.0),
            run_time=T["normal_in"],
        )
        self.pause(2.0)

        # ------------------------------------------------------------------
        # The curved side: D is tangent to the face, so nothing crosses it
        # ------------------------------------------------------------------
        # +25 degrees keeps the side normal well projected instead of
        # pointing almost straight at the camera.
        a_side = np.radians(25)
        side_quad, p_side, n_side = cylinder_patch(
            C, self.R, a_side, 0.0,
            half_ang=0.12, half_h=0.30, fill_opacity=0.50,
        )
        ds_side = arrow3d(
            p_side, n_side, 0.52, color=NORMAL,
            thickness=0.020, tip_height=0.15, tip_radius=0.058,
        )
        d_side = arrow3d(
            p_side, Z_AXIS, 0.46, color=D_COLOR,
            thickness=0.011, tip_height=0.14, tip_radius=0.048,
        )
        mark = right_angle_3d(p_side, n_side, Z_AXIS, size=0.12)
        side_lab = math(r"90^\circ", 20, RUST)
        side_lab.move_to(
            p_side + n_side * 0.22 + Z_AXIS * 0.20
            + self.screen_offset(0.10, -0.04)
        )
        side_lab.set_opacity(0.0)
        self.billboard(side_lab)

        ds_side_lab = math(r"d\vec S", 25, NORMAL)
        ds_side_lab.move_to(
            p_side + n_side * 0.78 + self.screen_offset(-0.06, -0.12)
        )
        ds_side_lab.set_opacity(0.0)
        self.billboard(ds_side_lab)

        self.play(
            FadeIn(side_quad, scale=0.7),
            GrowFromPoint(ds_side, p_side),
            GrowFromPoint(d_side, p_side),
            Create(mark),
            side_lab.animate.set_opacity(1.0),
            ds_side_lab.animate.set_opacity(1.0),
            run_time=T["side_in"],
        )
        self.pause(2.8)

        cap2 = txt("Only the two flat caps are pierced.", 21, INK_MUTED)
        cap2.move_to(DOWN * 3.18)
        self.add_fixed_in_frame_mobjects(cap2)
        cap2.set_opacity(0.0)
        self.play(cap1.animate.set_opacity(0.0),
                  cap2.animate.set_opacity(1.0), run_time=0.5)
        self.remove(cap1)
        self.unfix(cap1)
        self.pause(1.8)

        # Contrast with the point/line cases: a wider pillbox has more
        # equal-area cap patches, but D from an infinite sheet is constant.
        r_out = self.R * self.COMPARE_SCALE
        outer_surf = cylinder_surface(
            C, radius=r_out, height=self.H,
            fill_opacity=0.018, stroke_opacity=0.24,
            cap_opacity=0.0, cap_stroke_opacity=0.0,
        )
        outer_probes = VGroup()
        golden = 2 * PI * ((np.sqrt(5.0) - 1.0) / 2.0)
        for i in range(self.OUTER_PROBES):
            rho = r_out * np.sqrt((i + 0.5) / self.OUTER_PROBES)
            a = golden * i + 0.18
            radial = np.array([np.cos(a), np.sin(a), 0.0])
            p = C + rho * radial + (self.H / 2.0) * Z_AXIS
            outer_probes.add(arrow3d(
                p, Z_AXIS, self.PROBE_LEN, color=D_COLOR,
                thickness=0.009, tip_height=0.11, tip_radius=0.045,
                opacity=0.62,
            ))
        cap_compare = txt("Wider caps hold more patches; D stays the same.",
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

        # ------------------------------------------------------------------
        # Why the side drops out
        # ------------------------------------------------------------------
        rows = VGroup(
            callout_row(r"\vec D\parallel d\vec S", "on both flat caps",
                        NORMAL, width=5.2),
            callout_row(r"\vec D\perp d\vec S", "on the curved side",
                        D_COLOR, width=5.2),
            callout_row("0", "flux through the curved side", INK_MUTED,
                        width=5.2, symbol_size=24),
        )
        x_left = 0.80
        top = 2.10
        for i, row in enumerate(rows):
            row.move_to(np.array([
                x_left + 2.60,
                top - 0.31 - i * 0.78,
                0.0,
            ]))

        self.overlay_in(rows[0], run_time=T["row_in"])
        self.play(
            Indicate(VGroup(cap_patches, ds_top, d_through),
                     color=PATCH, scale_factor=1.04),
            run_time=T["flash"],
        )
        self.pause(1.6)

        side_group = VGroup(side_quad, ds_side, d_side, mark)
        self.overlay_in(rows[1], run_time=T["row_in"])
        self.play(Indicate(side_group, color=PATCH, scale_factor=1.07),
                  run_time=T["flash"])
        self.pause(1.6)

        self.overlay_in(rows[2], run_time=T["row_in"])
        self.pause(1.6)

        # ------------------------------------------------------------------
        # The surviving part of the surface integral
        # ------------------------------------------------------------------
        f = coloured_math(
            [r"\oint_S", r"\vec D", r"\cdot", r"d\vec S", "=",
             r"2DA", "=", r"Q_{\mathrm{enc}}"],
            [INK, D_COLOR, INK, NORMAL, INK, INK, INK, RUST],
            22,
        )
        note_txt = txt("two caps, each of area A", 16, INK_MUTED)
        note_math = math(r"Q_{\mathrm{enc}} = \sigma A", 16, RUST)
        note = VGroup(note_txt, note_math).arrange(RIGHT, buff=0.18)
        content = VGroup(f, note).arrange(DOWN, buff=0.10)
        card = RoundedRectangle(
            width=content.width + 1.00,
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
        self.play(Indicate(f[7], color=RUST, scale_factor=1.14),
                  run_time=T["flash"])
        self.pause(3.2)

        self.orbit(d_theta=0.20, d_phi=0.02, run_time=T["orbit"])
        self.pause(2.0)
