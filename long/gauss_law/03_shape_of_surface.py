"""Scene 3 — Question 2: does the size or shape of the surface matter?

A violet D field fills space from the opening: nested 3-D shells whose
arrows shorten as 1/r².  Four genuinely closed surfaces — a small sphere,
a larger sphere, a cube and an irregular blob — are placed in that field
and changed one into the next while the field stays put.  Twenty ochre
heads mark where D crosses each surface; the tally never changes.
"""

from gl_common import *


class ShapeOfGaussianSurface(GaussScene):
    KICKER = "Lecture 3 · The Shape of the Surface"
    TITLE = "Question 2 · Does the Size or Shape Matter?"

    N = 20

    # D fills the volume around every shape.  The cube's corners reach
    # 1.62*sqrt(3) ≈ 2.8, so the outer shell sits beyond that.
    D_SHELLS = ((0.75, 12), (1.35, 18), (2.00, 24), (2.85, 30))
    D_LEN_INNER = 0.55
    D_LEN_OUTER = 0.12

    def construct(self):
        T = dict(
            field_in=1.7,
            grow=4.2,
            to_cube=5.0,
            to_blob=5.0,
            answer_in=1.0,
            orbit=4.0,
        )

        self.show_header(self.KICKER, self.TITLE, title_size=26, run_time=0.8)

        # ------------------------------------------------------------------
        # The D field exists everywhere from the very first physics frame,
        # revealed together with the question.  No surface yet: the shapes
        # will be placed in this already-present field.
        # ------------------------------------------------------------------
        charge = Charge3D(+1, radius=0.32)
        self.add_charge(charge)

        ph0, th0 = CAM_MAIN["phi"], CAM_MAIN["theta"]
        view_dir = np.array([
            np.sin(ph0) * np.cos(th0),
            np.sin(ph0) * np.sin(th0),
            np.cos(ph0),
        ])
        d_vectors = radial_field_vectors(
            ORIGIN, self.D_SHELLS,
            color=D_COLOR, color_far=D_SOFT, view_dir=view_dir,
            length_inner=self.D_LEN_INNER, length_outer=self.D_LEN_OUTER,
            thickness=0.016, tip_height=0.15, tip_radius=0.065,
            min_opacity=0.55,
        )

        question = question_text(
            [
                "Does the total electric flux depend on the size",
                "or shape of the closed surface?",
            ],
            size=25,
            width=8.6,
        )
        question.move_to(DOWN * 2.95)
        question.set_opacity(0.0)
        self.add_fixed_in_frame_mobjects(question)
        question.set_z_index(30)

        self.play(
            FadeIn(charge, shift=UP * 0.08),
            LaggedStart(*[FadeIn(a) for a in d_vectors], lag_ratio=0.015),
            question.animate.set_opacity(1.0),
            run_time=T["field_in"],
        )
        self.pause(2.4)

        # ------------------------------------------------------------------
        # The four closed surfaces
        # ------------------------------------------------------------------
        shapes = [
            sphere_shape(1.45),
            sphere_shape(2.05),
            cube_shape(1.62),
            blob_shape(1.95),
        ]
        surf = surface_mobject(shapes[0], fill_opacity=0.050,
                               stroke_opacity=0.52)
        self.play(FadeIn(surf), run_time=0.9)

        # Ochre heads mark D crossing the surface.  Their radii interpolate
        # in step with Transform so each head rides the changing surface.
        dirs = fibonacci_directions(self.N)
        r_from = [shapes[0].radius(d) for d in dirs]
        r_to = list(r_from)
        u = ValueTracker(0.0)

        markers = VGroup()
        for i, d in enumerate(dirs):
            m = arrow3d(
                r_from[i] * d - d * 0.10, d, 0.20, color=NORMAL,
                thickness=0.011, tip_height=0.12, tip_radius=0.055,
            )
            m.arrow_dir = d
            m.add_updater(
                lambda mob, dt, i=i, d=d: mob.move_to(
                    ((1.0 - u.get_value()) * r_from[i]
                     + u.get_value() * r_to[i]) * d
                    - mob.arrow_dir * 0.10
                )
            )
            markers.add(m)
        self.add(markers)

        tally = tally_chip("D crossings of the surface", f"{self.N}",
                           NORMAL, width=3.05, height=0.95)
        tally.to_corner(UR, buff=0.42)
        self.overlay_in(tally, run_time=0.6)

        cap = txt("D fills space · flux is the tally through this surface.",
                  22, INK_MUTED)
        cap.move_to(DOWN * 3.35)
        self.overlay_in(cap, run_time=0.5)
        self.pause(2.2)

        def next_caption(text, run_time=2.4):
            nonlocal cap
            new = txt(text, 22, INK_MUTED)
            new.move_to(DOWN * 3.35)
            self.add_fixed_in_frame_mobjects(new)
            new.set_opacity(0.0)
            self.play(cap.animate.set_opacity(0.0),
                      new.animate.set_opacity(1.0), run_time=0.45)
            self.remove(cap)
            self.unfix(cap)
            cap = new
            self.pause(run_time)

        def morph_to(target_shape, run_time):
            surface = surface_mobject(target_shape, fill_opacity=0.050,
                                      stroke_opacity=0.52)
            r_next = [target_shape.radius(d) for d in dirs]
            u.set_value(0.0)
            self.play(
                Transform(surf, surface),
                u.animate.set_value(1.0),
                run_time=run_time,
                rate_func=smooth,
            )
            r_from[:] = r_next
            r_to[:] = r_next
            u.set_value(0.0)

        self.overlay_out(question, run_time=0.5)

        morph_to(shapes[1], T["grow"])
        next_caption("The same flux, spread over a larger sphere.", 2.2)

        morph_to(shapes[2], T["to_cube"])
        next_caption("A cube.  Still closed, still the same charge.", 2.4)

        morph_to(shapes[3], T["to_blob"])
        next_caption("An irregular closed surface.  Nothing has leaked out.", 2.6)

        # ------------------------------------------------------------------
        # Answer
        # ------------------------------------------------------------------
        answer = note_card(
            [
                "The total electric flux depends on the net charge enclosed,",
                "not on the size or shape of the closed surface.",
            ],
            size=24, color=INK, accent=RUST, width=9.2,
        )
        answer.move_to(DOWN * 2.85)
        self.play(cap.animate.set_opacity(0.0), run_time=0.4)
        self.remove(cap)
        self.unfix(cap)
        self.overlay_in(answer, run_time=T["answer_in"])
        self.pause(4.2)

        self.orbit(d_theta=0.24, d_phi=0.03, run_time=T["orbit"])
        self.pause(1.4)
