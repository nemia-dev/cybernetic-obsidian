#!/usr/bin/env python3
"""Validate module syntax, settings, embedded fonts, manifest, and build drift."""
import base64
import collections
import hashlib
import io
import json
import re

import tinycss2 as css
import yaml
from fontTools.ttLib import TTFont
from build import ROOT, sources, render

POLISH = 'ĄĆĘŁŃÓŚŹŻąćęłńóśźż'


def need(condition, message):
    if not condition:
        raise ValueError(message)


def walk(rules, errors, counts, location):
    for rule in rules:
        if rule.type == 'error':
            errors.append(f'{location}:{rule.source_line}:{rule.source_column}: {rule.message}')
        elif rule.type == 'declaration':
            counts['declarations'] += 1
            counts['important'] += rule.important
        elif rule.type in ('qualified-rule', 'at-rule'):
            counts['rules'] += 1
            if rule.content is not None:
                walk(css.parse_blocks_contents(rule.content, skip_comments=True, skip_whitespace=True), errors, counts, location)


def main():
    modules = sources()
    data = render()
    need((ROOT / 'theme.css').read_bytes() == data, 'Generated CSS does not match modules')
    text = data.decode('utf-8')
    errors = []
    counts = collections.Counter()
    # All runtime URL references must be data URIs or local fragment IDs.
    def check_assets(tokens):
        for token in tokens:
            if token.type == 'url':
                need(token.value.startswith(('data:', '#')), 'Nonlocal CSS URL: ' + token.value[:100])
            elif token.type == 'function' and token.lower_name == 'url':
                args = [a for a in token.arguments if a.type not in ('whitespace', 'comment')]
                need(len(args) == 1 and args[0].type == 'string' and args[0].value.startswith(('data:', '#')), 'Nonlocal or dynamic CSS URL')
            for attr in ('content', 'arguments', 'prelude'):
                nested = getattr(token, attr, None)
                if isinstance(nested, list):
                    check_assets(nested)
            if token.type == 'at-rule':
                need(token.lower_at_keyword != 'import', 'CSS imports are not permitted')
    generated_rules = css.parse_stylesheet(text, skip_comments=True, skip_whitespace=True)
    check_assets(generated_rules)
    walk(generated_rules, errors, collections.Counter(), 'theme.css')
    for p in modules:
        walk(css.parse_stylesheet(p.read_text(encoding='utf-8'), skip_comments=True, skip_whitespace=True), errors, counts, str(p.relative_to(ROOT)))
    need(not errors, '\n'.join(errors))
    blocks = re.findall(r'/\*\s*@settings\s+(.*?)\*/', text, re.S)
    need(len(blocks) == 1, 'Expected exactly one Style Settings block')
    settings = yaml.safe_load(blocks[0])
    need(settings['id'] == 'cybrcore', 'Settings namespace changed')
    entries = settings['settings']
    ids = [e['id'] for e in entries]
    need(len(set(ids)) == len(ids), 'Duplicate settings IDs')
    for item in entries:
        if item['type'] == 'class-select':
            values = [o['value'] for o in item['options']]
            need(len(values) == len(set(values)), f"Duplicate options: {item['id']}")
            need(item['default'] in values, f"Invalid default: {item['id']}")
        if item['type'] == 'heading':
            need(item['level'] in (1, 2, 3, 4, 5, 6), f"Invalid heading level: {item['id']}")
    manifest = json.loads((ROOT / 'manifest.json').read_text(encoding='utf-8'))
    need(manifest['name'] == 'Cybernetic', 'Manifest name changed')
    for k in ('version', 'minAppVersion'):
        need(re.fullmatch(r'\d+\.\d+\.\d+', manifest[k]), f'Invalid {k}')
    fonts = []
    for face in re.findall(r'@font-face\s*\{([^}]+)\}', text, re.S):
        match = re.search(r'data:font/woff2;base64,([A-Za-z0-9+/=]+)', face)
        need(match is not None, 'Font must be embedded WOFF2')
        binary = base64.b64decode(match[1], validate=True)
        need(binary[:4] == b'wOF2', 'Invalid WOFF2 signature')
        with TTFont(io.BytesIO(binary)) as font:
            need(all(ord(c) in font.getBestCmap() for c in POLISH), 'Missing Polish glyphs')
        fonts.append(hashlib.sha256(binary).hexdigest())
    need(len(fonts) >= 5, 'Missing embedded font faces')
    for path in ('LICENSE','licenses/ibmplexsans-OFL.txt','licenses/jetbrainsmono-OFL.txt','licenses/oxanium-OFL.txt','licenses/rajdhani-OFL.txt'):
        need((ROOT / path).is_file(), f'Missing license: {path}')
    result = {'version':manifest['version'], 'modules':len(modules), 'settings':len(entries), 'fonts':len(fonts), 'font_hashes':fonts, 'bytes':len(data), **counts}
    print(json.dumps(result, indent=2))
    return result


if __name__ == '__main__':
    main()
