#!/usr/bin/env bash
# Render all Gauss's law clips in storyboard order and concatenate them
# into one silent MP4.
#
# Usage:
#   ./render_all.sh                       # final quality (-qh, 1080p60)
#   QUALITY=ql ./render_all.sh            # quick preview (-ql, 480p15)
#   GL_PAUSE_SCALE=1.30 ./render_all.sh   # longer pauses (see README)
#   JOIN=0 QUALITY=qm ./render_all.sh     # render only, no concatenation
#   JOIN_ONLY=1 ./render_all.sh           # concatenate existing clips only
#
# Requirements: Manim Community Edition 0.22.1, a working LaTeX
# installation, ffmpeg, and the Inter font.

set -euo pipefail
cd "$(dirname "$0")"

QUALITY="${QUALITY:-qh}"
JOIN="${JOIN:-1}"

# Pauses between beats are scaled at render time.  The default keeps the
# lecture around nine and a half minutes; see README.md for tuning.
export GL_PAUSE_SCALE="${GL_PAUSE_SCALE:-1.25}"

# Prefer the repository virtual environment when it is present.
if [[ -z "${MANIM:-}" ]]; then
    if [[ -x "../../venv/bin/manim" ]]; then
        MANIM="../../venv/bin/manim"
    else
        MANIM="manim"
    fi
fi

case "$QUALITY" in
    ql) QUALITY_DIR="${QUALITY_DIR:-480p15}" ;;
    qm) QUALITY_DIR="${QUALITY_DIR:-720p30}" ;;
    qh) QUALITY_DIR="${QUALITY_DIR:-1080p60}" ;;
    qk) QUALITY_DIR="${QUALITY_DIR:-2160p60}" ;;
    *)
        echo "QUALITY must be one of: ql, qm, qh, qk" >&2
        exit 1
        ;;
esac

# Scene 7 is one storyboard scene, split into three clips because each
# surface needs its own camera framing.
SCENES=(
    "01_recall_field_and_d.py RecallFieldAndFluxDensity"
    "02_expanding_sphere.py ExpandingGaussianSphere"
    "03_shape_of_surface.py ShapeOfGaussianSurface"
    "04_flux_and_enclosed_charge.py FluxAndEnclosedCharge"
    "05_formal_statement.py FormalStatement"
    "06_external_charges.py ExternalCharges"
    "07a_spherical_surface.py SphericalSurface"
    "07b_cylindrical_surface.py CylindricalSurface"
    "07c_pillbox_surface.py PillboxSurface"
    "08_symmetry.py SymmetryMatters"
    "09_transition.py Recap"
)

if [[ "${JOIN_ONLY:-0}" == "1" ]]; then
    echo "JOIN_ONLY=1: using existing clips; skipping the render pass."
else
    for entry in "${SCENES[@]}"; do
        read -r file class <<< "$entry"
        echo
        echo "=== Rendering ${class} (-${QUALITY}, pause scale ${GL_PAUSE_SCALE}) ==="
        "$MANIM" "-${QUALITY}" --disable_caching "$file" "$class"
    done
fi

if [[ "$JOIN" != "1" ]]; then
    echo
    echo "Skipping concatenation because JOIN=${JOIN}."
    exit 0
fi

LIST="$(mktemp)"
trap 'rm -f "$LIST"' EXIT

echo
echo "=== Collecting rendered clips ==="
total=0
for entry in "${SCENES[@]}"; do
    read -r file class <<< "$entry"
    stem="${file%.py}"
    clip="media/videos/${stem}/${QUALITY_DIR}/${class}.mp4"
    if [[ ! -f "$clip" ]]; then
        echo "Could not find ${clip} (expected ${QUALITY_DIR} for QUALITY=${QUALITY})." >&2
        echo "Render it first, or drop JOIN_ONLY=1." >&2
        exit 1
    fi
    echo "  ${clip}"
    # The concat demuxer needs single quotes escaped inside the list file.
    printf "file '%s'\n" "$(realpath "$clip" | sed "s/'/'\\\\''/g")" >> "$LIST"
done

OUT="media/Gauss_Law_Visual_Introduction_${QUALITY}.mp4"
echo
echo "=== Concatenating into ${OUT} ==="
mkdir -p media
ffmpeg -y -f concat -safe 0 -i "$LIST" -c copy -movflags +faststart "$OUT"

echo
echo "Done."
echo "  Combined lecture: ${OUT}"
if command -v ffprobe >/dev/null 2>&1; then
    printf "  Duration: "
    ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$OUT"
    printf "  Video: "
    ffprobe -v error -select_streams v:0 -show_entries \
        stream=width,height,r_frame_rate -of \
        default=nw=1:nk=0 "$OUT" | tr '\n' ' '
    echo
fi
