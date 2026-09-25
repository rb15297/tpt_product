#!/usr/bin/env bash
# Remux celebration/final unlock videos, rebuild the Google Site pack, optionally
# deploy to GitHub Pages (rb15297/<slug>/).
#
# Manual end-of-build step for google_site products — not part of the default
# build chain. Run after source videos are in assets/generated/accepted/.
#
# Usage:
#   ~/tpt_product/scripts/update_site_videos.sh [--deploy] [PRODUCT_ROOT]
#   cd ~/tpt_productN && ~/tpt_product/scripts/update_site_videos.sh --deploy
#
# Source video names accepted (first match wins per role):
#   celebration: celebration-video.mp4 | ceebration-video.mp4 | celebration.mp4
#   final:       final-video.mp4 | final-ideo.mp4 | final.mp4
#
# Outputs remuxed files at:
#   assets/generated/accepted/celebration.mp4
#   assets/generated/accepted/final.mp4
#
# Exit non-zero if either video is missing, delivery_format is not google_site,
# google_site_url is unset/TODO, or deploy verification fails.

set -euo pipefail

DEPLOY=0
PRODUCT_ROOT=""

usage() {
  sed -n '2,22p' "$0" | sed 's/^# \?//'
  exit "${1:-0}"
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --deploy) DEPLOY=1; shift ;;
    -h|--help) usage 0 ;;
    -*)
      echo "Unknown option: $1" >&2
      usage 1
      ;;
    *)
      PRODUCT_ROOT="$1"
      shift
      ;;
  esac
done

PRODUCT_ROOT="$(cd "${PRODUCT_ROOT:-.}" && pwd)"
ACCEPTED="$PRODUCT_ROOT/assets/generated/accepted"
SPEC="$PRODUCT_ROOT/product_spec.yaml"

if [[ ! -f "$SPEC" ]]; then
  echo "ERROR: no product_spec.yaml in $PRODUCT_ROOT" >&2
  exit 1
fi

python3 - "$SPEC" <<'PY'
import sys
from pathlib import Path
try:
    import yaml
except ImportError:
    print("ERROR: PyYAML required (pip install PyYAML)", file=sys.stderr)
    sys.exit(1)
spec = yaml.safe_load(Path(sys.argv[1]).read_text(encoding="utf-8")) or {}
fmt = (spec.get("delivery_format") or "pptx").strip()
if fmt != "google_site":
    print(f"ERROR: delivery_format is {fmt!r}; expected google_site", file=sys.stderr)
    sys.exit(1)
url = (spec.get("google_site_url") or "").strip()
if not url or url.startswith("TODO"):
    print("ERROR: google_site_url missing or still TODO in product_spec.yaml", file=sys.stderr)
    sys.exit(1)
print(url)
PY
SITE_URL="$(python3 - "$SPEC" <<'PY'
import sys
from pathlib import Path
import yaml
spec = yaml.safe_load(Path(sys.argv[1]).read_text(encoding="utf-8")) or {}
print((spec.get("google_site_url") or "").strip().rstrip("/"))
PY
)"
# strip trailing slash for join; slug = last path segment
SLUG="${SITE_URL##*/}"
if [[ -z "$SLUG" || "$SLUG" == "rb15297.github.io" ]]; then
  echo "ERROR: could not parse Pages slug from google_site_url=$SITE_URL" >&2
  exit 1
fi

SITE_DIR="$(python3 - "$SPEC" <<'PY'
import sys
from pathlib import Path
import yaml
spec = yaml.safe_load(Path(sys.argv[1]).read_text(encoding="utf-8")) or {}
out = spec.get("output_files") or {}
print((out.get("site_dir") or "escape_room_site").strip())
PY
)"

pick_source() {
  local role="$1"
  shift
  local candidate
  for candidate in "$@"; do
    if [[ -f "$ACCEPTED/$candidate" ]]; then
      echo "$ACCEPTED/$candidate"
      return 0
    fi
  done
  echo "ERROR: missing $role video in $ACCEPTED/" >&2
  echo "  looked for: $*" >&2
  return 1
}

CELE_SRC="$(pick_source celebration celebration-video.mp4 ceebration-video.mp4 celebration.mp4)"
FINAL_SRC="$(pick_source final final-video.mp4 final-ideo.mp4 final.mp4)"

# Prefer system ffmpeg; fall back to imageio_ffmpeg venv used in prior deploys.
resolve_ffmpeg() {
  if command -v ffmpeg >/dev/null 2>&1; then
    command -v ffmpeg
    return 0
  fi
  if [[ -x /tmp/ffmpeg-venv/bin/python ]]; then
    /tmp/ffmpeg-venv/bin/python -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"
    return 0
  fi
  echo "ERROR: ffmpeg not found. Install ffmpeg or: python3 -m venv /tmp/ffmpeg-venv && /tmp/ffmpeg-venv/bin/pip install imageio-ffmpeg" >&2
  return 1
}

FFMPEG="$(resolve_ffmpeg)"

remux() {
  local src="$1" dest="$2"
  local tmp
  tmp="$(mktemp --suffix=.mp4)"
  "$FFMPEG" -y -i "$src" -t 6 -an -map 0:v:0 \
    -vf "scale=720:720:force_original_aspect_ratio=decrease,pad=720:720:(ow-iw)/2:(oh-ih)/2,setsar=1" \
    -c:v libx264 -pix_fmt yuv420p -movflags +faststart \
    "$tmp" </dev/null
  mv -f "$tmp" "$dest"
  echo "Remuxed → $dest ($(du -h "$dest" | awk '{print $1}'))"
}

