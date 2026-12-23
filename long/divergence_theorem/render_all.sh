#!/usr/bin/env bash
# Render all Divergence Theorem clips in storyboard order and join them.
#
#   ./render_all.sh                 # 1080p60, DT_PAUSE_SCALE=1.25
#   QUALITY=ql ./render_all.sh      # 480p15 previews
#   JOIN=0 ./render_all.sh          # render only, no concatenation
#   JOIN_ONLY=1 ./render_all.sh     # concatenate existing clips only

set -euo pipefail
cd "$(dirname "$0")"

QUALITY="${QUALITY:-qh}"
JOIN="${JOIN:-1}"
export DT_PAUSE_SCALE="${DT_PAUSE_SCALE:-1.25}"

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

SCENES=(
    "01_recall_gauss_law.py RecallGaussLaw"
    "02_understanding_divergence.py UnderstandingDivergence"
    "02b_slow_fast_divergence.py SlowFastDivergence"
    "03_sources_and_sinks.py SourcesAndSinks"
    "04_local_divergence_to_volume.py LocalDivergenceToVolume"
    "05_connecting_integrals.py ConnectingIntegrals"
)

if [[ "${JOIN_ONLY:-0}" != "1" ]]; then
    for entry in "${SCENES[@]}"; do
        read -r file class <<< "$entry"
        echo
        echo "=== Rendering ${class} (-${QUALITY}, pause scale ${DT_PAUSE_SCALE}) ==="
        "$MANIM" "-${QUALITY}" --disable_caching "$file" "$class"
    done
else
    echo "JOIN_ONLY=1: using existing clips; skipping the render pass."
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
    clip="media/videos/${stem}/${QUALITY_DIR}/${class}.mp4"
    if [[ ! -f "$clip" ]]; then
        echo "Could not find ${clip} (expected ${QUALITY_DIR} for QUALITY=${QUALITY})." >&2
        exit 1
    fi
    printf "file '%s'\n" "$(realpath "$clip" | sed "s/'/'\\\\''/g")" >> "$LIST"
done

OUT="media/Divergence_Theorem_${QUALITY}.mp4"
mkdir -p media
ffmpeg -y -f concat -safe 0 -i "$LIST" -c copy -movflags +faststart "$OUT"
echo
echo "Combined lecture: ${OUT}"
if command -v ffprobe >/dev/null 2>&1; then
    printf "Duration: "
    ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$OUT"
fi
