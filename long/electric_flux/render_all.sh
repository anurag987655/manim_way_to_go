#!/usr/bin/env bash
# Render all nine scenes of the Electric Flux & Flux Density lecture and
# concatenate them, in order, into one MP4.
#
# Usage:
#   ./render_all.sh                 # final quality (-qh, 1080p60)
#   QUALITY=ql ./render_all.sh      # quick preview (-ql, 480p15)
#   JOIN=0 QUALITY=qm ./render_all.sh
#   JOIN_ONLY=1 QUALITY=qh ./render_all.sh   # concatenate existing clips
#
# Requirements: Manim Community Edition, a working LaTeX installation,
# ffmpeg, and the Inter font.

set -euo pipefail
cd "$(dirname "$0")"

QUALITY="${QUALITY:-qh}"
JOIN="${JOIN:-1}"

case "$QUALITY" in
    ql|qm|qh|qk) ;;
    *)
        echo "QUALITY must be one of: ql, qm, qh, qk" >&2
        exit 1
        ;;
esac

SCENES=(
    "01_introduction_and_recall.py IntroductionAndRecall"
    "02_electric_flux.py ElectricFlux"
    "03_electric_flux_density.py ElectricFluxDensity"
    "04_relationship_e_and_d.py RelationshipBetweenEAndD"
    "05_surface_vector.py SurfaceVector"
    "06_surface_orientation.py SurfaceOrientation"
    "07_flux_through_surface.py FluxThroughSurface"
    "08_open_and_closed_surfaces.py OpenAndClosedSurfaces"
    "09_gauss_law_teaser.py GaussLawTeaser"
)

if [[ "${JOIN_ONLY:-0}" == "1" ]]; then
    echo "JOIN_ONLY=1: using existing clips; skipping the render pass."
else
    for entry in "${SCENES[@]}"; do
        read -r file class <<< "$entry"
        echo
        echo "=== Rendering ${class} (-${QUALITY}) ==="
        manim "-${QUALITY}" --disable_caching "$file" "$class"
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
for entry in "${SCENES[@]}"; do
    read -r file class <<< "$entry"
    stem="${file%.py}"
    clip="$(
        find "media/videos/${stem}" -mindepth 2 -maxdepth 2 \
            -type f -name "${class}.mp4" -printf '%T@ %p\n' \
        | sort -nr | head -n 1 | cut -d' ' -f2-
    )"
    if [[ -z "$clip" || ! -f "$clip" ]]; then
        echo "Could not find the rendered clip for ${class}." >&2
        exit 1
    fi
    echo "  ${clip}"
    # The concat demuxer needs single quotes escaped inside the list file.
    printf "file '%s'\n" "$(realpath "$clip" | sed "s/'/'\\\\''/g")" >> "$LIST"
done

OUT="media/Electric_Flux_and_Flux_Density_${QUALITY}.mp4"
echo
echo "=== Concatenating into ${OUT} ==="
ffmpeg -y -f concat -safe 0 -i "$LIST" -c copy -movflags +faststart "$OUT"

echo
echo "Done."
echo "  Combined lecture: ${OUT}"
if command -v ffprobe >/dev/null 2>&1; then
    printf "  Duration: "
    ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$OUT"
fi
