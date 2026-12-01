# Gauss's Law — A Visual Introduction

Eleven silent Manim clips (nine storyboard scenes, with Scene 7 split into
three) that build Gauss's law for the electric flux density **D** from
physical intuition. Narration is recorded separately, so every clip is
deliberately quiet: no generated voice, no music, no sound effects.

The finished lecture runs about **10 minutes 5 seconds** at 1080p60 when
rendered with the default pause scale described below.

Everything here is new and self-contained. The shared visual language is
imported read-only from `../electric_flux/ef_common.py`; no file in that
folder is modified.

## What the lecture does — and does not — do

The lecture answers five questions, in order:

1. What happens to the total flux when the Gaussian sphere expands?
2. Does the size or shape of the closed surface matter?
3. Can the enclosed charge be read off the flux?
4. What about charges *outside* the surface?
5. How do you actually *choose* a useful surface?

It then states the law precisely and explains why symmetry is what turns
the integral into a tool.

Deliberately **not** included: derivations, numerical problems, the
divergence theorem, the differential form, Poisson's or Laplace's
equation, conductor boundary conditions, and the line/sheet field
calculations. Scenes 7a–7c use the known field of a point charge, a line
charge and a sheet only as *shapes of D*, never to derive those fields.

## Notation and conventions

| Quantity | Symbol | Type | Unit |
| --- | --- | --- | --- |
| Electric field intensity | **E** | vector | V/m |
| Electric flux density | **D** | vector | C/m² |
| Electric flux | Ψ | scalar | C |
| Closed Gaussian surface | *S* | surface | — |
| Surface element (outward) | d**S** | vector | m² |
| Angle between **D** and d**S** | θ | scalar | rad |

The one formula the lecture writes is

\[
\oint_S \mathbf{D}\cdot d\mathbf{S} = Q_{\text{enc}} .
\]

θ is always measured **between D and the outward normal**, never between
D and the surface itself. No ε₀ appears: **D** already contains it.

## Scenes

Preview lengths are measured with the default `GL_PAUSE_SCALE=1.25`.

| # | File | Scene class | Focus | Length |
| --- | --- | --- | --- | --- |
| 1 | `01_recall_field_and_d.py` | `RecallFieldAndFluxDensity` | E around positive and negative charge with 1/r² arrow lengths, crossfade E → D, then a patch: only the normal component crosses it. | 54.8 s |
| 2 | `02_expanding_sphere.py` | `ExpandingGaussianSphere` | Question 1: violet D vectors fill space from the opening; the sphere expands through that fixed field while the 20 crossings stay put. | 47.5 s |
| 3 | `03_shape_of_surface.py` | `ShapeOfGaussianSurface` | Question 2: violet D vectors fill space from the opening; sphere → larger sphere → cube → blob morph through that fixed field while the 20 ochre crossings stay put. | 47.8 s |
| 4 | `04_flux_and_enclosed_charge.py` | `FluxAndEnclosedCharge` | Question 3: an off-centre charge, a 2-D close-up of **D**·d**S** and θ, then the sum over patches gives Q_enc. | 79.6 s |
| 5 | `05_formal_statement.py` | `FormalStatement` | The law written precisely; each symbol read in place. | 46.5 s |
| 6 | `06_external_charges.py` | `ExternalCharges` | Question 4: an external charge enters and leaves; inward and outward crossings cancel. | 72.7 s |
| 7a | `07a_spherical_surface.py` | `SphericalSurface` | Question 5, sphere: D is normal and constant; a faint larger shell compares more probes with weaker D. | 53.9 s |
| 7b | `07b_cylindrical_surface.py` | `CylindricalSurface` | Question 5, cylinder: only the curved side is pierced; a wider shell shows the line-charge 1/r probe scaling. | 54.6 s |
| 7c | `07c_pillbox_surface.py` | `PillboxSurface` | Question 5, pillbox: only flat caps are pierced; wider caps add probes while D stays constant. | 62.9 s |
| 8 | `08_symmetry.py` | `SymmetryMatters` | Sphere vs irregular blob: the law always holds, but only the matched surface gives a shortcut. | 54.3 s |
| 9 | `09_transition.py` | `Recap` | Three-line recap, the equation one last time, and the hand-off to finding fields. | 28.2 s |

