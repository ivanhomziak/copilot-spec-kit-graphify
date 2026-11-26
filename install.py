#!/usr/bin/env python3
"""Preview or install new files into a clean Git checkout; never overwrite."""
from __future__ import annotations
import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from dataclasses import dataclass

ROOT = Path(__file__).resolve().parent
SOURCE = "git+https://github.com/github/spec-kit.git@v1.4.5"
GLOBAL = Path(".github/copilot-instructions.md")
TEMPLATES = ("spec-template", "plan-template", "tasks-template")

class InstallError(Exception):
    pass

@dataclass(frozen=True)
class Entry:
    data: bytes
    mode: int = 0o644

def run(args, cwd, capture=False):
    result = subprocess.run(args, cwd=cwd, check=True, text=True,
                            capture_output=capture, timeout=300)
    return result.stdout.strip() if capture else ""

def destination(root, relative):
    if relative.is_absolute() or ".." in relative.parts or not relative.parts:
        raise InstallError(f"Unsafe path: {relative}")
    path = root
    for i, part in enumerate(relative.parts):
        path = path / part
        if path.is_symlink():
            raise InstallError(f"Symlink rejected: {path}")
        if i < len(relative.parts) - 1 and path.exists() and not path.is_dir():
            raise InstallError(f"Invalid parent: {path}")
    if path.exists() and not path.is_file():
        raise InstallError(f"Not a regular destination file: {path}")
    return path

def collect(root):
    entries = {}
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if ".git" in relative.parts:
            continue
        if path.is_symlink():
            raise InstallError(f"Source symlink: {path}")
        if path.is_dir():
            continue
        if not path.is_file():
            raise InstallError(f"Non-regular source: {path}")
        entries[relative] = Entry(path.read_bytes(), path.stat().st_mode & 0o777)
    return entries

def plan(target, entries):
    new, same, conflicts, manual = [], [], [], []
    for relative, entry in sorted(entries.items()):
        path = destination(target, relative)
        if not path.exists():
            new.append(relative)
        elif path.read_bytes() == entry.data:
            same.append(relative)
        elif relative == GLOBAL:
            manual.append(relative)
        else:
            conflicts.append(relative)
    return new, same, conflicts, manual

def apply_new(target, entries, new):
    created, dirs = [], []
    try:
        for relative in new:
            path = destination(target, relative)
            missing, cursor = [], path.parent
            while cursor != target and not cursor.exists():
                missing.append(cursor)
                cursor = cursor.parent
            for directory in reversed(missing):
                directory.mkdir()
                dirs.append(directory)
            with path.open("xb") as handle:
                created.append(path)
                handle.write(entries[relative].data)
            path.chmod(entries[relative].mode)
    except BaseException:
        for path in reversed(created):
            path.unlink(missing_ok=True)
        for directory in reversed(dirs):
            try:
                directory.rmdir()
            except OSError:
                pass
        raise

def build_entries(target, stage, templates):
    spec = target / ".specify"
    if spec.is_symlink():
        raise InstallError("Existing .specify is a symlink.")
    if spec.exists():
        if not spec.is_dir() or not destination(target, Path(".github/skills/speckit-specify/SKILL.md")).is_file():
            raise InstallError("Existing Spec Kit without expected Copilot skills; review manually.")
        print("Existing Spec Kit: skipping initialization and upgrades.")
        entries = {}
    else:
        if not shutil.which("uvx"):
            raise InstallError("Install uv first (brew install uv on macOS).")
        run(["uvx", "--from", SOURCE, "specify", "init", "--here",
             "--integration", "copilot", "--script", "sh",
             "--integration-options=--no-model-invocation --events false",
             "--ignore-agent-tools"], stage)
        entries = collect(stage)
        for required in (".github/skills/speckit-specify/SKILL.md", ".specify/templates/spec-template.md"):
            if Path(required) not in entries:
                raise InstallError(f"Unexpected upstream layout: {required}")
    for path, entry in collect(ROOT / "overlay").items():
        if path in entries and entries[path].data != entry.data:
            raise InstallError(f"Upstream/overlay collision: {path}")
        entries[path] = entry
    if templates:
        for name in TEMPLATES:
            base = Path(f".specify/templates/{name}.md")
            content = entries[base].data if base in entries else destination(target, base).read_bytes()
            addition = (ROOT / "template-additions" / f"{name}.md").read_bytes()
            entries[Path(f".specify/templates/overrides/{name}.md")] = Entry(
                content.rstrip() + b"\n\n" + addition + b"\n")
    return entries

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True, type=Path)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--templates", action="store_true")
    args = parser.parse_args()
    try:
        target = args.target.expanduser().resolve(strict=True)
        if target == ROOT or ROOT in target.parents or target in ROOT.parents:
            raise InstallError("Keep starter and target in separate directories.")
        if Path(run(["git", "rev-parse", "--show-toplevel"], target, True)).resolve() != target:
            raise InstallError("Target must be Git root.")
        run(["git", "rev-parse", "--verify", "HEAD"], target, True)
        status = ["git", "status", "--porcelain", "--untracked-files=all"]
        if run(status, target, True):
            raise InstallError("Dirty target; commit or safely stash first.")
        with tempfile.TemporaryDirectory(prefix="speckit-stage-") as temp:
            entries = build_entries(target, Path(temp), args.templates)
            new, same, conflicts, manual = plan(target, entries)
            for label, paths in (("ADD", new), ("SAME", same), ("CONFLICT", conflicts), ("KEEP / MANUAL MERGE", manual)):
                for path in paths:
                    print(f"{label}: {path}")
            if conflicts:
                raise InstallError("Conflicts: no files written. Reconcile manually.")
            if args.apply:
                if run(status, target, True):
                    raise InstallError("Target changed during staging.")
                apply_new(target, entries, new)
                print(f"Installed {len(new)} files. Review status and run audit.")
            else:
                print(f"Preview: {len(new)} additions; {len(same)} identical; {len(manual)} manual merges. No target writes.")
        return 0
    except (InstallError, OSError, subprocess.SubprocessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
