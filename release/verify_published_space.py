#!/usr/bin/env python3
"""Verify the exact published Space revision against the local release."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPO_ID = "DineshAI/32NvV5zixD"
BASELINE = ROOT / ".campaign" / "baseline" / "judged"


def read_allowlist() -> list[tuple[Path, str]]:
    pairs = []
    path = ROOT / "release" / "hf_upload_allowlist.txt"
    for line in path.read_text(encoding="utf-8").splitlines():
        local, remote = line.split("\t")
        pairs.append((ROOT / local, remote))
    return pairs


def slugs(node: dict) -> set[str]:
    result = {node["slug"]}
    for child in node.get("children", []):
        result |= slugs(child)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()

    from huggingface_hub import HfApi, get_token, hf_hub_download

    token = get_token()
    if not token:
        raise SystemExit("no cached Hugging Face token")
    api = HfApi()
    head = api.repo_info(REPO_ID, repo_type="space", token=token).sha
    if head != args.revision:
        raise SystemExit(f"Space HEAD changed: expected {args.revision}, found {head}")

    remote_files = set(
        api.list_repo_files(
            REPO_ID,
            repo_type="space",
            revision=args.revision,
            token=token,
        )
    )
    baseline_files = {
        path.relative_to(BASELINE).as_posix()
        for path in BASELINE.rglob("*")
        if path.is_file() and ".cache" not in path.relative_to(BASELINE).parts
    }
    missing = sorted(baseline_files - remote_files)
    if missing:
        raise SystemExit(f"published revision removed baseline paths: {missing}")

    cache_dir = ROOT / ".campaign" / "published" / args.revision
    verified = []
    for local, remote in read_allowlist():
        downloaded = Path(
            hf_hub_download(
                REPO_ID,
                remote,
                repo_type="space",
                revision=args.revision,
                local_dir=cache_dir,
                token=token,
            )
        )
        if downloaded.read_bytes() != local.read_bytes():
            raise SystemExit(f"published byte mismatch: {remote}")
        verified.append(remote)

    old_logbook = json.loads((BASELINE / "logbook.json").read_text(encoding="utf-8"))
    new_logbook = json.loads((cache_dir / "logbook.json").read_text(encoding="utf-8"))
    old_slugs = slugs(old_logbook["root"])
    new_slugs = slugs(new_logbook["root"])
    if not old_slugs <= new_slugs:
        raise SystemExit("published page tree removed judged routes")

    result = {
        "baseline_files_preserved": len(baseline_files),
        "baseline_routes_preserved": len(old_slugs),
        "byte_identical_uploads": len(verified),
        "head": head,
        "passed": True,
        "published_files": len(remote_files),
    }
    print("PUBLISHED_SPACE_VERIFIED " + json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
