# Electric Flux & Electric Flux Density

A nine-scene Manim Community Edition lecture for IOE engineering students.
It builds electric flux from the field-line picture, introduces electric flux
density **D**, and ends by asking the questions that motivate Gauss's law
without stating or deriving it.

The whole lecture is about 3 minutes 46 seconds at 1080p60.

## Notation and conventions

| Quantity | Symbol | Type | Unit |
| --- | --- | --- | --- |
| Electric field intensity | **E** | vector | V/m |
| Electric flux density | **D** | vector | C/m² |
| Electric flux | Ψ | scalar | C |

The formal definition used in the lecture is

\[
\Psi = \int_S \mathbf{D}\cdot d\mathbf{S}.
\]

The surface element is

\[
d\mathbf{S} = \hat{\mathbf{a}}_N\,dS,
\]

where \(\hat{\mathbf{a}}_N\) is the unit normal. The angle \(\theta\) is
**always measured between D and the surface normal**, never between D and the
surface plane. Its normal component is \(D_N = D\cos\theta\).

For a **uniform field over a flat surface** the integral reduces to the special
case

\[
\Psi = DS\cos\theta.
\]

For free space, \(\mathbf{D}=\varepsilon_0\mathbf{E}\). For a linear,
isotropic dielectric, \(\mathbf{D}=\varepsilon\mathbf{E}
=\varepsilon_0\varepsilon_r\mathbf{E}\). In general,
\(\mathbf{D}=\varepsilon_0\mathbf{E}+\mathbf{P}\), where **P** is the
polarisation.

## Scenes

| # | File | Scene class | Focus | Preview length |
| --- | --- | --- | --- | --- |
| 1 | `01_introduction_and_recall.py` | `IntroductionAndRecall` | Recall field around positive and negative charges; introduce an imaginary surface and the flux question. | 24.0 s |
| 2 | `02_electric_flux.py` | `ElectricFlux` | Flux as the amount of field crossing a surface; Ψ is a scalar. | 22.3 s |
| 3 | `03_electric_flux_density.py` | `ElectricFluxDensity` | Flux per unit normal area; `D = Ψ/S` for the uniform perpendicular case; D is a vector with unit C/m². | 26.4 s |
| 4 | `04_relationship_e_and_d.py` | `RelationshipBetweenEAndD` | E and D in free space and in a linear dielectric, with aligned dipoles and a summary of the three relationships. | 27.1 s |
| 5 | `05_surface_vector.py` | `SurfaceVector` | A surface patch carries area and orientation: `dS = â_N dS`. | 18.3 s |
| 6 | `06_surface_orientation.py` | `SurfaceOrientation` | θ measured from D to the normal; maximum, intermediate and zero flux; `D_N = D cos θ`. | 23.7 s |
| 7 | `07_flux_through_surface.py` | `FluxThroughSurface` | Patch contribution `dΨ = D·dS`, the general integral `Ψ = ∫_S D·dS`, and the uniform flat-surface special case `Ψ = DS cos θ`. | 28.7 s |
| 8 | `08_open_and_closed_surfaces.py` | `OpenAndClosedSurfaces` | An open rectangular sheet becomes a closed sphere with a positive charge inside; outward normal marked. | 21.3 s |
| 9 | `09_gauss_law_teaser.py` | `GaussLawTeaser` | Expand the sphere, replace it with a cube, ask three unanswered questions, and end on “Next: Gauss's Law”. | 35.3 s |

Scene 9 deliberately does **not** state, derive, or name the formula of
Gauss's law. It only asks:

1. If the sphere keeps expanding, what happens to the total flux?
2. Does the total flux depend on the size or shape of the closed surface?
3. Can the enclosed charge be found from the flux alone?

## Visual style

- Background: `#F7EBE1`
- Main text: `#181515`
- Accent: `#B4552D`
- Typography: Inter; mathematics is typeset with LaTeX.
- Field lines and E vectors use a muted teal; D vectors use a muted blue;
  surface normals use ochre; surfaces use sage green.

All shared colours, typography, arrows, charges, surfaces and cards live in
`ef_common.py`. Each scene imports that module, so every file can still be
rendered on its own.

## Requirements

- Manim Community Edition **0.22.1** (developed and tested with this version)
- A LaTeX installation with `latex` and `dvisvgm`
- `ffmpeg` / `ffprobe`
- The **Inter** font installed

Check the Manim version with:

```bash
manim --version
```

## Rendering

### One scene (preview)

```bash
manim -ql --disable_caching 01_introduction_and_recall.py IntroductionAndRecall
```

The result is written to:

```
media/videos/01_introduction_and_recall/480p15/IntroductionAndRecall.mp4
```

### One scene (final quality)

```bash
manim -qh --disable_caching 06_surface_orientation.py SurfaceOrientation
```

Final 1080p60 output is written under `media/videos/06_surface_orientation/1080p60/`.

### All nine scenes plus the combined lecture

```bash
./render_all.sh
```

Useful variants:

```bash
QUALITY=ql ./render_all.sh        # quick 480p15 pass
QUALITY=qm ./render_all.sh        # 720p30 pass
JOIN=0 QUALITY=qh ./render_all.sh # render scenes only, no concatenation
JOIN_ONLY=1 QUALITY=qh ./render_all.sh  # concatenate existing clips only
```

The combined file is:

```
media/Electric_Flux_and_Flux_Density_qh.mp4
```

## Physics caveats worth stating in class

- Field lines are a visual aid, not physical objects. Their density is used
  only as a pictorial proxy for field strength.
- \(D = \Psi/S\) is used in Scene 3 only for a uniform field perpendicular to
  a flat surface. The general definition is the surface integral in Scene 7.
- \(\Psi = DS\cos\theta\) is **not** general. It is the special case of a
  uniform field over a flat surface.
- \(D = \varepsilon E\) requires a linear, isotropic dielectric. The general
  relation includes the polarisation \(P\).
- For an open surface the positive side is fixed by the chosen normal. For a
  closed surface the convention is the outward normal.
- The lecture stops before Gauss's law on purpose, so Scene 9 is a cliffhanger,
  not a proof.

## File map

```
ef_common.py                       shared palette, typography and geometry
01_introduction_and_recall.py      Scene 1
02_electric_flux.py                Scene 2
03_electric_flux_density.py        Scene 3
04_relationship_e_and_d.py         Scene 4
05_surface_vector.py               Scene 5
06_surface_orientation.py          Scene 6
07_flux_through_surface.py         Scene 7
08_open_and_closed_surfaces.py     Scene 8
09_gauss_law_teaser.py             Scene 9
render_all.sh                      render all scenes and concatenate
README.md                          this file
media/Electric_Flux_and_Flux_Density_qh.mp4   rendered combined lecture
```
