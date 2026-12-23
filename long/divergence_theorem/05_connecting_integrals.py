"""Scene 5 — connecting surface flux and volume divergence.

The closed-surface flux and the accumulated divergence in the enclosed
volume are shown as two views of the same situation, then joined as the
Divergence Theorem.
"""

from dt_common import *


class ConnectingIntegrals(DivergenceScene):
    KICKER = "Lecture 8 · Divergence Theorem"
    TITLE = "Connecting Both Integrals"

    REGION_R = 2.05
    P = np.array([0.55, 0.35, 0.15])

    @staticmethod
    def D_field(x, y, z):
        # Same continuous field family as Scene 4 for visual continuity.
        return np.array([0.55 * x + 0.45, 0.55 * y + 0.20, 0.55 * z + 0.10], dtype=float)

    def field_vectors(self, points, scale=0.20, opacity=0.75):
        group = VGroup()
        for point in points:
            p = np.asarray(point, dtype=float)
            value = self.D_field(*p)
            mag = float(np.linalg.norm(value))
            if mag < 1e-6:
                continue
            d = unit(value)
            length = float(np.clip(scale * mag, 0.12, 0.42))
            group.add(arrow3d(
                p - d * length / 2.0, d, length,
                color=D_COLOR, thickness=0.016,
                tip_height=0.12, tip_radius=0.045,
                opacity=opacity,
                shaft_resolution=(5, 8), head_resolution=(3, 12),
            ))
        return group

    def volume_sample_cubes(self, radius=1.78, n=7):
        """Small cubic volume samples, inset so the sphere keeps a clean edge."""
        cubes = VGroup()
        coords = np.linspace(-radius, radius, n)
        for x in coords:
            for y in coords:
                for z in coords:
                    center = np.array([x, y, z], dtype=float)
                    if np.linalg.norm(center) <= radius:
                        cube = Cube(side_length=0.16)
                        cube.set_fill(SURFACE_DARK, opacity=0.72)
                        cube.set_stroke(SURFACE_DARK, width=0.45, opacity=0.5)
                        cube.move_to(center)
                        cube.cell_center = center
                        cubes.add(cube)
        return cubes

    def contribution_glow(self, center, radius=0.12, color=SOURCE):
        glow = Sphere(radius=radius, resolution=(10, 10))
        glow.set_fill(color, opacity=0.16)
        glow.set_stroke(color, width=0.5, opacity=0.25)
        glow.move_to(center)
        return glow

    def construct(self):
        T = dict(
            setup=1.0,
            surface_eq=1.0,
            to_volume=1.2,
            volume_eq=1.0,
            connect=1.2,
            theorem=1.2,
        )

        self.set_camera_orientation(**CAM_MAIN)
        self.show_header(self.KICKER, self.TITLE, title_size=29, run_time=0.8)

        # ---------------------------------------------------------------
        # Shared geometry: same closed region / field as Scene 4
        # ---------------------------------------------------------------
        region = Sphere(radius=self.REGION_R, resolution=(28, 28))
        region.set_fill(SURFACE, opacity=0.03)
        region.set_stroke(SURFACE_DARK, width=1.2, opacity=0.35)
        region.move_to(ORIGIN)

        shape = sphere_shape(self.REGION_R)
        boundary = surface_mobject(
            shape, fill_color=SURFACE, fill_opacity=0.02,
            stroke_color=SURFACE_DARK, stroke_width=1.2, stroke_opacity=0.50,
        )
        boundary_rings = silhouette_rings(
            shape, color=SURFACE_DARK,
            n_lat=6, n_lon=4, opacity=0.12, stroke_width=0.8,
        )

        pts = []
        for x in np.linspace(-1.55, 1.55, 5):
            for y in np.linspace(-1.55, 1.55, 5):
                for z in np.linspace(-1.15, 1.15, 3):
                    p = np.array([x, y, z], dtype=float)
                    if np.linalg.norm(p) <= 1.75:
                        pts.append(p)
        field = self.field_vectors(pts, scale=0.20, opacity=0.70)

        # Surface-crossing arrows (outward flux through the closed surface).
        surface_arrows = VGroup()
        for direction in shell_directions(18, spin=0.35):
            p = self.REGION_R * direction
            value = self.D_field(*p)
            surface_arrows.add(flux_crossing(
                p, value, direction,
                length=0.52, thickness=0.024,
                tip_height=0.14, tip_radius=0.052,
            ))

        self.play(FadeIn(region), Create(boundary), FadeIn(boundary_rings), run_time=T["setup"])
        self.play(LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in field], lag_ratio=0.01),
                  run_time=1.4)
        self.play(LaggedStart(*[FadeIn(a) for a in surface_arrows], lag_ratio=0.03), run_time=1.0)

        # ---------------------------------------------------------------
        # A. Surface integral view
        # ---------------------------------------------------------------
        surface_eq = surface_flux_expression(44)
        surface_card = equation_card(surface_eq, pad_x=0.2, pad_y=0.2)
        surface_card.to_corner(UL, buff=0.42).shift(DOWN * 0.55)
        surface_label = txt("Net outward flux through the closed surface", 18, INK_MUTED, "MEDIUM")
        surface_label.next_to(surface_card, DOWN, buff=0.12).align_to(surface_card, LEFT)

        cap = self.caption("Look at the boundary: D crosses the closed surface outward.")
        self.overlay_in(surface_card, run_time=0.9)
        self.overlay_in(surface_label, run_time=0.6)
        cap = self.swap_caption(
            cap,
            "Net outward flux through the closed surface.",
            run_time=0.6,
        )
        self.pause(2.8)

        # ---------------------------------------------------------------
        # B. Volume / accumulated divergence view
        # ---------------------------------------------------------------
        cap = self.swap_caption(
            cap,
            "Now look inside the same region.",
            run_time=0.6,
        )
        self.play(
            surface_arrows.animate.set_opacity(0.18),
            boundary.animate.set_stroke(opacity=0.28),
            region.animate.set_fill(opacity=0.05),
            field.animate.set_opacity(0.25),
            run_time=0.8,
        )

        inside = self.volume_sample_cubes()
        representative = list(inside)[::8]
        glows = VGroup(*[
            self.contribution_glow(c.cell_center, radius=0.085, color=SOURCE)
            for c in representative
        ])
        for c in inside:
            c.set_fill(SOURCE, opacity=0.06)
            c.set_stroke(SOURCE, width=0.7, opacity=0.24)

        self.play(
            LaggedStart(*[FadeIn(c) for c in inside], lag_ratio=0.015),
            run_time=1.2,
        )
        self.play(LaggedStart(*[FadeIn(g, scale=0.6) for g in glows], lag_ratio=0.01), run_time=1.0)

        volume_eq = volume_divergence_expression(42)
        volume_card = equation_card(volume_eq, pad_x=0.2, pad_y=0.2)
        volume_card.next_to(surface_card, DOWN, buff=0.72).align_to(surface_card, LEFT)
        volume_label = txt("Accumulated divergence throughout the volume", 18, INK_MUTED, "MEDIUM")
        volume_label.next_to(volume_card, DOWN, buff=0.12).align_to(volume_card, LEFT)

        self.overlay_in(volume_card, run_time=0.9)
        self.overlay_in(volume_label, run_time=0.6)
        cap = self.swap_caption(
            cap,
            "Accumulated divergence throughout the volume.",
            run_time=0.6,
        )
        self.pause(3.0)

        # ---------------------------------------------------------------
        # C. Connect both views into the Divergence Theorem
        # ---------------------------------------------------------------
        cap = self.swap_caption(
            cap,
            "The boundary flux and the accumulated divergence describe the same total.",
            run_time=0.6,
        )
        self.play(
            surface_arrows.animate.set_opacity(0.55),
            field.animate.set_opacity(0.18),
            glows.animate.set_opacity(0.55),
            run_time=0.8,
        )
        self.pause(1.2)

        theorem = theorem_equation(46)
        theorem_card = equation_card(theorem, pad_x=0.22, pad_y=0.22)
        theorem_card.move_to(np.array([0.0, 2.15, 0.0]))
        theorem.move_to(theorem_card.get_center())
        theorem_group = VGroup(theorem_card, theorem)
        theorem_group.set_z_index(21)

        self.play(
            FadeOut(surface_label),
            FadeOut(volume_label),
            run_time=0.4,
        )
        self.unfix(surface_label, volume_label)

        # Bring the two expressions together into the theorem.
        surface_eq_copy = surface_eq.copy()
        volume_eq_copy = volume_eq.copy()
        self.add_fixed_in_frame_mobjects(surface_eq_copy, volume_eq_copy)
        self.play(
            surface_eq_copy.animate.move_to(theorem[0:2]).set_opacity(0.0),
            volume_eq_copy.animate.move_to(theorem[3:]).set_opacity(0.0),
            FadeOut(surface_card),
            FadeOut(volume_card),
            FadeIn(theorem_group),
            run_time=1.2,
        )
        self.unfix(surface_card, volume_card, surface_eq_copy, volume_eq_copy)
        self.remove(surface_eq_copy, volume_eq_copy)
        self.add_fixed_in_frame_mobjects(theorem_group)

        cap = self.swap_caption(cap, "This is the Divergence Theorem.", run_time=0.6)
        self.pause(3.4)

        # Final quiet frame.
        self.play(
            FadeOut(cap),
            run_time=0.6,
        )
        self.unfix(cap)
        self.pause(1.0)
