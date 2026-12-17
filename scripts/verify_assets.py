#!/usr/bin/env python3
"""Check asset records.

The default command checks manifest metadata. It does not hash file bytes.
Pass --content-dir to hash files in a local directory and compare them with the manifest.
"""

import argparse
import base64
import hashlib
import json
import sys
from pathlib import Path

RELEASE = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = RELEASE / "manifests" / "assets.json"
TOKENIZER_IMAGE_PATH = "/opt/positronic/openpi-data/big_vision/paligemma_tokenizer.model"
CRC32C_POLY = 0x82F63B78


def fail(message: str, code: int) -> None:
    print(message, file=sys.stderr)
    raise SystemExit(code)


def crc32c(data: bytes) -> int:
    crc = 0xFFFFFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            if crc & 1:
                crc = (crc >> 1) ^ CRC32C_POLY
            else:
                crc >>= 1
    return crc ^ 0xFFFFFFFF


def check_metadata(record: dict) -> list[str]:
    objects = record["objects"]
    if len(objects) != record["checkpoint_objects"]:
        fail("Object count does not match checkpoint_objects.", 2)
    missing_sha = []
    for item in objects:
        name = item["name"]
        if not name.startswith("pi05_droid_jointpos/"):
            fail(f"Unexpected object name: {name}", 2)
        md5 = base64.b64decode(item["md5_base64"], validate=True)
        crc = base64.b64decode(item["crc32c_base64"], validate=True)
        if len(md5) != 16 or len(crc) != 4:
            fail(f"Bad checksum length for {name}.", 2)
        if "sha256" not in item:
            missing_sha.append(name)
    for key in ("tokenizer_sha256", "norm_stats_sha256"):
        value = record[key]
        if len(value) != 64 or any(char not in "0123456789abcdef" for char in value):
            fail(f"{key} is not 64 hex characters.", 2)
    return missing_sha


def check_contents(record: dict, content_dir: Path) -> None:
    if not content_dir.is_dir():
        fail(f"Content directory is missing: {content_dir}", 2)
    for item in record["objects"]:
        path = content_dir / item["name"]
        if not path.is_file():
            fail(f"Missing file: {item['name']}", 2)
        data = path.read_bytes()
        if len(data) != item["bytes"]:
            fail(f"Size mismatch: {item['name']}", 2)
        md5 = base64.b64encode(hashlib.md5(data).digest()).decode()
        crc = base64.b64encode(crc32c(data).to_bytes(4, "big")).decode()
        if md5 != item["md5_base64"] or crc != item["crc32c_base64"]:
            fail(f"Checksum mismatch: {item['name']}", 2)
        if "sha256" in item:
            digest = hashlib.sha256(data).hexdigest()
            if digest != item["sha256"]:
                fail(f"sha256 mismatch: {item['name']}", 2)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--content-dir", type=Path)
    parser.add_argument("--require-sha256", action="store_true")
    args = parser.parse_args()
    if not args.manifest.is_file():
        fail(f"Missing manifest: {args.manifest}", 2)
    record = json.loads(args.manifest.read_text())
    missing_sha = check_metadata(record)
    print(f"Manifest metadata check: {len(record['objects'])} records.")
    print(f"Tokenizer path named by the recipe: {TOKENIZER_IMAGE_PATH}.")
    print("Parameter records have md5 and crc32c. They do not have sha256.")
    if args.content_dir is None:
        print("File bytes were not hashed. Pass --content-dir to check a local directory.")
    else:
        check_contents(record, args.content_dir)
        print(f"File content check passed for {args.content_dir}.")
    if args.require_sha256 and missing_sha:
        fail(f"{len(missing_sha)} objects have no sha256.", 1)


if __name__ == "__main__":
    main()
