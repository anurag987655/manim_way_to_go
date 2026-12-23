# Divergence Theorem — A Conceptual Visual Lecture

Four independently renderable Manim Community Edition 0.22.1 clips for the
Electricity & Magnetism sequence. This lecture follows *Electric Flux* and
*Gauss's Law*. Narration is recorded separately: every clip is silent.

The single message of these clips:

> Divergence is the local spreading or piling-up of a field: positive charges
> are sources of **D**, negative charges are sinks, and a steady field has zero
> divergence.

The lecture deliberately avoids derivations, coordinate expressions and
numerical problems. It builds physical intuition in six steps:

| # | File | Scene class | Beat |
| --- | --- | --- | --- |
| 1 | `01_recall_gauss_law.py` | `RecallGaussLaw` | Short recall of charge → **D** → closed surface → ∮**D**·d**S** = Q, then zoom into a small region |
| 2 | `02_understanding_divergence.py` | `UnderstandingDivergence` | Outward, inward and steady fields with visible flow arcs: source (+), sink (−), zero (steady) |
| 2b | `02b_slow_fast_divergence.py` | `SlowFastDivergence` | Flow that speeds up (spreads, +) and slows down (piles up, −) |
| 3 | `03_sources_and_sinks.py` | `SourcesAndSinks` | Positive/negative charge as source/sink of **D** (no finite divergence assigned at the ideal point) |
| 4 | `04_local_divergence_to_volume.py` | `LocalDivergenceToVolume` | Local divergence at a point P as net outward flux per unit volume, then accumulated as ∫V (∇·D) dV |
| 5 | `05_connecting_integrals.py` | `ConnectingIntegrals` | Boundary flux and accumulated volume divergence brought together as the Divergence Theorem |

## Architecture and reuse

`dt_common.py` is the only shared module. It imports the existing
`../gauss_law/gl_common.py` **read-only**, which in turn imports
`../electric_flux/ef_common.py` read-only. Nothing in those projects is
modified. Reused unchanged:

* palette foundations (`BG`, `INK`, `RUST`, `NEG`, `D_COLOR`, `FIELD`,
  `SURFACE`, `NORMAL`, `PATCH`, `PANEL`, `BORDER`), Inter typography,
  `txt`, `math`, `header`, `caption`, cards and chips;
* `GaussScene` (fixed-in-frame overlays, billboards, camera helpers,
  pause scaling), all camera presets and `screen_offset`;
* 3D primitives `arrow3d`, `dot3d`, `Charge3D`, `radial_field_vectors`,
  `radial_field_lines`, `sphere_shape`, `surface_mobject`,
  `silhouette_rings`, `gauss_equation` and the cylinder/plane helpers.

`dt_common.py` adds only what the new lecture needs:

* `SOURCE`, `SINK`, `ZERO` divergence colours;
* `vector_field_plane()` and `vector_field_volume()` — arrows sampled from a
  **callable field**, with direction and length derived from the field value,
  never from arrow density; plus `grid_points()` and `sample_field()`;
* `transparent_cube()`, `subdivided_cube()`, `cube_edges()` and face-normal
  helpers;
* signed flux arrows and the divergence/theorem expressions;
* `DivergenceScene`, which adds `DT_PAUSE_SCALE` timing without touching
  Gauss's Law timing.

Scene files contain only storyboard logic; no complex geometry is duplicated.

## Physics conventions

* **D** points away from positive charge, toward negative charge; its colour
  stays the Gauss-lecture violet `#6A4C93`.
* d**S** always points **outward**. Outward flux is positive, inward negative.
* Scene 2 shows the z = 0 slice of three real 3D fields:
  **A** = (x, y, z), **A** = (−x, −y, −z) and **A** = (1, 0, 0), whose
  divergences are +3, −3 and 0. The flow is drawn as small, thin arcs that
  stream outward for the source, inward for the sink, and straight through
  for the steady field. Each arc drifts at the local field velocity, so its
  length and its colour (quiet teal → teal → burnt amber) follow the local speed as
  well. Arrow length is proportional to the local magnitude; arrow density is
  not used as a cue.
* Scene 2b compares **A** = (1 + 0.30x, 0, 0) and **A** = (1 − 0.30x, 0, 0).
  The changing speed makes the flow arcs spread apart or pile up — and
  lengthen and warm from teal toward burnt amber where the flow is fast —
  giving positive or negative divergence without changing the arrow
  direction.
* A point charge is drawn as a source/sink symbol; no ordinary finite value
  is assigned to ∇·**D** at the exact ideal-point location.
* No ε₀, no coordinate divergence formulas, no numerical examples.

## Visual language

| Element | Colour |
| --- | --- |
| Background / text / accent | `#F7EBE1` / `#181515` / `#B4552D` |
| Electric flux density **D** | `#6A4C93` (violet, as in previous lectures) |
| Electric field lines | `#1F7A6B` (teal) |
| Positive divergence / source | `#D97642` (warm orange) |
| Negative divergence / sink | `#43617A` (muted blue) |
| Zero divergence / solenoidal | `#5F8A6B` (complementary green) |
| Flow arcs (scenes 2 and 2b) | `#6FA49F` → `#2C7F77` → `#6B4212` (quiet teal → teal → burnt amber, by local speed) |
| Outward normals, d**S** | `#B9832F` (ochre) |
| Transparent surfaces / cubes | `#6F947F` |
| Cards | `#FCF4EA` on `#DBC4B1` |

All geometry is vector geometry projected by `ThreeDScene`. Abstract field
slices use the flat camera; charges and volumes use the shared 3D lecture
camera. Headers, equations and captions are fixed in the camera frame.

## Requirements

* Manim Community Edition **0.22.1**
* LaTeX with `latex` and `dvisvgm`
* ffmpeg / ffprobe, mpv for preview playback
* The Inter font

## Rendering

From this directory:

```bash
../../venv/bin/manim -ql --disable_caching 01_recall_gauss_law.py RecallGaussLaw
```

`-ql` renders a 480p15 MP4 into `media/videos/<scene>/480p15/<Class>.mp4`.
For final quality use `-qh` (1080p60). To render everything:

```bash
./render_all.sh                 # 1080p60
QUALITY=ql ./render_all.sh      # 480p15 previews
```

`DT_PAUSE_SCALE` scales only the pauses between beats (default 1.0);
`render_all.sh` exports 1.25 by default, matching the Gauss lecture.
`./make_previews.sh` renders the low-quality clips, copies the MP4s into
`previews/` and builds one contact sheet per scene for visual inspection. It can
also update a subset, for example `SCENES="3" ./make_previews.sh`, while keeping
the complete scene index in `previews/README_previews.md`.

Preview clips are rendered as H.264 854×480/15 fps MP4s for visual inspection
(readable headers, equations and captions, correct field directions and signed
crossings, and frame-edge clipping). Narration timing notes are in `SCRIPTS.md`.

## Files

| File | Purpose |
| --- | --- |
| `dt_common.py` | Shared visual language and geometry helpers |
| `01_…`–`05_…` plus `02b_…` | Six independently renderable scenes |
| `render_all.sh` | Render all clips and concatenate into one silent MP4 |
| `make_previews.sh` | 480p15 previews → `previews/` (+ contact sheets) |
| `previews/` | MP4 previews and inspection contact sheets |
| `media/Divergence_Theorem_ql.mp4` | Combined silent low-quality lecture |
| `SCRIPTS.md` | Narration scripts with approximate beat times |
