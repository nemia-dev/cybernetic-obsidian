#!/usr/bin/env python3
"""Deterministic offline stylesheet build; source order is part of the cascade."""
from pathlib import Path
import argparse
import json
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PARTS = [
    '00-settings.css', '10-core.css', '20-document.css', '30-graph.css',
    '40-canvas.css', '50-registry.css', '60-interface.css',
    '70-embedded-fonts.css', '80-typography.css', '90-color-system.css',
]
TAIL = ['95-mobile.css', '96-interface-expansion.css', '97-document-interface.css', '98-performance.css', '99-motion.css', '100-light-protocol.css', '101-hover-feedback.css', '102-validation-feedback.css']


def sources():
    src = ROOT / 'src'
    ordered = [src / name for name in PARTS]
    ordered += sorted((src / 'plugins').glob('*.css'))
    ordered += [src / name for name in TAIL]
    missing = [str(p) for p in ordered if not p.is_file()]
    unknown = set(src.rglob('*.css')) - set(ordered)
    if missing or unknown:
        raise ValueError(f'Missing modules: {missing}; unordered modules: {sorted(map(str, unknown))}')
    return ordered


def render():
    from build_light import render as render_light
    chunks = [render_light() if p.name == '100-light-protocol.css' else p.read_text(encoding='utf-8') for p in sources()]
    # Preserve the v0.8.3 module boundaries and cascade exactly.
    from effective_mode import compile_modes
    from boot_logo import add_layers
    version = json.loads((ROOT / 'manifest.json').read_text(encoding='utf-8'))['version']
    notices = [f'Cybernetic {version} — modified 2026-12-08. Theme code: GNU GPL v3.\nBased on cybrcore/cybr-obsidian 1.1.0 by scherrer-txt (df139e1bccc77c1aee47b519e7c066d873042cce).\nSource and GPL license are distributed in the complete release. Embedded fonts are separately licensed as follows.']
    for license_path in sorted((ROOT / 'licenses').glob('*-OFL.txt')):
        notices.append(license_path.name + '\n' + license_path.read_text(encoding='utf-8'))
    header = '/*\n' + '\n\n'.join(notices).replace('*/', '* /') + '\n*/\n'
    return (header + compile_modes(add_layers(''.join(chunks[:len(PARTS)]) + '\n' + '\n'.join(chunks[len(PARTS):])))).encode('utf-8')


def main(check=False):
    target = ROOT / 'theme.css'
    data = render()
    if check:
        if not target.is_file() or target.read_bytes() != data:
            raise SystemExit('theme.css is stale; run python scripts/build.py')
        print(f'Build verified: {len(data):,} bytes')
        return
    with tempfile.NamedTemporaryFile(dir=ROOT, prefix='.theme-', delete=False) as f:
        tmp = Path(f.name)
        f.write(data)
    try:
        tmp.replace(target)
    finally:
        tmp.unlink(missing_ok=True)
    print(f'Built {target.name}: {len(data):,} bytes')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Fail if generated CSS is stale')
    main(parser.parse_args().check)
