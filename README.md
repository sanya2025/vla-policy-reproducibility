# Same Weights, Different Scores

An empirical study of a π0.5-DROID policy on the Nebius × Positronic benchmark. The report is `docs/WRITEUP.md`.

The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).

## Findings

Two evaluations of the same policy image differed by only three binary successes, yet 43 of 210 tasks changed outcome. This repository examines evaluation variability, action-execution horizon, household failure modes, and the provenance of a scored source build. Read the complete report in [`docs/WRITEUP.md`](docs/WRITEUP.md).

This repository contains the submitted recipe for the policy image that scored on `competition.sim_stage_2_v5`. A new build follows that recipe. It is not guaranteed to match the scored digest or the scored behaviour. Read `LIMITATIONS.md`.

The submitted image is:

`docker.io/sanya2025/pi05-droid-e17@sha256:0a961dba3054a8280934c70e541502441598ac1cf3c5ae11109610be1e181b4b`

| Item | Value |
| --- | --- |
| Submission | `4a70bf933c0392ad` |
| Episodes | 210/210 |
| Platform Total | 0.3372698417731694 |
| Combined rank | 40 at 2026-12-14T20:10:22Z |
| Source commit | `6dd1b5b50f51fd304596469072c096f5fe87f178` |
| OpenPI commit in the base | `00f1f4e6f26ce041972864b505e5dd2dafc19246` |
| Runtime base | `positro/openpi-base@sha256:ee99a0fe40c91570e87cd3e0b00321be7d480d470a49469fb8e6687deeacbb29` |
| Server command | `droid_jointpos` |
| Policy query | empty |
| Eval | `competition.sim_stage_2_v5` |

The Positronic source is already public at that commit. This repository adds the pinned recipe, the checksums, and the method note. It does not copy the Positronic tree.

## Build

Read `docs/BUILD.md`. On Linux amd64, with Docker:

```bash
bash scripts/fetch_and_build.sh --run
```

The command loads `pi05-droid-e17:local`. It does not push.

A machine without Linux amd64 can print the build command:

```bash
bash scripts/fetch_and_build.sh
```

## Check the recipe

```bash
bash scripts/check_recipe.sh
```

This check does not build an image.

## Offline test

After a build, on the same Linux amd64 host, with one GPU:

```bash
bash build/positronic/experiments/e17_policy_image/validate_offline.sh pi05-droid-e17:local
```

Read `docs/EVALUATION.md` before any competition command.

## Layout

| Path | Role |
| --- | --- |
| `recipe/Dockerfile` | Submitted recipe. sha256 `9c2729b52f2715cdcfeb8bbcbb156290e7dc2f021ecbaf9e65c0fe404dac4eba` |
| `recipe/build.sh` | Submitted build command |
| `recipe/validate_offline.sh` | Offline GPU check |
| `recipe/probe_session.py` | One local session on a zero observation |
| `scripts/fetch_and_build.sh` | Fetch the pinned commit, then run `build.sh` |
| `manifests/` | Source, asset, and registry records |
| `docs/WRITEUP.md` | Scientific report |
| `docs/METHOD.md` | What the image serves |
| `LIMITATIONS.md` | What a rebuild does not prove |

## Licence

The recipe and these documents are Apache-2.0. See `LICENSE`.

The checkpoint and the tokenizer have separate terms. See `THIRD_PARTY_NOTICES.md` and `NOTICE`.

This repository does not contain model weights or the tokenizer file. The build downloads both. See `docs/BUILD.md`.

## Artifacts

Aggregate tables are in `data/`. Figures are in `figures/`. Regenerate the figures with:

```bash
python3 analysis/render_figures.py
```

The script reads the aggregate tables. It does not read episode files.

## Citation

`CITATION.cff` names Sanja Damjanovic.
