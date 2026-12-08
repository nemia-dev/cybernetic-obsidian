#!/usr/bin/env python3
"""Validate and package a complete, reproducible Cybernetic release ZIP."""
import argparse
import json
from pathlib import Path
import zipfile
from build import ROOT, main as build
from validate import main as validate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, help='Output directory (default: dist)')
    args = parser.parse_args()
    build()
    validate()
    manifest = json.loads((ROOT / 'manifest.json').read_text(encoding='utf-8'))
    dest = args.output or ROOT / 'dist'
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / f"Cybernetic-v{manifest['version']}.zip"
    files = [ROOT / f for f in ('theme.css','manifest.json','LICENSE','README.md','CHANGELOG.md','screenshot.png','UPSTREAM-README.md','requirements-dev.txt','.gitignore')]
    for directory in ('src','scripts','licenses','docs','tests','.github'):
        files += [p for p in (ROOT / directory).rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc']
    with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for path in sorted(files):
            info=zipfile.ZipInfo('Cybernetic/'+path.relative_to(ROOT).as_posix(), date_time=(2026,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED
            info.external_attr=0o100644 << 16
            z.writestr(info,path.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    with zipfile.ZipFile(target) as z:
        if z.testzip() is not None:
            raise ValueError('ZIP integrity failure')
    print(f'Release: {target} ({target.stat().st_size:,} bytes)')


if __name__ == '__main__':
    main()
