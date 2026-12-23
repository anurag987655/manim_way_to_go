"""Scene 4 — local divergence becomes a volume integral.

A continuous D field fills a closed region. Zooming into one point shows a
small differential volume element: divergence is local net outward flux per
unit volume. Partitioning the whole region and adding each element's
(div D) dV contribution leads to the volume integral of divergence.
"""

from dt_common import *


class LocalDivergenceToVolume(DivergenceScene):
    KICKER = "Lecture 8 · Divergence Theorem"
    TITLE = "From Local Divergence to Volume"

    REGION_R = 2.05
    P = np.array([0.55, 0.35, 0.15])
    SMALL_HALF = 0.34

    @staticmethod
    def D_field(x, y, z):
        # Continuous field with positive divergence everywhere; no physical source drawn.
        return np.array([0.55 * x + 0.45, 0.55 * y + 0.20, 0.55 * z + 0.10], dtype=float)

    def field_vectors(self, points, scale=0.20, opacity=0.82):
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

    def cube_flux_arrows(self, cube, length=0.46):
        arrows = VGroup()
        for name, normal, _, _ in FACE_DEFS:
            face = cube.faces[name]
            center = np.asarray(face.face_center, dtype=float)
            n = np.asarray(normal, dtype=float)
            # Two sample points per face so "entering and leaving" is visible.
            for s in (-0.33, 0.33):
                # pick a tangent direction that is not parallel to n
                t = RIGHT if abs(n[0]) < 0.9 else UP
                t = unit(np.cross(n, t))
                p = center + t * (cube.half * s)
                value = self.D_field(*p)
                arrow = flux_crossing(
                    p, value, n,
                    length=length, thickness=0.024,
                    tip_height=0.14, tip_radius=0.052,
                )
                arrows.add(arrow)
        return arrows

    def volume_sample_points(self, radius=1.78, n=7):
        """A quiet lattice of small cubic volume samples inside the sphere."""
        points = VGroup()
        coords = np.linspace(-radius, radius, n)
        for x in coords:
            for y in coords:
                for z in coords:
                    center = np.array([x, y, z], dtype=float)
                    if np.linalg.norm(center) <= radius:
                        marker = Cube(side_length=0.16)
                        marker.set_fill(SURFACE_DARK, opacity=0.72)
                        marker.set_stroke(SURFACE_DARK, width=0.45, opacity=0.5)
                        marker.move_to(center)
                        marker.sample_center = center
                        points.add(marker)
        return points

    def contribution_glow(self, center, radius=0.16, color=SOURCE):
        glow = Sphere(radius=radius, resolution=(10, 10))
        glow.set_fill(color, opacity=0.22)
        glow.set_stroke(color, width=0.6, opacity=0.35)
        glow.move_to(center)
        return glow

    def construct(self):
        T = dict(
            setup=1.2,
            question=0.8,
            pick=1.0,
            zoom_in=1.8,
            cube=1.0,
            flux=1.2,
            define=1.0,
            local=1.0,
            zoom_out=1.8,
            partition=1.4,
            accumulate=2.8,
            integral=1.2,
        )

        self.set_camera_orientation(**CAM_WIDE)
        self.show_header(self.KICKER, self.TITLE, title_size=29, run_time=0.8)
        self.move_camera(**CAM_MAIN, run_time=2.0)

        # ---------------------------------------------------------------
        # A. Continuous D field occupying a closed region
        # ---------------------------------------------------------------
        region = Sphere(radius=self.REGION_R, resolution=(28, 28))
        region.set_fill(SURFACE, opacity=0.04)
        region.set_stroke(SURFACE_DARK, width=1.2, opacity=0.40)
        region.move_to(ORIGIN)

        shape = sphere_shape(self.REGION_R)
        boundary = surface_mobject(
            shape, fill_color=SURFACE, fill_opacity=0.02,
            stroke_color=SURFACE_DARK, stroke_width=1.2, stroke_opacity=0.45,
        )
        boundary_rings = silhouette_rings(
            shape, color=SURFACE_DARK,
            n_lat=6, n_lon=4, opacity=0.10, stroke_width=0.7,
        )

        # Sample field inside the region (deterministic grid, clipped to sphere).
        pts = []
        for x in np.linspace(-1.55, 1.55, 5):
            for y in np.linspace(-1.55, 1.55, 5):
                for z in np.linspace(-1.15, 1.15, 3):
                    p = np.array([x, y, z], dtype=float)
                    if np.linalg.norm(p) <= 1.75:
                        pts.append(p)
        field = self.field_vectors(pts, scale=0.20, opacity=0.78)

        legend = legend_chip(r"\vec D", "Electric flux density", D_COLOR)
        legend.to_corner(UR, buff=0.42)

        self.play(FadeIn(region), Create(boundary), FadeIn(boundary_rings), run_time=T["setup"])
        self.play(LaggedStart(*[GrowFromPoint(a, a.arrow_tail) for a in field], lag_ratio=0.01),
                  run_time=1.6)
        self.overlay_in(legend, run_time=0.6)

        cap = self.caption("A continuous electric flux density field occupies a closed region.")
        self.pause(1.4)
        cap = self.swap_caption(
            cap,
            "How is the divergence of this field related to the total flux through the surface?",
            run_time=0.7,
        )
        self.pause(2.8)

        # ---------------------------------------------------------------
        # B. Select point P and zoom into a small differential volume
        # ---------------------------------------------------------------
        p_dot = Sphere(radius=0.055, resolution=(10, 10))
        p_dot.set_fill(INK, opacity=1.0)
        p_dot.set_stroke(INK, width=0)
        p_dot.move_to(self.P)
        p_label = MathTex("P", font_size=34, color=INK)
        p_label.next_to(p_dot, UR, buff=0.10)
        self.add_fixed_orientation_mobjects(p_label)

        cap = self.swap_caption(cap, "Pick a point P inside the region.", run_time=0.6)
        self.play(FadeIn(p_dot, scale=0.6), FadeIn(p_label), run_time=T["pick"])
        self.pause(1.0)

        self.play(
            region.animate.set_fill(opacity=0.015).set_stroke(opacity=0.18),
            boundary.animate.set_stroke(opacity=0.18),
            boundary_rings.animate.set_opacity(0.04),
            field.animate.set_opacity(0.25),
            run_time=0.8,
        )
        cap = self.swap_caption(cap, "Zoom into a small volume element around P.", run_time=0.6)
        self.move_camera(
            phi=72 * DEGREES, theta=-52 * DEGREES, zoom=1.85,
            frame_center=self.P + np.array([0.0, 0.0, -0.05]),
            run_time=T["zoom_in"],
        )
        self.pause(0.8)

        # ---------------------------------------------------------------
        # C. Differential cube: local flux entering and leaving
        # ---------------------------------------------------------------
        cube = transparent_cube(
            half=self.SMALL_HALF, center=self.P,
            color=SURFACE, edge_color=SURFACE_DARK,
            face_opacity=0.06, stroke_opacity=0.80,
            stroke_width=1.2, edge_thickness=0.009,
        )
        dv_label = MathTex(r"\Delta V", font_size=30, color=INK_MUTED)
        dv_label.next_to(cube, DOWN, buff=0.12)
        self.add_fixed_orientation_mobjects(dv_label)

        # Reveal the existing field near P (do not add new field lines).
        near = VGroup()
        far = VGroup()
        for a in field:
            center = a.get_center()
            if np.max(np.abs(center - self.P)) <= 0.75:
                near.add(a)
            else:
                far.add(a)

        self.play(FadeIn(cube), FadeIn(dv_label), run_time=T["cube"])
        self.play(
            near.animate.set_opacity(0.95),
            far.animate.set_opacity(0.08),
            region.animate.set_fill(opacity=0.01).set_stroke(opacity=0.08),
            boundary.animate.set_stroke(opacity=0.08),
            boundary_rings.animate.set_opacity(0.02),
            run_time=1.0,
        )
        cap = self.swap_caption(
            cap,
            "Electric flux density enters some faces and leaves others.",
            run_time=0.6,
        )
        self.pause(1.6)

        # ---------------------------------------------------------------
        # D. Local divergence definition
        # ---------------------------------------------------------------
        eq = divergence_limit_equation(34)
        card = equation_card(eq)
        card.to_corner(UL, buff=0.42).shift(DOWN * 0.55)
        self.overlay_in(card, run_time=0.9)
        cap = self.swap_caption(
            cap,
            "Divergence measures local net outward flux per unit volume.",
            run_time=0.6,
        )
        self.pause(2.2)

        local_note = VGroup(
            MathTex(r"\text{Net outward flux}", font_size=30, color=INK),
            MathTex(r"\approx", font_size=30, color=INK),
            MathTex(r"(\nabla\!\cdot\!\vec D)\,\Delta V", font_size=32, color=SOURCE),
        ).arrange(RIGHT, buff=0.14)
        local_card = equation_card(local_note, pad_x=0.18, pad_y=0.18)
        local_card.next_to(card, DOWN, buff=0.18).align_to(card, LEFT)
        self.overlay_in(local_card, run_time=0.8)
        cap = self.swap_caption(
            cap,
            "For this small element, the net outward flux is approximately (div D) ΔV.",
            run_time=0.6,
        )
        self.pause(2.6)

        # ---------------------------------------------------------------
        # E. Zoom out and fill the whole volume with small elements
        # ---------------------------------------------------------------
        # After the local formula, zoom out from the cube to the whole sphere.
        self.play(FadeOut(dv_label), FadeOut(p_label), run_time=0.6)
        cap = self.swap_caption(cap, "Zoom back out to the whole closed region.", run_time=0.6)
        cam = dict(CAM_MAIN)
        cam["frame_center"] = ORIGIN
        self.move_camera(**cam, run_time=T["zoom_out"])
        self.play(
            region.animate.set_fill(opacity=0.03).set_stroke(opacity=0.28),
            boundary.animate.set_stroke(opacity=0.38),
            boundary_rings.animate.set_opacity(0.08),
            field.animate.set_opacity(0.22),
            p_dot.animate.set_opacity(0.0),
            cube.animate.set_opacity(0.85),
            run_time=0.8,
        )
        self.remove(p_dot)
        self.pause(0.4)

        cap = self.swap_caption(
            cap,
            "Represent the volume by many small sample elements.",
            run_time=0.6,
        )
        # Small cubes suggest square volume elements while the inset lattice
        # keeps every element comfortably inside the spherical boundary.
        samples = self.volume_sample_points()
        sample_list = sorted(
            list(samples),
            key=lambda m: (round(m.sample_center[2], 2), round(m.sample_center[1], 2), round(m.sample_center[0], 2)),
        )

        # Let the cube dissolve into a contained point cloud of volume samples.
        self.play(FadeOut(cube), run_time=0.3)
        self.play(
            LaggedStart(*[FadeIn(m, scale=0.5) for m in sample_list], lag_ratio=0.008),
            run_time=1.8,
        )
        self.pause(0.8)

        # ---------------------------------------------------------------
        # F. Each element contributes (div D) dV; accumulate over volume
        # ---------------------------------------------------------------
        contrib_label = MathTex(r"(\nabla\!\cdot\!\vec D)\,\Delta V", font_size=30, color=SOURCE)
        contrib_card = equation_card(contrib_label, pad_x=0.16, pad_y=0.16)
        contrib_card.to_corner(UR, buff=0.42).shift(DOWN * 1.0)
        self.overlay_in(contrib_card, run_time=0.7)
        cap = self.swap_caption(
            cap,
            "Each small volume element contributes (div D) ΔV.",
            run_time=0.6,
        )

        # A clean representative accumulation (few glows, no per-cell animations).
        sample_markers = [m for m in samples if abs(m.sample_center[2]) < 0.5][::5]
        glows = VGroup(*[
            self.contribution_glow(m.sample_center, radius=0.085, color=SOURCE)
            for m in sample_markers
        ])

        self.play(FadeIn(glows), run_time=0.8)
        self.play(
            samples.animate.set_fill(SOURCE, opacity=0.82),
            field.animate.set_opacity(0.14),
            run_time=0.8,
        )
        cap = self.swap_caption(
            cap,
            "Adding these contributions gives the total divergence throughout the volume.",
            run_time=0.6,
        )
        self.pause(1.4)

        # ---------------------------------------------------------------
        # G. Transition to the volume integral
        # ---------------------------------------------------------------
        integral = volume_divergence_expression(42)
        integral_card = equation_card(integral, pad_x=0.2, pad_y=0.2)
        integral_card.next_to(local_card, DOWN, buff=0.22).align_to(local_card, LEFT)

        sum_hint = MathTex(r"\sum (\nabla\!\cdot\!\vec D)\,\Delta V", font_size=34, color=SOURCE)
        sum_card = equation_card(sum_hint, pad_x=0.18, pad_y=0.18)
        sum_card.move_to(contrib_card)

        self.overlay_out(contrib_card, run_time=0.4)
        self.add_fixed_in_frame_mobjects(sum_card)
        sum_card.set_z_index(20)
        self.play(FadeIn(sum_card), run_time=0.6)
        cap = self.swap_caption(
            cap,
            "In the limit of smaller elements, the sum becomes a volume integral.",
            run_time=0.6,
        )
        self.pause(1.4)

        self.play(ReplacementTransform(sum_card, integral_card), run_time=1.0)
        self.add_fixed_in_frame_mobjects(integral_card)
        integral_card.set_z_index(20)
        cap = self.swap_caption(
            cap,
            "This represents the accumulated divergence throughout the entire volume.",
            run_time=0.6,
        )
        self.pause(3.0)

        # Cleanup / end hold
        self.overlay_out(legend, run_time=0.5)
        self.play(FadeOut(cap), run_time=0.5)
        self.unfix(cap)
        self.pause(0.5)
