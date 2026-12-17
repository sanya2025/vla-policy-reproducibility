#!/usr/bin/env bash
# Check the release files. This script does not build an image.
set -euo pipefail

here=$(cd "$(dirname "$0")" && pwd)
release=$(cd "$here/.." && pwd)
expected=9c2729b52f2715cdcfeb8bbcbb156290e7dc2f021ecbaf9e65c0fe404dac4eba
build_expected=528d682146c34ec19cbcb7987e7f642af409ace6d9b2a51708f95253e9c47e2c
base=ee99a0fe40c91570e87cd3e0b00321be7d480d470a49469fb8e6687deeacbb29
image=0a961dba3054a8280934c70e541502441598ac1cf3c5ae11109610be1e181b4b

hash_file() {
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$1" | awk '{print $1}'
  else
    shasum -a 256 "$1" | awk '{print $1}'
  fi
}

fail() {
  echo "$1" >&2
  exit 1
}

required=(
  LICENSE
  NOTICE
  README.md
  THIRD_PARTY_NOTICES.md
  CITATION.cff
  LIMITATIONS.md
  recipe/Dockerfile
  recipe/build.sh
  recipe/validate_offline.sh
  recipe/probe_session.py
  scripts/fetch_and_build.sh
  manifests/assets.json
  manifests/registry.json
  manifests/registry-manifest.json
  manifests/provenance.public.json
  manifests/source.json
  manifests/dockerfile.sha256
  docs/BUILD.md
  docs/EVALUATION.md
  docs/METHOD.md
  analysis/render_figures.py
  analysis/README.md
  data/stage2_v5_runs.csv
  data/h15_h8_paired_outcomes.csv
  data/repeated_h15_paired_outcomes.csv
  data/household_failure_modes.csv
  data/household_three_run_success.csv
  data/recorded_grade_tests.csv
  data/e17_provenance.csv
  data/computed_statistics.csv
  figures/horizon_comparison.svg
  figures/no_query_variability.svg
  figures/household_failure_phases.svg
  figures/household_reliability.svg
  docs/WRITEUP.md
  figures/simulator_comparison.svg
  figures/build_workflow.svg
  figures/score_dotplot.svg
  figures/task_stability.svg
  figures/paired_outcomes.svg
  data/task_stability.csv
  data/h8_comparisons.csv
  data/holm_families.csv
  data/bootstrap_catalog.csv
  data/simulator_condition.csv
  recipe/annotated/Dockerfile
  recipe/annotated/README.md
  scripts/verify_assets.py
)

for rel in "${required[@]}"; do
  [ -f "$release/$rel" ] || fail "Missing ${rel}."
done

actual=$(hash_file "$release/recipe/Dockerfile")
[ "$actual" = "$expected" ] || fail "Dockerfile sha256 is ${actual}."
build_actual=$(hash_file "$release/recipe/build.sh")
[ "$build_actual" = "$build_expected" ] || fail "build.sh sha256 is ${build_actual}."

grep -q "$base" "$release/recipe/Dockerfile" || fail "Dockerfile omits the pinned base."
grep -q "$base" "$release/recipe/build.sh" || fail "build.sh omits the pinned base."
grep -q "experiments/e17_policy_image/Dockerfile" "$release/recipe/build.sh" || fail "build.sh omits the recipe path."
grep -q "gs://openpi-assets-simeval/pi05_droid_jointpos" "$release/recipe/Dockerfile" || fail "Dockerfile omits the checkpoint URI."
grep -q "$image" "$release/README.md" || fail "README omits the submitted digest."
grep -q "$image" "$release/docs/BUILD.md" || fail "BUILD.md omits the submitted digest."
grep -q "$image" "$release/docs/EVALUATION.md" || fail "EVALUATION.md omits the submitted digest."

scan=(
  "$release/README.md"
  "$release/docs"
  "$release/recipe"
  "$release/manifests"
  "$release/scripts/fetch_and_build.sh"
  "$release/THIRD_PARTY_NOTICES.md"
  "$release/LIMITATIONS.md"
  "$release/NOTICE"
  "$release/CITATION.cff"
  "$release/analysis"
  "$release/data"
  "$release/figures"
)
pattern='<digest>|/Users/|s3://'
if [ -n "${RELEASE_FORBIDDEN_PATTERN:-}" ]; then
  pattern="${pattern}|${RELEASE_FORBIDDEN_PATTERN}"
fi
if grep -R -n -E "$pattern" "${scan[@]}"; then
  fail "A release file has a placeholder, a home path, or a forbidden token."
fi

bash -n "$release/scripts/fetch_and_build.sh"
bash -n "$release/scripts/check_recipe.sh"
bash -n "$release/recipe/build.sh"
bash -n "$release/recipe/validate_offline.sh"

echo "Static recipe check passed."
