# Third-party notices

This file names the works the build uses. It does not relicense them. The image is not an OSI-licensed whole.

Four groups stay separate:

1. Analysis and documents in this repository, under Apache-2.0.
2. The Positronic source at the pinned commit, under Apache-2.0, and the one-line change to the upstream Dockerfile. See `recipe/annotated/Dockerfile`.
3. The checkpoint and the tokenizer. Their redistribution right is unresolved. A public URL is not a licence grant.
4. Runtime dependencies in the base image, including the OpenPI tree and Gemma terms.

## Positronic source

Repository: `https://github.com/Positronic-Robotics/positronic`

Commit: `6dd1b5b50f51fd304596469072c096f5fe87f178`

The licence at that commit is Apache-2.0. The file `docs/NOTICE` at that commit names Positronic Robotics Inc. and copyright 2025.

The fetch script checks out that commit. It does not modify the Positronic files except by adding `experiments/e17_policy_image/`.

## OpenPI source

Repository: `https://github.com/Positronic-Robotics/openpi`

Commit: `00f1f4e6f26ce041972864b505e5dd2dafc19246`

The licence at that commit is Apache-2.0. The same commit contains `LICENSE_GEMMA.txt`.

The runtime base image contains this tree. This repository does not vendor it.

## Runtime base image

`docker.io/positro/openpi-base@sha256:ee99a0fe40c91570e87cd3e0b00321be7d480d470a49469fb8e6687deeacbb29`

The image is public. A full package list of its system packages and Python packages is not in this repository.

## Asset-stage image

`docker.io/google/cloud-sdk:slim@sha256:c70885ba9f0450ea9987b1c5dc1ab80acc768bac2fe783962dc98a64ea74c806`

The submitted image uses this image only to download the checkpoint. The served image does not keep the cloud SDK.

## Checkpoint

URI: `gs://openpi-assets-simeval/pi05_droid_jointpos`

The OpenPI config `pi05_droid_jointpos` names this URI. The build downloads it. `manifests/assets.json` records 26 objects, 12435136033 bytes, and the checksums from that listing.

`norm_stats.json` sha256: `57ce9956f9e07d65f8a8205aabec72d436a2c8927f53edb40c7a77b14a5a90c7`

This repository does not contain the checkpoint. A public download does not, by itself, grant a second redistribution. The Gemma terms may apply because the OpenPI pin ships `LICENSE_GEMMA.txt` for π models. That application to this simeval object is not a separate written grant in this repository.

## Tokenizer

URL used by the recipe: `https://data.phail.ai/assets/paligemma_tokenizer.model`

sha256: `8986bb4f423f07f8c7f70d0dbe3526fb2316056c17bae71b1ea975e77a168fc6`

Size: 4264023 bytes

The OpenPI pin loads `gs://big_vision/paligemma_tokenizer.model`. The recipe uses the URL above. The checksum was measured inside the submitted image. This repository does not contain the file. A separate tokenizer licence file was not in the OpenPI pin under that name.

## Gemma notice

Gemma is provided under and subject to the Gemma Terms of Use found at https://ai.google.dev/gemma/terms

The use restrictions are the Gemma Prohibited Use Policy at https://ai.google.dev/gemma/prohibited_use_policy

`LICENSE_GEMMA.txt` in the OpenPI pin is the copy of those terms at that commit.

## Submitted image

`docker.io/sanya2025/pi05-droid-e17@sha256:0a961dba3054a8280934c70e541502441598ac1cf3c5ae11109610be1e181b4b`

The image is already public. It contains the checkpoint and the tokenizer. This repository does not rebuild it during review, and it does not change that image.
