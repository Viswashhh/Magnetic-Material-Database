#!/usr/bin/env python3
"""Refresh sources/openmagnetics/ from the upstream OpenMagnetics MAS repository.

Usage:
    python scripts/update_openmagnetics.py            # latest upstream main
    python scripts/update_openmagnetics.py --ref <commit-or-tag>
    python scripts/update_openmagnetics.py --with-lfs # also fetch the large
                                                       # advanced_core_materials.ndjson (needs git-lfs)

The script makes a shallow clone in a temporary folder, verifies every data file
against upstream's MANIFEST.sha256, copies the data and license here, and records
the exact upstream commit in sources/openmagnetics/SOURCE.json. It then rebuilds
inventory/openmagnetics_core_materials.csv.

Standard library only; needs `git` on PATH (and `git lfs` for --with-lfs).
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

UPSTREAM = "https://github.com/OpenMagnetics/MAS"
LFS_FILES = {"advanced_core_materials.ndjson"}
ROOT = Path(__file__).resolve().parent.parent
DEST = ROOT / "sources" / "openmagnetics"


def run(cmd, cwd=None, env=None):
    print("+", " ".join(cmd))
    return subprocess.run(cmd, cwd=cwd, env=env, check=True, capture_output=True, text=True).stdout.strip()


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def is_lfs_pointer(path):
    with open(path, "rb") as f:
        return f.read(64).startswith(b"version https://git-lfs")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ref", default=None, help="upstream commit, tag or branch (default: main)")
    ap.add_argument("--with-lfs", action="store_true", help="also download Git LFS files")
    args = ap.parse_args()

    with tempfile.TemporaryDirectory() as tmp:
        clone = Path(tmp) / "MAS"
        env = dict(os.environ)
        if not args.with_lfs:
            env["GIT_LFS_SKIP_SMUDGE"] = "1"
        if args.ref:
            run(["git", "init", "-q", str(clone)])
            run(["git", "remote", "add", "origin", UPSTREAM], cwd=clone)
            run(["git", "fetch", "--depth", "1", "origin", args.ref], cwd=clone, env=env)
            run(["git", "checkout", "-q", "FETCH_HEAD"], cwd=clone, env=env)
        else:
            run(["git", "clone", "--depth", "1", UPSTREAM, str(clone)], env=env)
        if args.with_lfs:
            run(["git", "lfs", "pull", "--include", ",".join(f"data/{n}" for n in LFS_FILES)], cwd=clone)

        commit = run(["git", "rev-parse", "HEAD"], cwd=clone)
        commit_date = run(["git", "log", "-1", "--format=%cI"], cwd=clone)
        src = clone / "data"

        # verify against upstream manifest
        manifest = {}
        for line in (src / "MANIFEST.sha256").read_text().splitlines():
            if line.strip() and not line.startswith("#"):
                digest, name = line.split()
                manifest[name] = digest
        copied, skipped = [], []
        for name, digest in sorted(manifest.items()):
            f = src / name
            if is_lfs_pointer(f):
                skipped.append(name)
                continue
            if sha256(f) != digest:
                sys.exit(f"Checksum mismatch for {name}; upstream copy is inconsistent, aborting.")
            copied.append(name)

        # replace data folder
        out = DEST / "data"
        if out.exists():
            shutil.rmtree(out)
        out.mkdir(parents=True)
        for name in copied:
            shutil.copy2(src / name, out / name)
        shutil.copy2(src / "MANIFEST.sha256", out / "MANIFEST.sha256")
        shutil.copy2(clone / "LICENSE.md", DEST / "LICENSE.md")

        (DEST / "SOURCE.json").write_text(json.dumps({
            "upstream": UPSTREAM,
            "commit": commit,
            "commit_date": commit_date,
            "retrieved_utc": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat(),
            "license": "Apache-2.0",
            "files": copied,
            "not_included": {n: "Git LFS file, rerun with --with-lfs to fetch" for n in skipped},
        }, indent=2) + "\n")

    print(f"Copied {len(copied)} files from {commit[:10]} ({commit_date}).")
    if skipped:
        print("Skipped LFS files:", ", ".join(skipped))
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build_inventory.py")], check=True)


if __name__ == "__main__":
    main()
