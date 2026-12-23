"""Scene 2 — divergence as net flow: source, sink, and steady flow.

Three honest vector fields are shown on the z = 0 slice:

    A = ( x,  y,  z)     ∇·A = +3     source     (warm orange)
    A = (-x, -y, -z)     ∇·A = -3     sink       (muted blue)
    A = ( 1,  0,  0)     ∇·A =  0     solenoidal (green)

Arrow direction comes from the field and arrow length from its magnitude.
Small particles move with the local field: they spread from a source, drain
toward a sink, and pass through at a constant pace in a uniform field. Their
colour shifts gently with speed. No sampling square or hand-placed flux
arrows are used.
"""

from dt_common import *

# Flow-particle bounds for the field's visual window.
ARC_R_IN = 0.28
ARC_R_OUT = 2.40
ARC_H_WRAP = 2.45


def source_core():
    """The source's point of origin: a saturated bloom (the reference's glow).

    The reference glows light-on-black; on cream the same focus has to be
    dark-on-light, so the core is an ink-teal bloom instead.
    """
    return VGroup(
        Dot(ORIGIN, radius=0.34, color="#2C7F77", fill_opacity=0.16),
        Dot(ORIGIN, radius=0.20, color="#25706B", fill_opacity=0.32),
        Dot(ORIGIN, radius=0.11, color="#1B5F63", fill_opacity=0.70),
        Dot(ORIGIN, radius=0.05, color="#0E3330", fill_opacity=1.0),
    )


