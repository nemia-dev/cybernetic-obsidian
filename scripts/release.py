#!/usr/bin/env python3
"""Validate and package a complete, reproducible Cybernetic release ZIP."""

import argparse
import json
import zipfile
from pathlib import Path

from build import ROOT, main as build
from validate import main as validate


REQUIRED_FILES = (
    "theme.css",
    "manifest.json",
    "LICENSE",
)

OPTIONAL_FILES = (
    "README.md",
    "CHANGELOG.md",
    "screenshot.png",
    "UPSTREAM-README.md",
    "requirements-dev.txt",
    ".gitignore",
)

INCLUDED_DIRECTORIES = (
    "src",
    "scripts",
    "licenses",
    "docs",
    "tests",
    ".github",
)


def collect_files() -> list[Path]:
    files = [ROOT / name for name in REQUIRED_FILES]

    missing = [
        path.relative_to(ROOT).as_posix()
        for path in files
        if not path.is_file()
    ]

    if missing:
        raise FileNotFoundError(
            f"Missing required release files: {', '.join(missing)}"
        )

    for name in OPTIONAL_FILES:
        path = ROOT / name

        if path.is_file():
            files.append(path)
        else:
            print(f"Skipping optional file: {name}")

    for directory in INCLUDED_DIRECTORIES:
        path = ROOT / directory

        if not path.is_dir():
            continue

        files.extend(
            file
            for file in path.rglob("*")
            if file.is_file()
            and "__pycache__" not in file.parts
            and file.suffix not in {".pyc", ".pyo"}
        )

    return sorted(set(files))


def main():
    parser = argparse.ArgumentParser(description=__doc__)

    parser.add_argument(
        "--output",
        type=Path,
        help="Output directory (default: dist)",
    )

    args = parser.parse_args()

    build()
    validate()

    manifest = json.loads(
        (ROOT / "manifest.json").read_text(encoding="utf-8")
    )

    dest = args.output or ROOT / "dist"
    dest.mkdir(parents=True, exist_ok=True)

    target = dest / f"Cybernetic-v{manifest['version']}.zip"
    files = collect_files()

    with zipfile.ZipFile(
        target,
        mode="w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=9,
    ) as archive:

        for path in files:
            relative = path.relative_to(ROOT).as_posix()

            info = zipfile.ZipInfo(
                f"Cybernetic/{relative}",
                date_time=(2026, 1, 1, 0, 0, 0),
            )

            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16

            archive.writestr(
                info,
                path.read_bytes(),
                compress_type=zipfile.ZIP_DEFLATED,
                compresslevel=9,
            )

    with zipfile.ZipFile(target) as archive:
        corrupted = archive.testzip()

        if corrupted is not None:
            raise ValueError(f"ZIP integrity failure: {corrupted}")

    print(f"Packaged files: {len(files)}")
    print(f"Release: {target} ({target.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