Scene 7 is a single storyboard scene. It is split into three clips so
each surface gets its own framing and its own choice of camera move;
`render_all.sh` concatenates them in order.

## Visual language

The palette continues Lecture 2 but makes **D** violet so it never
confuses with the teal **E**:

| Element | Colour |
| --- | --- |
| Background (parchment) | `#F7EBE1` |
| Text (ink) | `#181515` |
| Accent, positive charge | `#B4552D` |
| Negative charge | `#43617A` |
| **E** vectors | `#1F7A6B` |
| **D** vectors | `#6A4C93` |
| Gaussian surface | `#6F947F` |
| Outward normals, d**S** | `#B9832F` |
| Surface patches | `#D9A441` |
| Cards | `#FCF4EA` on `#DBC4B1` |

Typography is Inter for prose and LaTeX for mathematics. Headers, cards,
captions and the legend are fixed in the camera frame; every object with
physical meaning — charges, arrows, surfaces, patches, normals — lives in
true 3D and is projected by `ThreeDCamera`.

In Scene 1 the radial **E** vectors (and the **D** vectors they crossfade
into) sample three concentric Fibonacci shells at `r = 0.85, 1.40, 2.00`,
so the vectors occupy a volume rather than a plane. Continuous radial
field lines run from `r = 0.38` (just outside the charge surface) to `r = 2.35`. Every arrow is centred on
its sample point and its length is an affine image of the true magnitude
`E ∝ 1/r²`, defined once in `gl_common.py` and reused for both colours:

```text
L(r) = L_far + (L_near − L_far) · (E(r) − E(r_far)) / (E(r_near) − E(r_far))
L_near = 0.60,  L_far = 0.12
```

The near arrows are five times longer than the far ones. Because each
arrow is centred on its sample point, the arrowheads no longer pile up
on one radius (the old tail-anchored profile put three of four shells'
heads at `r ≈ 1.6`). The `0.12` floor keeps distant vectors readable.
Nearer objects are drawn slightly brighter to reinforce depth. Direction
is unchanged: outward for a positive source, inward for a negative one.

Scenes 2 and 3 deliberately separate the two ideas. Violet **D vectors fill
the whole 3-D volume from the opening**, on nested Fibonacci shells whose
lengths are an affine image of \(1/r^2\) (as in Scene 1). A gentle same-hue
ramp from deep violet near to pale violet far is only a secondary cue;
length carries the magnitude. The surface then moves *through* this
stationary field — expanding in Scene 2, morphing between four closed
shapes in Scene 3 — while 20 ochre heads mark the crossings. The tally is
fixed, so flux never looks like it grows with area. Neither scene has long
rays or surface probes.

Scenes 7a–7c use a separate, dimmer vocabulary of **equal-area comparison
probes** on a faint larger surface. These are sample locations, not extra
field lines: the crossing count never changes. For a point charge, probe
count grows as \(r^2\) while each D arrow shrinks as \(1/r^2\). For a line
charge it is count \(\propto r\) and D \(\propto 1/r\). For an infinite sheet
the probe count still grows with cap area, but D is distance-independent and
the arrows keep their length.

Camera preset (in `gl_common.py`):

```python
CAM_MAIN = dict(
    phi=70 * DEGREES,
    theta=-40 * DEGREES,
    zoom=0.90,
    focal_distance=26.0,
    frame_center=ORIGIN,
)
```

`frame_center` stays at the origin: fixed 2D overlays are not affected by
zoom, so moving the frame centre would slide the 3D content out from
under the text.

## Requirements

- Manim Community Edition **0.22.1**
- A LaTeX installation with `latex` and `dvisvgm`
- `ffmpeg` / `ffprobe`
- The **Inter** font installed

```bash
manim --version     # Manim Community v0.22.1
```

All scenes were developed inside the repository virtual environment, so
the shortest path from this folder is:

```bash
../../venv/bin/manim --version
```

## Rendering

### One scene, quick preview

```bash
../../venv/bin/manim -ql --disable_caching 04_flux_and_enclosed_charge.py FluxAndEnclosedCharge
```

Output: `media/videos/04_flux_and_enclosed_charge/480p15/FluxAndEnclosedCharge.mp4`

### One scene, final quality

