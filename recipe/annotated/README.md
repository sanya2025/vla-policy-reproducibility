# Annotated recipe copy

`Dockerfile` in this directory is a notice copy. It is not the file the build uses.

`../Dockerfile` is the submitted file. Its sha256 is `9c2729b52f2715cdcfeb8bbcbb156290e7dc2f021ecbaf9e65c0fe404dac4eba`. `scripts/fetch_and_build.sh` copies that file.

The submitted file and `docker/Dockerfile.serve-pi05-droid` at commit `6dd1b5b50f51fd304596469072c096f5fe87f178` differ by one line. The upstream line is `ARG BASE_IMAGE=positro/openpi-base:latest`. The submitted line pins `positro/openpi-base@sha256:ee99a0fe40c91570e87cd3e0b00321be7d480d470a49469fb8e6687deeacbb29`.

The submitted `build.sh` is a new file. It is not a modified upstream file. Its bytes stay as submitted. Its sha256 is `528d682146c34ec19cbcb7987e7f642af409ace6d9b2a51708f95253e9c47e2c`.

A separate notice file does not, by itself, meet the Apache-2.0 rule that a modified file carry a change notice. The notice is in `recipe/annotated/Dockerfile`.
