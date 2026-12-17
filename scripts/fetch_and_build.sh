#!/usr/bin/env bash
# Fetch the pinned Positronic commit and start the submitted build script.
set -euo pipefail

here=$(cd "$(dirname "$0")" && pwd)
release=$(cd "$here/.." && pwd)
work=${E18_CHECKOUT:-"$release/build/positronic"}
commit=6dd1b5b50f51fd304596469072c096f5fe87f178
url=https://github.com/Positronic-Robotics/positronic.git
expected=9c2729b52f2715cdcfeb8bbcbb156290e7dc2f021ecbaf9e65c0fe404dac4eba

hash_file() {
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$1" | awk '{print $1}'
  else
    shasum -a 256 "$1" | awk '{print $1}'
  fi
}

actual=$(hash_file "$release/recipe/Dockerfile")
if [ "$actual" != "$expected" ]; then
  echo "Dockerfile sha256 is ${actual}." >&2
  echo "The submitted recipe sha256 is ${expected}." >&2
  exit 1
fi

mkdir -p "$(dirname "$work")"
if [ ! -d "$work/.git" ]; then
  git init "$work"
  git -C "$work" remote add origin "$url"
fi
git -C "$work" fetch --depth 1 origin "$commit"
git -C "$work" checkout --detach FETCH_HEAD

head=$(git -C "$work" rev-parse HEAD)
if [ "$head" != "$commit" ]; then
  echo "Checkout is ${head}." >&2
  exit 1
fi

overlay="$work/experiments/e17_policy_image"
mkdir -p "$overlay"
cp "$release/recipe/Dockerfile" "$overlay/Dockerfile"
cp "$release/recipe/build.sh" "$overlay/build.sh"
cp "$release/recipe/validate_offline.sh" "$overlay/validate_offline.sh"
cp "$release/recipe/probe_session.py" "$overlay/probe_session.py"
chmod +x "$overlay/build.sh" "$overlay/validate_offline.sh"

copied=$(hash_file "$overlay/Dockerfile")
if [ "$copied" != "$expected" ]; then
  echo "Copied Dockerfile sha256 is ${copied}." >&2
  exit 1
fi

exec bash "$overlay/build.sh" "$@"
