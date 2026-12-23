"""Scene 2b — slow and fast regions in one field.

A horizontal field is shown on the z = 0 slice. Its speed changes from left
to right, so the flow particles either spread apart or crowd together:

    A = (1 + 0.30 x, 0, 0)     ∇·A > 0     accelerating flow
    A = (1 - 0.30 x, 0, 0)     ∇·A < 0     decelerating flow

The arrows still come from the field itself, while small moving particles
show the flow. Their spacing changes with the local speed, and their colour
shifts from teal to burnt amber as the field speeds up. No sampling square
or hand-placed flux arrows are used.
"""

from dt_common import *


class SlowFastDivergence(DivergenceScene):
    KICKER = "Lecture 8 · Divergence Theorem"
    TITLE = "Slow and Fast Flow"

    XS = np.linspace(-2.60, 2.60, 9)
    YS = np.linspace(-1.35, 1.35, 5)
    # Lane rows are offset from the static grid rows (0, ±0.675, ±1.35) so
    # particles never sit on top of a grid arrow.
    LANES = np.array([-1.15, -0.82, -0.49, -0.16,
                      0.16, 0.49, 0.82, 1.15])

    # This field runs wider than scene 2's, so it keeps its own edges.
    H_WRAP = 2.72
    H_FADE = 0.30

    @staticmethod
    def stretch_field(x, y, z):
        return np.array([1.0 + 0.30 * x, 0.0, 0.0], dtype=float)

    @staticmethod
    def squeeze_field(x, y, z):
        return np.array([1.0 - 0.30 * x, 0.0, 0.0], dtype=float)

    @staticmethod
    def stretch_speed(x):
        return 1.0 + 0.30 * x

    @staticmethod
    def squeeze_speed(x):
        return 1.0 - 0.30 * x

    @staticmethod
    def _layout_particle(mob, x, speed, fade):
        mob.move_to(np.array([x, mob.flow_y, 0.0]))
        mob.set_color(arc_color(speed_t(speed)))
        mob.set_opacity(fade)

    def _linear_particle_updater(self, mob, dt):
        """Advance a particle with the local field speed, then wrap and refade."""
        # Emit each particle at the left edge after its staggered delay.
        mob.flow_elapsed += dt
        if mob.flow_elapsed < mob.flow_delay:
            mob.set_opacity(0.0)
            return
        speed = max(0.08, mob.flow_speed_fn(mob.flow_x))
        x = mob.flow_x + FLOW_K * speed * dt
        span = 2.0 * self.H_WRAP
        if x > self.H_WRAP:
            x = -self.H_WRAP + ((x - self.H_WRAP) % span)
        mob.flow_x = x

        fade = min(
            np.clip((x + self.H_WRAP) / self.H_FADE, 0.0, 1.0),
            np.clip((self.H_WRAP - x) / self.H_FADE, 0.0, 1.0),
        )
        self._layout_particle(mob, x, speed, fade)

    def speed_flow(self, speed_fn, per_lane=24):
        """Particles whose spacing and colour change with the local speed.

        The field's own speed sets both, so the stream stretches apart where
        the flow accelerates and crowds together where it slows down.
        Each lane's launch times span the complete transit time, keeping the
        stream filled as particles wrap from the right edge to the left.
        """
        group = VGroup()
        guides = VGroup()
        particles = VGroup()
        probe = np.linspace(-self.H_WRAP, self.H_WRAP, 257)
        velocity = np.array([FLOW_K * speed_fn(x) for x in probe])
        inv_velocity = 1.0 / np.maximum(velocity, 0.08 * FLOW_K)
        dx = np.diff(probe)
        transit_time = float(np.sum(0.5 * (inv_velocity[:-1] + inv_velocity[1:]) * dx))
        emission_interval = transit_time / per_lane
        for lane, y in enumerate(self.LANES):
            # A very light streamline makes the flow read as one continuous
            # path; moving particles carry the local speed information.
            guide = Line(
                np.array([-self.H_WRAP, y, 0.0]),
                np.array([self.H_WRAP, y, 0.0]),
                color="#6FA49F",
                stroke_width=1.1,
            )
            guide.set_opacity(0.36)
            guide.set_z_index(-1)
            guides.add(guide)
            group.add(guide)

            # Every particle enters from the left; none are seeded across the
            # middle of the field. Launch times span one full transit cycle.
            for emission in range(per_lane):
                x = -self.H_WRAP
                particle = Dot(radius=0.024)
                particle.flow_x = x
                particle.flow_y = float(y)
                particle.flow_speed_fn = speed_fn
                particle.flow_elapsed = 0.0
                particle.flow_delay = (
                    emission * emission_interval
                    + lane * emission_interval / len(self.LANES)
                )
                particle.add_updater(self._linear_particle_updater)
                fade = min(
                    np.clip((x + self.H_WRAP) / self.H_FADE, 0.0, 1.0),
                    np.clip((self.H_WRAP - x) / self.H_FADE, 0.0, 1.0),
                )
                self._layout_particle(particle, x, speed_fn(x), fade)
                particles.add(particle)
                group.add(particle)
        group.guides = guides
        group.particles = particles
        return group

    def reveal_flow(self, flow, run_time=0.5):
        """Draw streamlines as particles emit from the left at a steady pace."""
        self.add(flow)
        self.play(LaggedStart(*[Create(line) for line in flow.guides], lag_ratio=0.06),
                  run_time=run_time)
        del flow.guides
        del flow.particles

    def construct(self):
        T = dict(
            field_in=1.35,
            label_in=0.5,
            flow_hold=4.0,
            eq_in=0.85,
            hold=2.2,
            fade=0.75,
        )

        self.set_camera_orientation(**CAM_FLAT)
        self.show_header(self.KICKER, self.TITLE, title_size=29,
                         run_time=0.8)

        # ---------------------------------------------------------------
        # Case A — the flow speeds up towards the right
        # ---------------------------------------------------------------
        field_a = vector_field_plane(
            self.stretch_field, self.XS, self.YS,
            color=SOURCE, scale=0.36, max_length=0.72,
        )
        slow_a = txt("slow", 18, INK_MUTED)
        slow_a.move_to(np.array([-2.05, 1.82, 0.0]))
        fast_a = txt("fast", 18, INK_MUTED)
        fast_a.move_to(np.array([2.05, 1.82, 0.0]))
        self.play(
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in field_a],
                        lag_ratio=0.014),
            run_time=T["field_in"],
        )
        self.overlay_in(slow_a, run_time=T["label_in"])
        self.overlay_in(fast_a, run_time=T["label_in"])

        self.pause(0.45)
        flow_a = self.speed_flow(self.stretch_speed)
        self.reveal_flow(flow_a)
        cap_a = self.caption("Here the field speeds up from left to right.")
        self.pause(T["flow_hold"])

        eq_a = divergence_sign_equation("source", 43)
        card_a = equation_card(eq_a)
        card_a.move_to(np.array([4.45, 1.60, 0.0]))
        desc_a = txt("POSITIVE DIVERGENCE", 18, SOURCE, "MEDIUM")
        desc_a.move_to(np.array([4.45, 0.78, 0.0]))
        self.overlay_in(card_a, run_time=T["eq_in"])
        self.overlay_in(desc_a, run_time=0.6)
        cap_a = self.swap_caption(
            cap_a, "The flow stretches apart: it spreads out.",
            run_time=0.6,
        )
        self.play(Indicate(eq_a, color=SOURCE, scale_factor=1.06),
                  run_time=0.9)
        self.pause(T["hold"])

        flow_a.clear_updaters()
        self.play(
            FadeOut(field_a), FadeOut(flow_a),
            slow_a.animate.set_opacity(0.0),
            fast_a.animate.set_opacity(0.0),
            card_a.animate.set_opacity(0.0),
            desc_a.animate.set_opacity(0.0),
            cap_a.animate.set_opacity(0.0),
            run_time=0.4,
        )
        self.overlay_out(slow_a, run_time=0.1)
        self.overlay_out(fast_a, run_time=0.1)
        self.overlay_out(card_a, run_time=0.1)
        self.overlay_out(desc_a, run_time=0.1)
        self.overlay_out(cap_a, run_time=0.1)

        # ---------------------------------------------------------------
        # Case B — show the field first, then feed in a new continuous stream
        # ---------------------------------------------------------------
        field_b = vector_field_plane(
            self.squeeze_field, self.XS, self.YS,
            color=SINK, scale=0.36, max_length=0.72,
        )
        fast_b = txt("fast", 18, INK_MUTED)
        fast_b.move_to(np.array([-2.05, 1.82, 0.0]))
        slow_b = txt("slow", 18, INK_MUTED)
        slow_b.move_to(np.array([2.05, 1.82, 0.0]))
        self.play(
            LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in field_b],
                        lag_ratio=0.014),
            run_time=0.75,
        )
        self.overlay_in(fast_b, run_time=0.3)
        self.overlay_in(slow_b, run_time=0.3)
        self.pause(0.25)
        flow_b = self.speed_flow(self.squeeze_speed)
        self.reveal_flow(flow_b)
        cap_b = self.caption("Now the field slows down towards the right.")
        self.pause(T["flow_hold"])

        eq_b = divergence_sign_equation("sink", 43)
        card_b = equation_card(eq_b)
        card_b.move_to(np.array([4.45, 1.60, 0.0]))
        desc_b = txt("NEGATIVE DIVERGENCE", 18, SINK, "MEDIUM")
        desc_b.move_to(np.array([4.45, 0.78, 0.0]))
        self.overlay_in(card_b, run_time=T["eq_in"])
        self.overlay_in(desc_b, run_time=0.6)
        self.play(Indicate(eq_b, color=SINK, scale_factor=1.06),
                  run_time=0.9)
        cap_b = self.swap_caption(
            cap_b, "The flow piles up: it compresses.", run_time=0.6,
        )
        self.pause(T["hold"])

        flow_b.clear_updaters()
        self.play(
            FadeOut(field_b), FadeOut(flow_b),
            fast_b.animate.set_opacity(0.0),
            slow_b.animate.set_opacity(0.0),
            card_b.animate.set_opacity(0.0),
            desc_b.animate.set_opacity(0.0),
            cap_b.animate.set_opacity(0.0),
            run_time=T["fade"],
        )
        self.overlay_out(fast_b, run_time=0.1)
        self.overlay_out(slow_b, run_time=0.1)
        self.overlay_out(card_b, run_time=0.1)
        self.overlay_out(desc_b, run_time=0.1)
        self.overlay_out(cap_b, run_time=0.1)
        self.pause(1.0)