class UnderstandingDivergence(DivergenceScene):
    KICKER = "Lecture 8 · Divergence Theorem"
    TITLE = "Reading a Vector Field Locally"

    XS = np.linspace(-2.40, 2.40, 7)
    YS = np.linspace(-1.70, 1.70, 5)
    # Lane rows are deliberately offset from the static grid rows (0, ±0.85,
    # ±1.70) so particles never sit on top of a grid arrow.
    LANES = np.array([-1.54, -1.26, -0.98, -0.70, -0.42, -0.14,
                      0.14, 0.42, 0.70, 0.98, 1.26, 1.54])

    @staticmethod
    def source_field(x, y, z):
        return np.array([x, y, z], dtype=float)

    @staticmethod
    def sink_field(x, y, z):
        return np.array([-x, -y, -z], dtype=float)

    @staticmethod
    def uniform_field(x, y, z):
        return np.array([1.0, 0.0, 0.0], dtype=float)

    @staticmethod
    def layout_particle(mob, centre, speed, fade, fixed_colour=None):
        mob.move_to(centre)
        colour = fixed_colour or arc_color(speed_t(speed))
        mob.set_color(colour)
        mob.set_opacity(fade)

    @staticmethod
    def _radial_particle_updater(mob, dt):
        """Drift along its ray at local field speed, then wrap and refade."""
        r = mob.flow_radius
        speed = abs(r)                       # |A| = r on the z = 0 slice
        if mob.flow_inward:
            r -= FLOW_K * speed * dt
            if r < ARC_R_IN:
                r = ARC_R_OUT
        else:
            r += FLOW_K * speed * dt
            if r > ARC_R_OUT:
                r = ARC_R_IN
        mob.flow_radius = r

        fade = min(
            np.clip((r - ARC_R_IN) / ARC_FADE, 0.0, 1.0),
            np.clip((ARC_R_OUT - r) / ARC_FADE, 0.0, 1.0),
        )
        UnderstandingDivergence.layout_particle(
            mob, mob.flow_direction * r, speed, fade,
        )

    @staticmethod
    def _horizontal_particle_updater(mob, dt):
        """Move with the steady field (|A| = 1 everywhere), then wrap."""
        x = mob.flow_x + FLOW_K * mob.flow_speed * dt
        if x > ARC_H_WRAP:
            x = -ARC_H_WRAP
        mob.flow_x = x

        fade = min(
            np.clip((x + ARC_H_WRAP) / ARC_FADE, 0.0, 1.0),
            np.clip((ARC_H_WRAP - x) / ARC_FADE, 0.0, 1.0),
        )
        UnderstandingDivergence.layout_particle(
            mob, np.array([x, mob.flow_y, 0.0]),
            mob.flow_speed, fade, mob.flow_fixed_colour,
        )

    def radial_flow(self, inward=False, direction_count=24, per_direction=10,
                    core=False, seed=11):
        """Particles move along jittered radial trajectories."""
        rng = np.random.default_rng(seed)
        cell = TAU / direction_count
        angles = np.linspace(0.0, TAU, direction_count, endpoint=False) + 0.12
        spacing = (ARC_R_OUT - ARC_R_IN) / per_direction
        group = VGroup()
        for angle in angles:
            for k in range(per_direction):
                a = angle + rng.uniform(-0.5, 0.5) * cell * 0.24
                direction = np.array([np.cos(a), np.sin(a), 0.0])
                start = ARC_R_IN + spacing * (k + rng.uniform(-0.18, 0.18))
                start = float(np.clip(start, ARC_R_IN + 0.02,
                                      ARC_R_OUT - 0.02))
                particle = Dot(radius=0.035)
                particle.flow_direction = direction
                particle.flow_radius = start
                particle.flow_inward = bool(inward)
                particle.add_updater(self._radial_particle_updater)
                fade = min(
                    np.clip((start - ARC_R_IN) / ARC_FADE, 0.0, 1.0),
                    np.clip((ARC_R_OUT - start) / ARC_FADE, 0.0, 1.0),
                )
                self.layout_particle(particle, direction * start, start, fade)
                group.add(particle)
        if core:
            group.add(source_core())
        return group

    def horizontal_flow(self, per_lane=8, seed=5):
        """A steady stream of evenly moving particles for zero divergence."""
        rng = np.random.default_rng(seed)
        xs = np.linspace(-ARC_H_WRAP, ARC_H_WRAP, per_lane)
        step = xs[1] - xs[0]
        group = VGroup()
        for lane, y in enumerate(self.LANES):
            offset = 0.5 * step if lane % 2 else 0.0
            for x in xs:
                x = float(x + offset)
                if x > ARC_H_WRAP:
                    x -= 2.0 * ARC_H_WRAP
                particle = Dot(radius=0.035)
                particle.flow_direction = RIGHT.copy()
                particle.flow_fixed_colour = "#1B5F63"
                particle.flow_x = x
                particle.flow_y = float(y) + rng.uniform(-0.05, 0.05)
                particle.flow_speed = 1.0
                particle.add_updater(self._horizontal_particle_updater)
                fade = min(
                    np.clip((x + ARC_H_WRAP) / ARC_FADE, 0.0, 1.0),
                    np.clip((ARC_H_WRAP - x) / ARC_FADE, 0.0, 1.0),
                )
                self.layout_particle(
                    particle, np.array([x, particle.flow_y, 0.0]),
                    1.0, fade, particle.flow_fixed_colour,
                )
                group.add(particle)
        return group

    def construct(self):
        T = dict(
            field_in=1.35,
            eq_in=0.85,
            flow_hold=3.4,
            hold=2.2,
            fade=0.75,
        )

        self.set_camera_orientation(**CAM_FLAT)
        self.show_header(self.KICKER, self.TITLE, title_size=29,
                         run_time=0.8)

        # ---------------------------------------------------------------
        # Case A — positive divergence: flow leaves the centre
        # ---------------------------------------------------------------
        field_a = vector_field_plane(
            self.source_field, self.XS, self.YS,
            color=SOURCE, scale=0.31, max_length=0.72,
        )
        self.play(
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in field_a],
                        lag_ratio=0.016),
            run_time=T["field_in"],
        )

        flow_a = self.radial_flow(inward=False, core=True)
        self.add(flow_a)
        cap_a = self.caption("The field flows outward from the centre.")
        self.pause(T["flow_hold"])

        eq_a = divergence_sign_equation("source", 43)
        card_a = equation_card(eq_a)
        card_a.move_to(np.array([4.45, 1.60, 0.0]))
        desc_a = txt("POSITIVE DIVERGENCE", 18, SOURCE, "MEDIUM")
        desc_a.move_to(np.array([4.45, 0.78, 0.0]))
        self.overlay_in(card_a, run_time=T["eq_in"])
        self.overlay_in(desc_a, run_time=0.6)
        cap_a = self.swap_caption(
            cap_a, "More flow leaves than enters: a source.",
            run_time=0.6,
        )
        self.play(Indicate(eq_a, color=SOURCE, scale_factor=1.06),
                  run_time=0.9)
        self.pause(T["hold"])

        flow_a.clear_updaters()
        self.play(
            FadeOut(field_a), FadeOut(flow_a),
            card_a.animate.set_opacity(0.0),
            desc_a.animate.set_opacity(0.0),
            cap_a.animate.set_opacity(0.0),
            run_time=T["fade"],
        )
        self.overlay_out(card_a, run_time=0.1)
        self.overlay_out(desc_a, run_time=0.1)
        self.overlay_out(cap_a, run_time=0.1)

        # ---------------------------------------------------------------
        # Case B — negative divergence: flow drains into nothing
        # ---------------------------------------------------------------
        field_b = vector_field_plane(
            self.sink_field, self.XS, self.YS,
            color=SINK, scale=0.31, max_length=0.72,
        )
        self.play(
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in field_b],
                        lag_ratio=0.016),
            run_time=T["field_in"],
        )

        flow_b = self.radial_flow(inward=True)
        self.add(flow_b)
        cap_b = self.caption("Now the flow drains inward.")
        self.pause(T["flow_hold"])

        eq_b = divergence_sign_equation("sink", 43)
        card_b = equation_card(eq_b)
        card_b.move_to(np.array([4.45, 1.60, 0.0]))
        desc_b = txt("NEGATIVE DIVERGENCE", 18, SINK, "MEDIUM")
        desc_b.move_to(np.array([4.45, 0.78, 0.0]))
        self.overlay_in(card_b, run_time=T["eq_in"])
        self.overlay_in(desc_b, run_time=0.6)
        cap_b = self.swap_caption(
            cap_b, "It vanishes at the centre: a sink.",
            run_time=0.6,
        )
        self.play(Indicate(eq_b, color=SINK, scale_factor=1.06),
                  run_time=0.9)
        self.pause(T["hold"])

        flow_b.clear_updaters()
        self.play(
            FadeOut(field_b), FadeOut(flow_b),
            card_b.animate.set_opacity(0.0),
            desc_b.animate.set_opacity(0.0),
            cap_b.animate.set_opacity(0.0),
            run_time=T["fade"],
        )
        self.overlay_out(card_b, run_time=0.1)
        self.overlay_out(desc_b, run_time=0.1)
        self.overlay_out(cap_b, run_time=0.1)

        # ---------------------------------------------------------------
        # Case C — zero divergence: steady flow passes straight through
        # ---------------------------------------------------------------
        field_c = vector_field_plane(
            self.uniform_field, self.XS, self.YS,
            color=ZERO, scale=0.31, max_length=0.72,
        )
        self.play(
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in field_c],
                        lag_ratio=0.016),
            run_time=T["field_in"],
        )

        flow_c = self.horizontal_flow()
        self.add(flow_c)
        cap_c = self.caption("A steady field keeps the same pace everywhere.")
        self.pause(T["flow_hold"])

        eq_c = divergence_sign_equation("zero", 43)
        card_c = equation_card(eq_c)
        card_c.move_to(np.array([4.45, 1.60, 0.0]))
        desc_c = txt("ZERO DIVERGENCE", 18, ZERO, "MEDIUM")
        desc_c.move_to(np.array([4.45, 0.78, 0.0]))
        self.overlay_in(card_c, run_time=T["eq_in"])
        self.overlay_in(desc_c, run_time=0.6)
        cap_c = self.swap_caption(
            cap_c, "Nothing spreads or piles up: net flow is zero.",
            run_time=0.6,
        )
        self.play(Indicate(eq_c, color=ZERO, scale_factor=1.06),
                  run_time=0.9)
        self.pause(T["hold"] + 0.6)

        flow_c.clear_updaters()
        self.play(
            FadeOut(field_c), FadeOut(flow_c),
            card_c.animate.set_opacity(0.0),
            desc_c.animate.set_opacity(0.0),
            cap_c.animate.set_opacity(0.0),
            run_time=T["fade"],
        )
        self.overlay_out(card_c, run_time=0.1)
        self.overlay_out(desc_c, run_time=0.1)
        self.overlay_out(cap_c, run_time=0.1)
        self.pause(1.0)
