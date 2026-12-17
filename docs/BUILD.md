# Build

The host is Linux on amd64. The Docker server architecture is amd64.

The script fetches Positronic commit `6dd1b5b50f51fd304596469072c096f5fe87f178` from `https://github.com/Positronic-Robotics/positronic`. It copies the recipe into `experiments/e17_policy_image/`. It then runs the submitted `build.sh`.

```bash
bash scripts/fetch_and_build.sh --run
```

The loaded tag is `pi05-droid-e17:local`.

The build context is the checkout root. The Dockerfile path inside that checkout is `experiments/e17_policy_image/Dockerfile`. Leave that path. A different context copies a different tree into the image.

The recipe pins these images:

- `positro/openpi-base@sha256:ee99a0fe40c91570e87cd3e0b00321be7d480d470a49469fb8e6687deeacbb29`
- `google/cloud-sdk:slim@sha256:c70885ba9f0450ea9987b1c5dc1ab80acc768bac2fe783962dc98a64ea74c806`

The checkpoint URI is `gs://openpi-assets-simeval/pi05_droid_jointpos`.

The tokenizer URL is `https://data.phail.ai/assets/paligemma_tokenizer.model`.

The build needs network access until the image is loaded. The finished image sets `UV_OFFLINE=1`, `HF_HUB_OFFLINE=1`, and `TRANSFORMERS_OFFLINE=1`.

## Offline test

```bash
bash build/positronic/experiments/e17_policy_image/validate_offline.sh pi05-droid-e17:local
```

The test passes when keepalive returns HTTP 200. Run it with one GPU.

Set `E18_CHECKOUT` when the checkout is not `build/positronic`.

## The scored image

The scored image is already public:

`docker.io/sanya2025/pi05-droid-e17@sha256:0a961dba3054a8280934c70e541502441598ac1cf3c5ae11109610be1e181b4b`

A new local build gets a new image id. Read `LIMITATIONS.md` before you treat that id as the scored digest.

Do not push a tag over that digest.

## Authoritative command

On Linux amd64, with Docker:

```bash
bash scripts/fetch_and_build.sh --run
```

Without `--run`, the script fetches the commit, checks the recipe hashes, prints the `docker buildx` command, and stops. A run of that path on 15 December 2026 checked out `6dd1b5b50f51fd304596469072c096f5fe87f178`, matched both recipe hashes, and did not start Docker.

The submitted build resolved `docker/dockerfile:1.7` to `sha256:a57df69d0ea827fb7266491f2813635de6f17269be881f696fbfdf2d83dda33e`. The Dockerfile still names the tag. A later resolution can differ.

`apt-get` does not pin `libnss-myhostname` or `ca-certificates`. The checkpoint URI is mutable object storage. `python3 scripts/verify_assets.py` checks manifest metadata. It was run. It does not hash file bytes. `--content-dir` hashes a local directory and was tested on synthetic fixtures only. `--require-sha256` exits 1 because parameter objects have no sha256. The checkpoint and the image were not hashed.

The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).
