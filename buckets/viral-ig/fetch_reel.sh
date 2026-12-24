#!/usr/bin/env bash
# Download one Instagram Reel for Bucket 8 (Viral IG Story Breakdown) and make it
# small enough to attach to video analysis.
#
# Usage: ./fetch_reel.sh <REEL_URL> [OUT_DIR]
#   OUT_DIR defaults to /tmp/viral-ig-reel-XXXXXX (a fresh temp dir).
#
# Output (stdout): one JSON object
#   {"final_path": "...", "size_bytes": N, "compressed": true|false, "out_dir": "..."}
# Attach final_path to watchVideo, then delete out_dir when done.
#
# If the download is larger than 40 MB (41943040 bytes) it is re-encoded to
# 480p with ffmpeg; otherwise it is moved as-is to <OUT_DIR>/reel_ready.mp4.
set -euo pipefail

MAX_BYTES=41943040
YTDLP_PREFERRED="/home/box/.local/bin/yt-dlp"

usage() {
  cat <<'EOF'
Usage: fetch_reel.sh <REEL_URL> [OUT_DIR]
       fetch_reel.sh --help

Downloads an Instagram Reel with yt-dlp, compresses it to 480p with ffmpeg if
it is larger than 40 MB, and prints JSON:
  {"final_path": "<OUT_DIR>/reel_ready.mp4", "size_bytes": N,
   "compressed": true|false, "out_dir": "<OUT_DIR>"}

OUT_DIR defaults to a new /tmp/viral-ig-reel-XXXXXX directory.
Delete out_dir after the video has been analyzed.
EOF
}

die() {
  echo "fetch_reel.sh: $*" >&2
  exit 1
}

case "${1:-}" in
  -h|--help) usage; exit 0 ;;
  "") usage >&2; exit 2 ;;
esac

REEL_URL="$1"
case "$REEL_URL" in
  http://*|https://*) ;;
  *) die "expected a full Reel URL, got: $REEL_URL" ;;
esac

if [[ $# -ge 2 && -n "${2:-}" ]]; then
  OUT_DIR="$2"
  mkdir -p "$OUT_DIR"
else
  OUT_DIR="$(mktemp -d /tmp/viral-ig-reel-XXXXXX)"
fi
OUT_DIR="$(cd "$OUT_DIR" && pwd)"

if [[ -x "$YTDLP_PREFERRED" ]]; then
  YTDLP="$YTDLP_PREFERRED"
elif command -v yt-dlp >/dev/null 2>&1; then
  YTDLP="$(command -v yt-dlp)"
else
  die "yt-dlp not found (looked at $YTDLP_PREFERRED and PATH)"
fi
command -v ffmpeg >/dev/null 2>&1 || die "ffmpeg not found on PATH"

RAW="$OUT_DIR/reel_raw.mp4"
READY="$OUT_DIR/reel_ready.mp4"
rm -f "$RAW" "$READY"

"$YTDLP" --no-progress --no-playlist \
  -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/bv*+ba/b" \
  --merge-output-format mp4 \
  -o "$RAW" \
  "$REEL_URL" >&2 || die "yt-dlp failed to download $REEL_URL"

if [[ ! -s "$RAW" ]]; then
  # Rare: yt-dlp wrote a different container/extension. Take the newest file it left.
  OTHER="$(find "$OUT_DIR" -maxdepth 1 -type f -name 'reel_raw.*' ! -name '*.part' | head -n 1 || true)"
  [[ -n "$OTHER" ]] || die "download finished but $RAW was not created"
  mv -f "$OTHER" "$RAW"
fi

size_of() { wc -c < "$1" | tr -d ' '; }

RAW_SIZE="$(size_of "$RAW")"
COMPRESSED=false
if (( RAW_SIZE > MAX_BYTES )); then
  ffmpeg -nostdin -loglevel error -y -i "$RAW" \
    -vf "scale=-2:480" -c:v libx264 -crf 28 -preset veryfast \
    -c:a aac -b:a 96k "$READY" >&2 || die "ffmpeg compression failed"
  rm -f "$RAW"
  COMPRESSED=true
else
  mv -f "$RAW" "$READY"
fi

[[ -s "$READY" ]] || die "no output video produced"
FINAL_SIZE="$(size_of "$READY")"

json_escape() { printf '%s' "$1" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g'; }

printf '{"final_path": "%s", "size_bytes": %s, "compressed": %s, "out_dir": "%s"}\n' \
  "$(json_escape "$READY")" "$FINAL_SIZE" "$COMPRESSED" "$(json_escape "$OUT_DIR")"
