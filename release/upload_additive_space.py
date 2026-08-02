#!/usr/bin/env python3
"""Publish the exact UTF-8 allowlist to the existing paper Space."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parents[1]
REPO_ID = "DineshAI/32NvV5zixD"
TEXT_SUFFIXES = {".html", ".json", ".md", ".py", ".sha256", ".txt"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_allowlist(path: Path) -> list[tuple[Path, str]]:
    pairs = []
    for line in path.read_text(encoding="utf-8").splitlines():
        local, remote = line.split("\t")
        parsed = PurePosixPath(remote)
        if parsed.is_absolute() or ".." in parsed.parts:
            raise SystemExit(f"unsafe remote path: {remote}")
        pairs.append((ROOT / local, remote))
    remotes = [remote for _, remote in pairs]
    if len(remotes) != len(set(remotes)):
        raise SystemExit("duplicate remote path")
    return pairs


def read_manifest(path: Path) -> dict[str, str]:
    result = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        digest, remote = line.split(maxsplit=1)
        result[remote.strip()] = digest
    return result


def gate(pairs: list[tuple[Path, str]], manifest: dict[str, str]) -> None:
    remotes = {remote for _, remote in pairs}
    if remotes != set(manifest):
        raise SystemExit("manifest and allowlist path sets differ")
    for local, remote in pairs:
        if not local.is_file() or sha256(local) != manifest[remote]:
            raise SystemExit(f"hash mismatch: {local} -> {remote}")
        if local.suffix.lower() not in TEXT_SUFFIXES:
            raise SystemExit(f"non-text suffix: {local}")
        try:
            text = local.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            raise SystemExit(f"non-UTF-8 path: {local}") from exc
        if local.suffix.lower() == ".json":
            json.loads(text)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--expected-head", required=True)
    parser.add_argument("--message", required=True)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    pairs = read_allowlist(ROOT / "release" / "hf_upload_allowlist.txt")
    manifest = read_manifest(ROOT / "release" / "hf_upload_manifest.sha256")
    gate(pairs, manifest)
    print(f"release gates passed: {len(pairs)} exact UTF-8 text paths")
    if args.dry_run:
        return

    os.environ["HF_HUB_DISABLE_XET"] = "1"
    from huggingface_hub import CommitOperationAdd, HfApi, get_token

    token = get_token()
    if not token:
        raise SystemExit("no cached Hugging Face token")
    api = HfApi()
    live_head = api.repo_info(REPO_ID, repo_type="space", token=token).sha
    if live_head != args.expected_head:
        raise SystemExit(
            f"Space HEAD changed: expected {args.expected_head}, found {live_head}"
        )
    operations = [
        CommitOperationAdd(path_in_repo=remote, path_or_fileobj=str(local))
        for local, remote in pairs
    ]
    commit = api.create_commit(
        repo_id=REPO_ID,
        repo_type="space",
        operations=operations,
        commit_message=args.message,
        parent_commit=live_head,
        token=token,
    )
    print(f"published revision: {commit.oid}")
    print(f"retained judged baseline: {live_head}")
    print("status: awaiting judge")


if __name__ == "__main__":
    main()
