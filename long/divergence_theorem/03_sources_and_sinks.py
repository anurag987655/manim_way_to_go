"""Scene 3 — positive and negative charge as source and sink of D.

The abstract field of Scene 2 is now replaced by electric flux density.
A positive charge gives outward D (source); a negative charge gives inward
D (sink).  No Maxwell equation is written and no finite divergence value is
assigned at the exact location of an ideal point charge.
"""

from dt_common import *


class SourcesAndSinks(DivergenceScene):
    KICKER = "Lecture 8 · Divergence Theorem"
    TITLE = "Charges as Sources and Sinks"

    SHELLS = ((0.80, 10), (1.35, 14), (1.90, 18))

    def construct(self):
        T = dict(
            charge=1.0,
            field=1.5,
            flip=1.9,
            fade=0.8,
        )

        self.set_camera_orientation(**CAM_MAIN)
        self.show_header(self.KICKER, self.TITLE, title_size=29,
                         run_time=0.8)

        ph, th = CAM_MAIN["phi"], CAM_MAIN["theta"]
        view_dir = np.array([
            np.sin(ph) * np.cos(th), np.sin(ph) * np.sin(th), np.cos(ph),
        ])

        # ---------------------------------------------------------------
        # A. Positive charge: D leaves the neighbourhood
        # ---------------------------------------------------------------
        cap = self.caption("Back to electric flux density, D.")
        charge = Charge3D(+1, radius=0.31)
        self.add_charge(charge)
        self.play(FadeIn(charge, shift=UP * 0.06), run_time=T["charge"])

        lines = radial_field_lines(
            shell_directions(12, spin=0.30),
            inner_radius=0.40, outer_radius=2.20,
            color=D_COLOR, view_dir=view_dir,
            min_opacity=0.28, max_opacity=0.58,
        )
        vectors = radial_field_vectors(
            ORIGIN, self.SHELLS, color=D_COLOR, view_dir=view_dir,
            length_inner=0.54, length_outer=0.13,
        )
        self.play(
            LaggedStart(*[FadeIn(line) for line in lines], lag_ratio=0.04),
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in vectors],
                        lag_ratio=0.02),
            run_time=T["field"],
        )
        legend = legend_chip(r"\vec D", "Electric flux density", D_COLOR)
        legend.to_corner(UR, buff=0.42)
        self.overlay_in(legend, run_time=0.6)

        eq = divergence_d_equation("source", 44)
        card = equation_card(eq)
        card.move_to(np.array([4.25, 1.45, 0.0]))
        desc = txt("SOURCE", 22, SOURCE, "MEDIUM")
        desc.move_to(np.array([4.25, 0.52, 0.0]))
        note = txt("a small region away from the ideal point", 14, INK_MUTED)
        note.move_to(np.array([4.25, 0.10, 0.0]))
        self.overlay_in(card, run_time=0.9)
        self.overlay_in(desc, run_time=0.6)
        self.overlay_in(note, run_time=0.6)
        cap = self.swap_caption(
            cap, "A positive charge acts as a source of electric flux density.",
            run_time=0.6,
        )
        self.pause(3.2)

        # ---------------------------------------------------------------
        # B. Reverse the charge: the same field geometry now converges
        # ---------------------------------------------------------------
        neg_symbol = charge_symbol(-1, int(charge.radius * 108))
        neg_symbol.move_to(charge.sphere.get_center())

        def reverse_field():
            return [
                LaggedStart(*[
                    Rotate(a, PI, axis=tangent_basis(a.sample_direction)[0],
                           about_point=a.get_center())
                    for a in vectors
                ], lag_ratio=0.012),
                LaggedStart(*[
                    Rotate(line, PI,
                           axis=tangent_basis(line.sample_direction)[0],
                           about_point=line.get_center())
                    for line in lines
                ], lag_ratio=0.015),
            ]

        cam = self.camera
        self.move_camera(
            phi=cam.get_phi(), theta=cam.get_theta() + 0.32,
            run_time=T["flip"],
            added_anims=[
                charge.sphere.animate.set_fill(NEG),
                Transform(charge.symbol, neg_symbol),
                *reverse_field(),
            ],
        )

        eq_in = divergence_d_equation("sink", 44)
        card_in = equation_card(eq_in)
        card_in.move_to(np.array([4.25, 1.45, 0.0]))
        desc_in = txt("SINK", 22, SINK, "MEDIUM")
        desc_in.move_to(np.array([4.25, 0.52, 0.0]))
        note_in = txt("a small region away from the ideal point", 14, INK_MUTED)
        note_in.move_to(np.array([4.25, 0.10, 0.0]))
        self.add_fixed_in_frame_mobjects(card_in, desc_in, note_in)
        card_in.set_opacity(0.0)
        desc_in.set_opacity(0.0)
        note_in.set_opacity(0.0)
        self.play(
            card.animate.set_opacity(0.0),
            desc.animate.set_opacity(0.0),
            note.animate.set_opacity(0.0),
            card_in.animate.set_opacity(1.0),
            desc_in.animate.set_opacity(1.0),
            note_in.animate.set_opacity(1.0),
            run_time=0.7,
        )
        for old in (card, desc, note):
            if old in self.mobjects:
                self.remove(old)
            self.unfix(old)
        card, desc, note = card_in, desc_in, note_in
        cap = self.swap_caption(
            cap, "A negative charge acts as a sink of electric flux density.",
            run_time=0.6,
        )
        self.pause(3.6)

        # ---------------------------------------------------------------
        # C. Quiet summary
        # ---------------------------------------------------------------
        chip_pos = legend_chip(r"+q", "source", SOURCE)
        chip_neg = legend_chip(r"-q", "sink", SINK)
        chip_pos.move_to(np.array([-3.10, -2.35, 0.0]))
        chip_neg.move_to(np.array([3.10, -2.35, 0.0]))
        self.overlay_in(chip_pos, run_time=0.7)
        self.overlay_in(chip_neg, run_time=0.7)
        cap = self.swap_caption(
            cap, "Positive charges source D. Negative charges sink D.",
            run_time=0.6,
        )
        self.pause(3.5)

        self.overlay_out(chip_pos, run_time=0.6)
        self.overlay_out(chip_neg, run_time=0.6)
        self.overlay_out(card, run_time=0.6)
        self.overlay_out(desc, run_time=0.5)
        self.overlay_out(note, run_time=0.5)
        self.overlay_out(cap, run_time=0.5)
        self.fade_out_3d(charge, run_time=0.8)
