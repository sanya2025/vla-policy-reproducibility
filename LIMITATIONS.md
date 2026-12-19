# Limitations

## The rebuild

The recipe file matches the submitted build. Its sha256 is `9c2729b52f2715cdcfeb8bbcbb156290e7dc2f021ecbaf9e65c0fe404dac4eba`.

A new build can still differ in bytes.

- `apt-get` installs `libnss-myhostname` and `ca-certificates` without a package version pin.
- The build log records a context transfer of 153.74MB. The original Docker build context was not saved as a file list.
- Tracked files that pass `.dockerignore` sum to 153684178 bytes across 1107 files. Small untracked files were in the worktree. Their presence in the context is consistent with the size. It is not a saved manifest.
- Inspection of the submitted `/positronic` layer records the files that entered that layer. It does not reconstruct the original build context.
- The public provenance file omits a local path that was in the private record.
- Docker layer timestamps and registry compression can change a digest even when the recipe is the same.

Use the published digest when you need the scored image. Use the recipe when you need the same build procedure.

## Behaviour

Two local samples from the submitted image differed. The maximum absolute joint gap was 0.356. The gripper differed on one step.

A sample from the submitted image also differed from `positro/pi05-droid@sha256:3102f94e34914f1477689ad12d72fe727690733edd5f8c6885d48f81fda5c3e8`. That gap was smaller than the gap between the two samples of the submitted image.

These probes used a zero image. They do not show that two images choose the same actions.

## Scores

The platform Total 0.3372698417731694 is the leaderboard `primary` for submission `4a70bf933c0392ad`.

Three earlier no-query runs of the other image, digest `sha256:3102f94e34914f1477689ad12d72fe727690733edd5f8c6885d48f81fda5c3e8`, have different catalog totals. Read `docs/METHOD.md`.

One official pair is not a standard deviation for a future run.

The household behaviour notes belong to submission `18d99ba9086d6570`. They do not label the later episodes.

## The submitted image layer

The config digest `sha256:56f22be13eb23375306424e7e72400d76fa532a3656b474b47b2f0a0450904c9` was downloaded and matched.

The layer from `COPY --link . /positronic` is `sha256:0ed29865dcce801d08cc487d87f485d9dd4bc04f1c95b07a1903fc89811b9a89`. The download matched that digest. Against the pinned commit, the layer adds six files under `experiments/e17_policy_image/`. It adds no other untracked experiment tree and no `reports/` tree. This inspection records the contents of that layer. It does not establish complete knowledge of the original build context.

`provenance.json` in that layer contains one absolute local worktree path. The public manifest omits that field. The scan of the layer found no private repository name, no cloud access key, no signed URL, and no infrastructure identifier. Many upstream files contain the words used in tests for tokens and object-store URIs. Those matches are source text, not a credential from this build.

The OpenPI copy layer `sha256:fb8cf5eae3f9de9456affe813c2b9b44d9eb86a78e8f84b93c5ec0509ea1d069` contains `LICENSE_GEMMA.txt`. Later image history does not delete `/openpi` or `/positronic`. A merged root filesystem was not built. The checkpoint layer was not downloaded. Inspection of the downloaded layers does not reproduce the submitted image bytes.

The image README still contains an unreplaced digest placeholder in an example command. This repository does not change the image.

## Scientific limits

Three empty-query runs share the organizer image, and the 1 December run may differ in simulator condition. See `data/simulator_condition.csv`. There is one H8 run and one scored rebuild. Seeds are missing. Camera order is uncontrolled. Tasks in one run can move together. Official episode latency is missing. No clean rebuild from this directory has been executed. Behavioral equivalence between the E17 source-built image and the organizer-provided image was not established. Checkpoint sha256 coverage is incomplete. The prospective repeat protocol was not run. Recovery collection and active perception were not finished.

A paired probability is a description of one table. It is not a general causal effect of horizon. The sample standard deviation of three totals is not a noise floor.

## What this repository leaves out

The repository has no checkpoint bytes, no tokenizer file, and no episode video.

It has no official `result.json`, no policy log, and no review sheet.

`CITATION.cff` names Sanja Damjanovic.
