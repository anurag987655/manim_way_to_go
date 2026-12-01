"""Scene 8 — why symmetry is the whole point.

Gauss's law is true for every closed surface.  But it only becomes a tool
when the surface matches the symmetry of the field: then D is normal to
the surface and constant on it, so it can be pulled out of the integral.
An irregular surface around the same charge shows the general case -- the
law still holds, but no shortcut appears.

The scene closes by recentring the sphere: choose the surface that fits
the symmetry.
"""

from gl_common import *


class SymmetryMatters(GaussScene):
    KICKER = "Lecture 3 · Symmetry"
    TITLE = "Why Symmetry Matters"

    R_SPH = 0.90
    R_BLOB = 0.86

    def construct(self):
        T = dict(
            surf_in=1.0,
            field_in=1.7,
            patch_in=1.1,
            label_in=0.8,
            card_in=0.8,
            flash=0.9,
            move=1.7,
            orbit=4.0,
        )

        phi, theta, zoom = (
            CAM_MAIN["phi"], CAM_MAIN["theta"], CAM_MAIN["zoom"]
        )
        right, up, view = screen_axes(phi, theta)

        self.show_header(self.KICKER, self.TITLE, title_size=30,
                         run_time=0.8)

        prompt = txt("Same charge.  Two closed surfaces.", 23, INK_MUTED)
        prompt.move_to(UP * 2.55)
        self.overlay_in(prompt, run_time=0.7)
        self.pause(1.2)

        CL = screen_offset(-3.25, 1.10, phi=phi, theta=theta, zoom=zoom)
        CR = screen_offset(3.25, 1.10, phi=phi, theta=theta, zoom=zoom)

        sph = sphere_shape(self.R_SPH, center=CL)
        blob = blob_shape(self.R_BLOB, center=CR)

        # Two patches, chosen so that the blob's normal visibly disagrees
        # with the radial direction of D.
        patch_dir_1 = unit(0.85 * view - 0.45 * right + 0.30 * up)
        patch_dir_2 = unit(0.90 * view + 0.35 * right - 0.25 * up)
        patch_dirs = [patch_dir_1, patch_dir_2]

        dirs = fibonacci_directions(11)

        def build_column(shape, center):
            surf = surface_mobject(shape, resolution=(36, 18),
                                   fill_opacity=0.050,
                                   stroke_opacity=0.50)
            charge = Charge3D(+1, radius=0.16, position=center)
            rays = VGroup(*[
                arrow3d(
                    center + d * 0.22, d,
                    max(0.18, shape.radius(d) - 0.22 + 0.03),
                    color=D_COLOR, thickness=0.008,
                    tip_height=0.13, tip_radius=0.045,
                )
                for d in dirs
            ])
            patches = VGroup()
            normals = VGroup()
            arcs = VGroup()
            for d in patch_dirs:
                p = shape.point(d)
                n = shape.normal(d)
                patches.add(patch_quad(
                    shape, d, half_u=0.20, half_v=0.20,
                    fill_opacity=0.44,
                ))
                rays.add(arrow3d(
                    center + d * 0.22, d,
                    max(0.18, shape.radius(d) - 0.22 + 0.03),
                    color=D_COLOR, thickness=0.008,
                    tip_height=0.13, tip_radius=0.045,
                ))
                normals.add(arrow3d(
                    p, n, 0.46, color=NORMAL,
                    thickness=0.020, tip_height=0.14, tip_radius=0.050,
                ))
                if float(np.dot(unit(d), n)) < 0.999:
                    arcs.add(arc3d(p, d, n, radius=0.32,
                                   color=RUST, stroke_width=2.4))
            return surf, charge, rays, patches, normals, arcs

        (surf_l, ch_l, rays_l, pat_l, nrm_l, arcs_l) = build_column(sph, CL)
        (surf_r, ch_r, rays_r, pat_r, nrm_r, arcs_r) = build_column(blob, CR)

        # ------------------------------------------------------------------
        # The sphere: D meets the surface head-on
        # ------------------------------------------------------------------
        self.add_charge(ch_l)
        self.play(
            FadeIn(surf_l),
            FadeIn(ch_l, shift=UP * 0.05),
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in rays_l],
                        lag_ratio=0.035),
            run_time=T["field_in"],
        )
        self.pause(2.2)

        self.play(
            LaggedStart(*[FadeIn(p, scale=0.7) for p in pat_l],
                        lag_ratio=0.25),
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in nrm_l],
                        lag_ratio=0.25),
            run_time=T["patch_in"],
        )
        ds_l_lab = math(r"d\vec S", 23, NORMAL)
        ds_l_lab.move_to(
            sph.point(patch_dir_1) + sph.normal(patch_dir_1) * 0.78
            + self.screen_offset(0.05, 0.14)
        )
        ds_l_lab.set_opacity(0.0)
        self.billboard(ds_l_lab)
        self.play(ds_l_lab.animate.set_opacity(1.0), run_time=T["label_in"])
        self.pause(1.6)

        # ------------------------------------------------------------------
        # The blob: D crosses the surface at an angle
        # ------------------------------------------------------------------
        self.add_charge(ch_r)
        self.play(
            FadeIn(surf_r),
            FadeIn(ch_r, shift=UP * 0.05),
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in rays_r],
                        lag_ratio=0.035),
            run_time=T["field_in"],
        )
        self.pause(2.0)

        self.play(
            LaggedStart(*[FadeIn(p, scale=0.7) for p in pat_r],
                        lag_ratio=0.25),
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in nrm_r],
                        lag_ratio=0.25),
            Create(arcs_r[0]),
            run_time=T["patch_in"],
        )
        # Keep dS and theta on the same patch so the angle has an obvious
        # referent.  The second patch still shows the mismatch visually.
        ds_r_lab = math(r"d\vec S", 23, NORMAL)
        ds_r_lab.move_to(
            blob.point(patch_dir_1) + blob.normal(patch_dir_1) * 0.78
            + self.screen_offset(0.16, -0.10)
        )
        ds_r_lab.set_opacity(0.0)
        self.billboard(ds_r_lab)

        th_lab = math(r"\theta", 24, RUST)
        th_lab.move_to(
            blob.point(patch_dir_1)
            + arc_mid_dir(patch_dir_1, blob.normal(patch_dir_1)) * 0.48
            + self.screen_offset(0.12, 0.08)
        )
        th_lab.set_opacity(0.0)
        self.billboard(th_lab)
        self.play(
            ds_r_lab.animate.set_opacity(1.0),
            th_lab.animate.set_opacity(1.0),
            run_time=T["label_in"],
        )
        self.pause(2.2)

        # ------------------------------------------------------------------
        # What each surface buys you
        # ------------------------------------------------------------------
        card_l = note_card(
            ["D is normal to S", "and |D| is the same everywhere"],
            size=17, color=INK, accent=NORMAL, width=5.4, align=ORIGIN,
            pad=0.26,
        )
        card_l.move_to(np.array([-3.25, -0.60, 0.0]))
        self.overlay_in(card_l, run_time=T["card_in"])
        self.play(Indicate(surf_l, color=SURFACE, scale_factor=1.04),
                  run_time=T["flash"])
        self.pause(1.8)

        f_l = math_card(
            r"\oint_S \vec D\cdot d\vec S = D\oint_S dS",
            21, INK, accent=NORMAL, width=5.4,
        )
        f_l.move_to(np.array([-3.25, -1.98, 0.0]))
        self.overlay_in(f_l, run_time=T["card_in"])
        self.pause(2.4)

        card_r = note_card(
            ["D crosses S at an angle", "and changes from point to point"],
            size=17, color=INK, accent=RUST, width=5.4, align=ORIGIN,
            pad=0.26,
        )
        card_r.move_to(np.array([3.25, -0.60, 0.0]))
        self.overlay_in(card_r, run_time=T["card_in"])
        self.play(Indicate(VGroup(pat_r, nrm_r, arcs_r), color=PATCH,
                           scale_factor=1.06),
                  run_time=T["flash"])
        self.pause(1.8)

        f_r = math_card(
            r"\oint_S \vec D\cdot d\vec S",
            21, INK, accent=RUST, width=5.4,
        )
        f_r.move_to(np.array([3.25, -1.98, 0.0]))
        self.overlay_in(f_r, run_time=T["card_in"])
        self.pause(2.4)

        # ------------------------------------------------------------------
        # The punchline
        # ------------------------------------------------------------------
        line = txt("The law always holds.  Symmetry is what turns it into a tool.",
                   22, INK_MUTED)
        line.move_to(DOWN * 2.95)
        self.overlay_in(line, run_time=0.8)
        self.pause(3.2)

        # ------------------------------------------------------------------
        # Recentre the sphere: choose the surface that fits
        # ------------------------------------------------------------------
        self.play(
            FadeOut(surf_r), FadeOut(ch_r),
            *[FadeOut(m) for m in rays_r],
            *[FadeOut(m) for m in pat_r],
            *[FadeOut(m) for m in nrm_r],
            *[FadeOut(m) for m in arcs_r],
            FadeOut(card_r), FadeOut(f_r),
            FadeOut(card_l), FadeOut(f_l),
            FadeOut(ds_r_lab), FadeOut(th_lab),
            FadeOut(line),
            run_time=0.9,
        )
        for m in (surf_r, ch_r, rays_r, pat_r, nrm_r, arcs_r,
                  card_r, f_r, card_l, f_l, ds_r_lab, th_lab, line):
            self.remove(m)
        self.unfix(card_r, f_r, card_l, f_l, ds_r_lab, th_lab, line)

        shift = self.screen_offset(3.25, -0.40)
        focus = VGroup(surf_l, ch_l, rays_l, pat_l, nrm_l, arcs_l, ds_l_lab)
        self.play(focus.animate.shift(shift), run_time=T["move"])

        closing = txt("Choose the surface that matches the symmetry.", 24,
                      INK)
        closing.move_to(DOWN * 2.55)
        self.overlay_in(closing, run_time=0.8)
        self.pause(3.4)

        self.orbit(d_theta=0.20, d_phi=0.02, run_time=T["orbit"])
        self.pause(2.0)
