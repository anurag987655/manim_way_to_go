"""Temporary visual smoke test (not part of the lecture)."""

from gl_common import *


class GLSmoke(GaussScene):
    def construct(self):
        self.show_header("Lecture 3 · Gauss's Law", "Smoke Test", run_time=0.1)

        charge = Charge3D(+1, radius=0.34)
        self.add_charge(charge)

        dirs = fibonacci_directions(18)
        arrows = radial_arrows(ORIGIN, dirs, 0.62, 1.55, color=FIELD)
        self.add(arrows)

        shape = sphere_shape(2.35)
        surf = surface_mobject(shape)
        self.add(surf)

        lab = math(r"\vec E", 40, FIELD)
        lab.move_to(np.array([-1.85, -0.4, 1.75]))
        self.billboard(lab)

        cap = txt("Electric field intensity points away from a positive charge.",
                  22, INK_MUTED)
        cap.move_to(DOWN * 3.35)
        self.add_fixed_in_frame_mobjects(cap)

        self.wait(0.1)
