"""Scene 2 — Question 1: what happens when the radius expands?

A violet D field fills space from the opening: nested 3-D shells whose
arrows shorten as 1/r².  A small sphere is then placed in that field and
expanded *through* it.  Twenty ochre heads mark where D crosses the
surface; their count never changes, so the flux — unlike the area — is
constant.  Field in space and flux through a surface stay visually apart.
"""

from gl_common import *


class ExpandingGaussianSphere(GaussScene):
    KICKER = "Lecture 3 · The Expanding Sphere"
    TITLE = "Question 1 · Does the Total Flux Change?"

    R0 = 1.05
    R1 = 2.15
    N = 20

    # D fills the whole volume the sphere sweeps, and a little beyond.
    # Length is an affine image of 1/r²; colour adds only a gentle tint.
    D_SHELLS = ((0.70, 12), (1.15, 18), (1.65, 24), (2.20, 30))
    D_LEN_INNER = 0.55
    D_LEN_OUTER = 0.12

    def construct(self):
        T = dict(
            field_in=1.8,
            sphere_in=0.9,
            expand=8.0,
            answer_in=1.0,
            orbit=4.0,
        )

        self.show_header(self.KICKER, self.TITLE, title_size=26, run_time=0.8)

        # ------------------------------------------------------------------
        # The D field exists everywhere from the very first physics frame,
        # revealed together with the question.  No sphere yet: it will
        # expand through this already-present field.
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
                "If the radius of a closed surface keeps expanding,",
                "what happens to the total electric flux through it?",
            ],
            size=25,
            width=9.2,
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

        cap_field = txt(
            "D is everywhere: shorter arrows mean a weaker field farther out.",
            21, INK_MUTED,
        )
        cap_field.move_to(DOWN * 3.35)
        self.overlay_in(cap_field, run_time=0.6)
        self.pause(2.0)

        # ------------------------------------------------------------------
        # Place a sphere in the existing field and count D crossings.
        # The heads are independent of any long ray; the tally is fixed.
        # ------------------------------------------------------------------
        r = ValueTracker(self.R0)
        surf = surface_mobject(
            sphere_shape(self.R0), fill_opacity=0.050, stroke_opacity=0.52,
        )

        dirs = fibonacci_directions(self.N)
        markers = VGroup()
        for d in dirs:
            m = arrow3d(
                self.R0 * d, d, 0.20, color=NORMAL,
                thickness=0.011, tip_height=0.12, tip_radius=0.055,
            )
            m.arrow_dir = d
            m.add_updater(
                lambda mob, dt, d=d: mob.move_to(
                    r.get_value() * d - mob.arrow_dir * 0.10
                )
            )
            markers.add(m)

        tally = tally_chip("D crossings of the sphere", f"{self.N}",
                           NORMAL, width=3.05, height=0.95)
        tally.to_corner(UR, buff=0.42)

        self.play(
            FadeIn(surf),
            LaggedStart(*[FadeIn(m) for m in markers], lag_ratio=0.012),
            run_time=T["sphere_in"],
        )
        self.overlay_in(tally, run_time=0.6)

        cap_cross = txt(
            "Flux is the tally of D crossing this surface.",
            21, INK_MUTED,
        )
        cap_cross.move_to(DOWN * 3.35)
        self.add_fixed_in_frame_mobjects(cap_cross)
        cap_cross.set_opacity(0.0)
        self.play(
            cap_field.animate.set_opacity(0.0),
            cap_cross.animate.set_opacity(1.0),
            run_time=0.5,
        )
        self.remove(cap_field)
        self.unfix(cap_field)
        cap = cap_cross
        self.pause(2.0)

        # ------------------------------------------------------------------
        # Expand the sphere *through* the field, which never moves.
        # ------------------------------------------------------------------
        self.overlay_out(question, run_time=0.5)
        cap_expand = txt(
            "D fills space · the crossings stay at 20 as the sphere grows.",
            21, INK_MUTED,
        )
        cap_expand.move_to(DOWN * 3.35)
        self.add_fixed_in_frame_mobjects(cap_expand)
        cap_expand.set_opacity(0.0)
        self.play(
            cap.animate.set_opacity(0.0),
            cap_expand.animate.set_opacity(1.0),
            run_time=0.5,
        )
        self.remove(cap)
        self.unfix(cap)
        cap = cap_expand

        self.play(
            r.animate.set_value(self.R1),
            surf.animate.scale(self.R1 / self.R0, about_point=ORIGIN),
            run_time=T["expand"],
            rate_func=smooth,
        )
        self.pause(2.2)

        # ------------------------------------------------------------------
        # The bookkeeping: D falls, A rises, the product is fixed
        # ------------------------------------------------------------------
        d_chip = math_card(r"D \propto 1/r^2", size=26, width=2.35)
        a_chip = math_card(r"A = 4\pi r^2", size=26, width=2.35)
        stack = VGroup(d_chip, a_chip).arrange(DOWN, buff=0.22)
        stack.move_to(LEFT * 5.05 + DOWN * 0.55)
        self.overlay_in(stack, run_time=0.8)
        self.pause(2.0)

        product = math_card(r"D \times A = \mathrm{constant}", size=24,
                            accent=RUST, width=2.95)
        product.next_to(stack, DOWN, buff=0.25)
        self.overlay_in(product, run_time=0.7)

        cap3 = txt(
            "Density falls, area rises; the total flux does not change.",
            22, INK_MUTED,
        )
        cap3.move_to(DOWN * 3.35)
        self.add_fixed_in_frame_mobjects(cap3)
        cap3.set_opacity(0.0)
        self.play(
            cap.animate.set_opacity(0.0),
            cap3.animate.set_opacity(1.0),
            run_time=0.5,
        )
        self.remove(cap)
        self.unfix(cap)
        cap = cap3

        self.orbit(d_theta=0.22, d_phi=0.03, run_time=T["orbit"])
        self.pause(2.0)

        # ------------------------------------------------------------------
        # Answer
        # ------------------------------------------------------------------
        answer = note_card(
            [
                "Total electric flux remains unchanged,",
                "provided the enclosed charge remains the same.",
            ],
            size=25, color=INK, accent=RUST, width=8.9,
        )
        answer.move_to(DOWN * 2.90)
        self.overlay_out(product, run_time=0.4)
        self.play(cap.animate.set_opacity(0.0), run_time=0.4)
        self.remove(cap)
        self.unfix(cap)
        self.overlay_in(answer, run_time=T["answer_in"])
        self.pause(4.0)

        self.orbit(d_theta=-0.15, run_time=3.2)
        self.pause(1.2)