echo "Product: $PRODUCT_ROOT"
echo "Slug:    $SLUG"
echo "Source celebration: $CELE_SRC"
echo "Source final:       $FINAL_SRC"

remux "$CELE_SRC" "$ACCEPTED/celebration.mp4"
remux "$FINAL_SRC" "$ACCEPTED/final.mp4"

# Poster stills: build expects celebration.png / final.png
ensure_png_poster() {
  local stem="$1"
  local png="$ACCEPTED/${stem}.png"
  local jpg="$ACCEPTED/${stem}.jpg"
  if [[ -f "$png" ]]; then
    return 0
  fi
  if [[ -f "$jpg" ]]; then
    python3 - "$jpg" "$png" <<'PY'
from pathlib import Path
import sys
from PIL import Image
src, dest = Path(sys.argv[1]), Path(sys.argv[2])
img = Image.open(src).convert("RGB")
img.save(dest, format="PNG", optimize=True)
print(f"Converted poster {src.name} → {dest.name}")
PY
    return 0
  fi
  echo "WARN: no ${stem}.png (or .jpg) poster — video will ship without poster attribute" >&2
}

ensure_png_poster celebration
ensure_png_poster final

# Ensure build_sites.py wires videos (template ships with support; older products may lack it)
if ! grep -q 'celebration\.mp4' "$PRODUCT_ROOT/build_sites.py" 2>/dev/null; then
  REF=""
  for candidate in \
    "$HOME/tpt_product/build_sites.py" \
    "$HOME/tpt_product25/build_sites.py" \
    "$HOME/tpt_product22/build_sites.py"; do
    if [[ -f "$candidate" ]] && grep -q 'celebration\.mp4' "$candidate"; then
      REF="$candidate"
      break
    fi
  done
  if [[ -z "$REF" ]]; then
    echo "ERROR: build_sites.py lacks video wiring and no reference copy found" >&2
    exit 1
  fi
  cp "$REF" "$PRODUCT_ROOT/build_sites.py"
  echo "Copied video-capable build_sites.py from $REF"
fi

(
  cd "$PRODUCT_ROOT"
  python3 build_sites.py
)

OUT_ASSETS="$PRODUCT_ROOT/output/$SITE_DIR/assets"
for f in celebration.mp4 final.mp4; do
  if [[ ! -f "$OUT_ASSETS/$f" ]]; then
    echo "ERROR: build did not copy $f into $OUT_ASSETS/" >&2
    exit 1
  fi
done
echo "Built site pack → $PRODUCT_ROOT/output/$SITE_DIR"

if [[ "$DEPLOY" -ne 1 ]]; then
  echo "Skip deploy (pass --deploy to push Pages)."
  echo "Preview: $PRODUCT_ROOT/output/$SITE_DIR"
  exit 0
fi

REPO_URL="https://github.com/rb15297/${SLUG}.git"
CLONE_DIR="/tmp/${SLUG}-site-videos-$$"
rm -rf "$CLONE_DIR"
git clone "$REPO_URL" "$CLONE_DIR"
cd "$CLONE_DIR"

AUTHOR_NAME="$(git log -1 --format='%an' 2>/dev/null || echo "")"
AUTHOR_EMAIL="$(git log -1 --format='%ae' 2>/dev/null || echo "")"
if [[ -z "$AUTHOR_NAME" || -z "$AUTHOR_EMAIL" ]]; then
  echo "ERROR: could not read prior commit author from $REPO_URL" >&2
  exit 1
fi

find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp -a "$PRODUCT_ROOT/output/$SITE_DIR/." .
touch .nojekyll
git add -A
if git diff --cached --quiet; then
  echo "No site changes to commit (already up to date)."
else
  GIT_AUTHOR_NAME="$AUTHOR_NAME" GIT_AUTHOR_EMAIL="$AUTHOR_EMAIL" \
  GIT_COMMITTER_NAME="$AUTHOR_NAME" GIT_COMMITTER_EMAIL="$AUTHOR_EMAIL" \
    git commit -m "Add celebration and final unlock videos."
  git push origin HEAD
fi

EXPECTED="$(stat -c%s "$OUT_ASSETS/celebration.mp4")"
LIVE_CELE="${SITE_URL}/assets/celebration.mp4"
LIVE_FINAL="${SITE_URL}/assets/final.mp4"
ok=0
for i in $(seq 1 24); do
  code="$(curl -s -o /dev/null -w "%{http_code}" "$LIVE_CELE")"
  size="$(curl -s -o /dev/null -w "%{size_download}" "$LIVE_CELE")"
  echo "poll $i: $code size=$size expected=$EXPECTED"
  if [[ "$code" == "200" && "$size" == "$EXPECTED" ]]; then
    ok=1
    break
  fi
  sleep 5
done

if [[ "$ok" -ne 1 ]]; then
  echo "ERROR: Pages did not serve celebration.mp4 at expected size within timeout" >&2
  exit 1
fi

curl -sI "$LIVE_CELE" | head -8
curl -sI "$LIVE_FINAL" | head -8
echo "LIVE: ${SITE_URL}/"
rm -rf "$CLONE_DIR"
