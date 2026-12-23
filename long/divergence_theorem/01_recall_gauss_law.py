"""Scene 1 — a short visual recall of Gauss's Law, then a question.

Storyboard
----------
1. Positive point charge with radially outward electric flux density vectors.
2. Transparent spherical Gaussian surface; vectors cross the boundary.
3. ∮_S D · dS = Q_enclosed: the total flux through the closed surface.
4. Camera moves toward a small region inside the sphere.
5. "We know what happens at the boundary — but what happens at each point
   inside?"  This question hands the lecture to divergence.

This is a recall, not a re-teaching of Gauss's Law.
"""

from dt_common import *


class RecallGaussLaw(DivergenceScene):
    KICKER = "Lecture 8 · Divergence Theorem"
    TITLE = "From Gauss's Law to Divergence"

    SHELLS = ((0.82, 10), (1.35, 14), (1.90, 18))
    SPHERE_RADIUS = 1.55

    def construct(self):
        T = dict(
            intro=1.0,
            lines=1.2,
            arrows=1.4,
            orbit=2.6,
            sphere=1.6,
            crossings=1.3,
            equation=1.0,
            region=1.4,
            zoom=2.8,
            question=1.1,
        )

        # ---------------------------------------------------------------
        # Enter through the same camera preset as the Gauss lecture.
        # ---------------------------------------------------------------
        self.set_camera_orientation(**CAM_WIDE)
        head = self.show_header(self.KICKER, self.TITLE, title_size=29,
                                run_time=0.8)
        self.move_camera(**CAM_MAIN, run_time=2.0)

        ph0, th0 = CAM_MAIN["phi"], CAM_MAIN["theta"]
        view_dir = np.array([
            np.sin(ph0) * np.cos(th0),
            np.sin(ph0) * np.sin(th0),
            np.cos(ph0),
        ])

        # ---------------------------------------------------------------
        # A. Point charge and its electric flux density field
        # ---------------------------------------------------------------
        charge = Charge3D(+1, radius=0.31)
        self.add_charge(charge)
        self.play(FadeIn(charge, shift=UP * 0.08), run_time=T["intro"])

        line_dirs = shell_directions(12, spin=0.35)
        field_lines = radial_field_lines(
            line_dirs, inner_radius=0.40, outer_radius=2.22,
            color=D_COLOR, view_dir=view_dir,
            min_opacity=0.24, max_opacity=0.55,
        )
        d_vectors = radial_field_vectors(
            ORIGIN, self.SHELLS, color=D_COLOR, view_dir=view_dir,
            length_inner=0.54, length_outer=0.13,
            thickness=0.018,
        )
        self.play(
            LaggedStart(*[FadeIn(line) for line in field_lines],
                        lag_ratio=0.04),
            run_time=T["lines"],
        )
        self.play(
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in d_vectors],
                        lag_ratio=0.02),
            run_time=T["arrows"],
        )

        legend = legend_chip(r"\vec D", "Electric flux density", D_COLOR)
        legend.to_corner(UR, buff=0.42)
        self.overlay_in(legend, run_time=0.6)

        cap = self.caption("D points outward from a positive charge.")
        self.pause(1.5)
        self.orbit(d_theta=-0.45, d_phi=0.05, run_time=T["orbit"])
        self.pause(1.0)

        # ---------------------------------------------------------------
        # B. The closed surface and the crossings of its boundary
        # ---------------------------------------------------------------
        shape = sphere_shape(self.SPHERE_RADIUS)
        sphere = surface_mobject(shape, resolution=(32, 16),
                                 fill_opacity=0.055, stroke_opacity=0.50)
        rings = silhouette_rings(shape, n_lat=2, n_lon=2,
                                 opacity=0.44, stroke_width=1.1)
        self.play(FadeIn(sphere), FadeIn(rings), run_time=T["sphere"])

        cross_dirs = shell_directions(15, spin=0.18)
        crossings = VGroup(*[
            crossing_marker(d, self.SPHERE_RADIUS, length=0.27,
                            color=PATCH, thickness=0.010,
                            tip_height=0.12, tip_radius=0.043)
            for d in cross_dirs
        ])
        self.play(
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in crossings],
                        lag_ratio=0.035),
            run_time=T["crossings"],
        )

        eq = gauss_recall_equation(40)
        eq_card = equation_card(eq)
        eq_card.move_to(np.array([3.55, 1.55, 0.0]))
        eq_note = txt("net flux through the closed surface", 15, INK_MUTED)
        eq_note.move_to(np.array([3.55, 0.92, 0.0]))
        self.overlay_in(eq_card, run_time=T["equation"])
        self.overlay_in(eq_note, run_time=0.6)

        cap = self.swap_caption(
            cap, "Gauss's Law counts the net flux crossing this boundary.",
            run_time=0.6,
        )
        self.play(Indicate(eq[4], color=RUST, scale_factor=1.08),
                  run_time=0.9)
        self.pause(3.2)

        # ---------------------------------------------------------------
        # C. Move from the boundary to a small volume inside
        # ---------------------------------------------------------------
        # Select one of the arrows that is already part of the radial field.
        # The first inner-shell sample uses the unrotated Fibonacci direction.
        local_direction = shell_directions(10, spin=0.0)[0]
        region_center = self.SHELLS[0][0] * local_direction
        cube = transparent_cube(
            half=0.34, center=region_center,
            color=SOURCE, edge_color=SOURCE,
            face_opacity=0.035, stroke_opacity=0.72,
            edge_thickness=0.009,
        )
        # d_vectors are ordered by shell, then by direction. Keep the selected
        # sample visible while the cube identifies its location.
        selected_arrow = d_vectors[0]
        self.play(Indicate(selected_arrow, color=SOURCE, scale_factor=1.18),
                  run_time=0.8)
        self.play(FadeIn(cube), run_time=T["region"])
        cap = self.swap_caption(
            cap, "Now look at one small region inside the volume.",
            run_time=0.6,
        )
        self.pause(1.8)

        # Everything except the small region recedes; the camera approaches.
        self.play(
            sphere.animate.set_opacity(0.18),
            rings.animate.set_opacity(0.12),
            crossings.animate.set_opacity(0.20),
            field_lines.animate.set_opacity(0.12),
            *[arrow.animate.set_opacity(0.14) for arrow in d_vectors[1:]],
            selected_arrow.animate.set_opacity(0.9),
            charge.sphere.animate.set_opacity(0.35),
            charge.symbol.animate.set_opacity(0.35),
            eq_card.animate.set_opacity(0.0),
            eq_note.animate.set_opacity(0.0),
            legend.animate.set_opacity(0.0),
            run_time=1.0,
        )
        cam = self.camera
        self.move_camera(
            phi=cam.get_phi() - 0.05,
            theta=cam.get_theta() + 0.08,
            zoom=1.60,
            frame_center=region_center,
            run_time=T["zoom"],
        )
        self.pause(0.8)

        # ---------------------------------------------------------------
        # D. The local question
        # ---------------------------------------------------------------
        cap = self.swap_caption(
            cap, "Divergence asks about the field at one point.",
            run_time=0.6,
        )
        question = question_text([
            "We know what happens at the boundary.",
            "But what is the field doing at each point inside?",
            "That local question is divergence.",
        ], size=24, width=10.9)
        question.move_to(np.array([0.0, 0.15, 0.0]))
        panel = RoundedRectangle(
            width=question.width + 0.85,
            height=question.height + 0.70,
            corner_radius=0.13,
            fill_color=PANEL,
            fill_opacity=0.97,
            stroke_color=BORDER,
            stroke_width=1.4,
        ).move_to(question.get_center())
        self.overlay_in(panel, run_time=0.65)
        self.overlay_in(question, run_time=T["question"])

        final = txt("DIVERGENCE", 36, SOURCE, "MEDIUM")
        final.move_to(np.array([0.0, -2.20, 0.0]))
        self.overlay_in(final, run_time=0.8)
        self.pause(4.0)

        self.overlay_out(final, run_time=0.6)
        self.overlay_out(question, run_time=0.7)
        self.overlay_out(panel, run_time=0.6)
        self.overlay_out(cap, run_time=0.5)
        self.fade_out_3d(cube, run_time=0.7)
