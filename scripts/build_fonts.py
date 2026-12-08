# /// script
# requires-python = ">=3.10"
# dependencies = ["fonttools[woff]", "brotli"]
# ///
"""Rebuild Cybernetic's embedded fonts from upstream Google Fonts sources.

Run from the theme directory: uv run scripts/build_fonts.py
Fonts are fetched only during the build; the final CSS has no remote font URLs.
"""
from __future__ import annotations
import base64
import io
from pathlib import Path
import re
from urllib.request import urlopen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
BEGIN = '/* CYBERNETIC EMBEDDED FONTS BEGIN */'
END = '/* CYBERNETIC EMBEDDED FONTS END */'
POLISH = 'ĄĆĘŁŃÓŚŹŻąćęłńóśźż'
BASE = 'https://raw.githubusercontent.com/google/fonts/main/ofl/'
SOURCES = [
    ('oxanium/Oxanium%5Bwght%5D.ttf', 'Cybernetic Display', 'normal'),
    ('ibmplexsans/IBMPlexSans%5Bwdth%2Cwght%5D.ttf', 'Cybernetic Sans', 'normal'),
    ('ibmplexsans/IBMPlexSans-Italic%5Bwdth%2Cwght%5D.ttf', 'Cybernetic Sans', 'italic'),
    ('jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf', 'Cybernetic Mono', 'normal'),
    ('jetbrainsmono/JetBrainsMono-Italic%5Bwght%5D.ttf', 'Cybernetic Mono', 'italic'),
]

def fetch(path: str) -> bytes:
    with urlopen(BASE + path, timeout=60) as response:
        return response.read()

def encode(data: bytes, family: str, style: str) -> tuple[str, str]:
    f = TTFont(io.BytesIO(data))
    assert all(ord(c) in f.getBestCmap() for c in POLISH), f'Missing Polish glyphs: {family} {style}'
    weight = str(f['OS/2'].usWeightClass)
    if 'fvar' in f:
        axis = next(a for a in f['fvar'].axes if a.axisTag == 'wght')
        weight = f'{axis.minValue:g} {axis.maxValue:g}'
    # Use project-specific names for converted faces, retaining original legal notices.
    style_name = f['name'].getDebugName(17) or f['name'].getDebugName(2) or 'Regular'
    ps = re.sub(r'[^A-Za-z0-9-]', '', family.replace(' ', '') + '-' + style_name.replace(' ', ''))
    names = {1:family, 3:ps, 4:family+' '+style_name, 6:ps, 16:family, 21:family, 25:family.replace(' ','')}
    for record in list(f['name'].names):
        if record.nameID in names:
            f['name'].setName(names[record.nameID], record.nameID, record.platformID, record.platEncID, record.langID)
    if 'CFF ' in f:
        cff = f['CFF '].cff
        cff.fontNames[0] = ps
        top = cff.topDictIndex[0]
        top.FullName = family+' '+style_name
        top.FamilyName = family
    f.flavor = 'woff2'
    output = io.BytesIO()
    f.save(output)
    binary = output.getvalue()
    assert binary[:4] == b'wOF2'
    check = TTFont(io.BytesIO(binary))
    assert all(ord(c) in check.getBestCmap() for c in POLISH)
    encoded = base64.b64encode(binary).decode('ascii')
    css = (f'@font-face {{\n  font-family: "{family}";\n  font-style: {style};\n'
           f'  font-weight: {weight};\n  font-display: swap;\n'
           f'  src: url("data:font/woff2;base64,{encoded}") format("woff2");\n}}\n')
    return css, weight

def main() -> None:
    # Download/validate everything before changing the installed theme.
    blocks = []
    for path, family, style in SOURCES:
        print(f'Building {family} ({style}) ...')
        rule, weight = encode(fetch(path), family, style)
        blocks.append(rule)
        print(f'  WOFF2, weight {weight}, Polish glyphs verified')
    licenses = {name: fetch(f'{name}/OFL.txt') for name in ('oxanium','ibmplexsans','jetbrainsmono')}
    css_path = ROOT / 'src' / '70-embedded-fonts.css'
    css = css_path.read_text(encoding='utf-8')
    assert css.count(BEGIN) == css.count(END) == 1, 'Expected one font block in theme.css'
    new = css.split(BEGIN,1)[0] + BEGIN + '\n/* Oxanium / IBM Plex Sans / JetBrains Mono; OFL-1.1. */\n' + '\n'.join(blocks) + END + css.split(END,1)[1]
    license_dir = ROOT / 'licenses'
    license_dir.mkdir(exist_ok=True)
    for name, license_data in licenses.items():
        (license_dir / f'{name}-OFL.txt').write_bytes(license_data)
    tmp = css_path.with_suffix('.css.tmp')
    tmp.write_text(new, encoding='utf-8')
    tmp.replace(css_path)
    from build import main as build_theme
    build_theme()
    print(f'Complete: {css_path} ({len(new.encode("utf-8")):,} bytes)')

if __name__ == '__main__':
    main()
