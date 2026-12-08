"""Derive five independent paint layers from the existing static SVG logos.

Every layer uses the original viewBox and coordinates. Static artwork remains
unchanged; the layer list is only used during the finite CSS boot animation.
"""
import re
from urllib.parse import quote, unquote
from xml.etree import ElementTree as ET

NS = 'http://www.w3.org/2000/svg'
ET.register_namespace('', NS)

def split_logo(url):
    root = ET.fromstring(unquote(url.removeprefix('data:image/svg+xml,')))
    groups = [[] for _ in range(5)]  # brackets, outer frame, links, inner frame, core
    for el in root:
        children = list(el) if el.tag == f'{{{NS}}}g' else [el]
        for path in children:
            attrs = dict(el.attrib) if el is not path else {}
            attrs.update(path.attrib)
            d = attrs['d']
            if d.startswith('M8 '):
                if 'M93 ' in d:  # light logo has combined bracket/frame path
                    left, right = d.split('M93 ', 1)
                    groups[0].append(dict(attrs, d=left.rstrip()))
                    groups[1].append(dict(attrs, d='M93 '+right))
                else:
                    groups[0].append(attrs)
            elif d.startswith(('M93 ', 'M109 ')):
                groups[1].append(attrs)
            elif d.startswith('M49 '):
                groups[2].append(attrs)
            elif d.startswith('M99 '):
                groups[3].append(attrs)
            elif d.startswith('M103 '):
                groups[4].append(attrs)
            else:
                raise ValueError(f'Unrecognized logo path: {d}')
    if not all(groups):
        raise ValueError('Missing logo component')
    result = []
    # Reverse stacking order so core and inner frame remain on top.
    for group in reversed(groups):
        layer = ET.Element(root.tag, root.attrib)
        for attrs in group:
            ET.SubElement(layer, f'{{{NS}}}path', attrs)
        encoded = quote(ET.tostring(layer, encoding='unicode'), safe='')
        result.append(f'url("data:image/svg+xml,{encoded}")')
    return ', '.join(result)


def add_layers(text):
    """Populate matching layers wherever the original palette defines artwork."""
    def palette(m):
        return m[0] + '\n  --cn-landing-parts: ' + split_logo(m[1]) + ';'
    text = re.sub(r'--cn-landing-logo:\s*url\("(data:image/svg\+xml,[^"\n]+)"\);', palette, text)
    def fallback(m):
        return '--cn-landing-parts-fallback: ' + split_logo(m[1]) + ';\n  ' + m[0]
    return re.sub(r'background:\s*var\(--cn-landing-logo,\s*url\("(data:image/svg\+xml,[^"\n]+)"\)\)', fallback, text)