```bash
../../venv/bin/manim -qh --disable_caching 04_flux_and_enclosed_charge.py FluxAndEnclosedCharge
```

Output: `media/videos/04_flux_and_enclosed_charge/1080p60/FluxAndEnclosedCharge.mp4`

### Everything, plus the combined lecture

```bash
./render_all.sh
```

The script renders all eleven clips at `-qh` (1080p60), then concatenates
them **without re-encoding** into:

```
media/Gauss_Law_Visual_Introduction_qh.mp4
```

Useful variants:

```bash
QUALITY=ql ./render_all.sh              # 480p15 preview of the whole lecture
JOIN=0 QUALITY=qm ./render_all.sh       # render 720p30 clips, do not join
JOIN_ONLY=1 ./render_all.sh             # join the clips that already exist
GL_PAUSE_SCALE=1.30 ./render_all.sh     # longer holds (see below)
```

The script uses `../../venv/bin/manim` when that executable exists and
falls back to `manim` on `PATH`. Set `MANIM=/path/to/manim` to override.

## Timing

Animation durations are fixed in each scene; only the **pauses between
beats** are scalable. Every scene calls `self.pause(t)`, and
`GaussScene.pause` multiplies `t` by the environment variable
`GL_PAUSE_SCALE` (default `1.0` in `gl_common.py`, `1.25` in
`render_all.sh`).

Measured totals for the eleven clips:

| `GL_PAUSE_SCALE` | Total |
| --- | --- |
| 1.00 | ≈ 9:00 |
| 1.15 | ≈ 9:40 |
| 1.25 | 10:05 (measured) |
| 1.35 | ≈ 10:32 |

The scale changes only silence between beats, so the animation itself
never needs retiming.

To land a different target:

```bash
GL_PAUSE_SCALE=1.10 ./render_all.sh
```

If `GL_PAUSE_SCALE` is not exported, `render_all.sh` uses `1.25`. When
rendering a single scene by hand, set it in the same command:

```bash
GL_PAUSE_SCALE=1.15 ../../venv/bin/manim -qh --disable_caching 02_expanding_sphere.py ExpandingGaussianSphere
```

To change fixed animation timings instead, edit the `T = dict(...)` block
at the top of each scene's `construct`. The keys are named after the beat
they control (`surf_in`, `field_in`, `patch_in`, `orbit`, ...). The final
`self.pause(...)` before the scene ends is the tail silence; that is the
cheapest place to add or remove breathing room without touching any
animation.

Note that the rendered durations are baked into the MP4 files. If you
change `GL_PAUSE_SCALE`, re-render (or at least re-render the affected
clips) before joining.

## Files

| File | Purpose |
| --- | --- |
| `gl_common.py` | Palette, camera presets, `GaussScene`, 3D arrows, charges, surfaces, patches, normals, cards, the close-up panel, and `pause()` scaling. |
| `01_…`–`09_…` | One module per scene; each is independently renderable. |
| `render_all.sh` | Render everything at one quality and concatenate. |
| `_smoke.py` | Optional two-second sanity render (`GLSmoke`) that checks fonts, charges, arrows, a surface and a billboard. |
| `media/` | Manim output; the combined file is written here. |

`gl_common.py` imports `ef_common.py` from `../electric_flux` read-only,
so the Lecture 2 look is reused rather than copied. Editing `gl_common.py`
affects all eleven clips; editing a scene file affects only that clip.

## Notes on the 3D setup

- Every scene is a `ThreeDScene` and renders cubes, spheres, blobs,
  cylinders and pillboxes as real geometry. There is no faked 2D
  projection anywhere.
- Irregular Gaussian surfaces come from `RadialShape`, which stores a
  radius function R(direction). That guarantees a genuinely closed,
  star-shaped surface, and lets normals be computed numerically and
  forced outward.
- 2D overlays (headers, captions, cards, the legend) are registered with
  `add_fixed_in_frame_mobjects`; labels that should stay legible in 3D
  (like `dS`, `θ`, `Q`) are billboards registered with
  `add_fixed_orientation_mobjects`.
- The camera orbit helper reads `get_phi()`, `get_theta()` and
  `get_zoom()`. In this Manim version the `phi`/`theta`/`zoom`
  attributes are constructor values and are not updated by
  `set_camera_orientation`, so reading them directly would snap the
  camera back to a flat view.
