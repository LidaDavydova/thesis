#!/usr/bin/env bash
# Assemble the replication tarball. Run from the repository root.
# Excludes participant data, databases and secrets; see replication/README.md.
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"
NAME="replication-$(git describe --always --dirty)"
OUT="replication/${NAME}.tar.gz"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT

INCLUDES=(
  pilot/README.md
  pilot/docs
  pilot/app
  pilot/analysis
  pilot/benchmark
  pilot/tests
  replication/README.md
  replication/package.sh
)

PKG="$STAGE/$NAME"
mkdir -p "$PKG"
for path in "${INCLUDES[@]}"; do
  [ -e "$path" ] || { echo "missing include: $path" >&2; exit 1; }
  mkdir -p "$PKG/$(dirname "$path")"
  cp -a "$path" "$PKG/$path"
done

# Hard exclusions: never ship participant data, databases, caches, secrets.
find "$PKG" \
  \( -path '*/pilot/data*' -o -name '*.db' -o -name '*.sqlite*' \
     -o -name '__pycache__' -o -name '*.env*' -o -name '.venv' \) \
  -prune -exec rm -rf {} +

# Annotator state ships only under role ids; stage renames, drop passes.
ANN="$PKG/pilot/benchmark/mbpp/annotations"
if [ -d "$ANN" ]; then
  rm -rf "$ANN/archive"
  for pair in "annotation_r1.json:annotator_1.json" \
              "annotation_r2.json:annotator_2.json"; do
    src="${pair%%:*}"; dst="${pair##*:}"
    [ -e "$ANN/$src" ] && mv "$ANN/$src" "$ANN/$dst"
  done
fi
if [ -d "$ANN" ] \
   && ls "$ANN" | grep -vqE '^(annotator_[12]|[0-9].*)\.json$'; then
  echo "annotator state file names are not role ids; anonymise before packaging" >&2
  ls "$PKG/pilot/benchmark/mbpp/annotations" >&2
  exit 1
fi

( cd "$PKG" && find . -type f ! -name MANIFEST.sha256 -print0 \
    | LC_ALL=C sort -z | xargs -0 sha256sum ) > "$PKG/MANIFEST.sha256"
tar -C "$STAGE" -czf "$OUT" "$NAME"
sha256sum "$OUT"

echo "packed $OUT"
echo "files: $(wc -l < "$PKG/MANIFEST.sha256")"
