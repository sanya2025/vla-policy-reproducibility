#!/usr/bin/env bash
# Run the platform image test against a local image. The platform script pulls first.
# This copy skips that pull, so the test can run before a registry push.
set -euo pipefail

root=$(cd "$(dirname "$0")/../.." && pwd)
image="${1:?usage: $0 <local-image>}"
scored=sha256:3102f94e34914f1477689ad12d72fe727690733edd5f8c6885d48f81fda5c3e8

case "$image" in
  *"${scored}"*)
    echo "This test refuses the scored organizer image ${scored}." >&2
    exit 1
    ;;
esac

if [ "$(uname -s)" != Linux ] || [ "$(uname -m)" != x86_64 ]; then
  echo "Run this test with Docker on Linux amd64." >&2
  exit 1
fi

tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
sed 's/--pull=always //' "${root}/docker/test_policy_image.sh" >"$tmp"
exec bash "$tmp" --gpu "$image"
