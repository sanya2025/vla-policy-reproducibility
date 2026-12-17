#!/usr/bin/env bash
# Build the E17 image on Linux amd64. Without --run, print the command and stop.
set -euo pipefail

root=$(cd "$(dirname "$0")/../.." && pwd)
image=pi05-droid-e17:local
base=positro/openpi-base@sha256:ee99a0fe40c91570e87cd3e0b00321be7d480d470a49469fb8e6687deeacbb29

cmd=(
  docker buildx build
  --platform linux/amd64
  --provenance=false
  --sbom=false
  --build-arg "BASE_IMAGE=${base}"
  -f "${root}/experiments/e17_policy_image/Dockerfile"
  -t "${image}"
  --load
  "${root}"
)

if [ "${1:-}" != --run ]; then
  printf '%q ' "${cmd[@]}"
  printf '\n'
  echo "Pass --run on a Linux amd64 Docker engine."
  exit 0
fi

if [ "$(uname -s)" != Linux ] || [ "$(uname -m)" != x86_64 ]; then
  echo "This build needs Linux on amd64." >&2
  exit 1
fi

arch=$(docker version -f '{{.Server.Arch}}')
if [ "$arch" != amd64 ]; then
  echo "Docker server arch is ${arch}. The build needs amd64." >&2
  exit 1
fi

exec "${cmd[@]}"
