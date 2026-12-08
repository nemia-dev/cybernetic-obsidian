#!/usr/bin/env python3
"""Compare computed styles against a previous theme ZIP on a synthetic fixture.
Requires Playwright and Chromium. This is not a native Obsidian integration test.
"""
import argparse
import json
from pathlib import Path
import zipfile
from playwright.sync_api import sync_playwright
from build import ROOT

SNAPSHOT = '''() => Array.from(document.querySelectorAll('body, body *')).map(el => {
  const props = ['color','background-color','background-image','background-size','background-position','border-top-color','border-left-color','border-radius','box-shadow','clip-path','mask-image','font-family','font-size','font-weight','letter-spacing','line-height','padding-top','padding-bottom','padding-left','padding-right','margin-top','margin-bottom','width','height','display','position','overflow','transform','text-decoration-line','text-decoration-color','opacity','content','backdrop-filter','--graph-node','--graph-line','--canvas-dot-pattern','--cybr-p0','--cybr-s0','--cn-ui-accent'];
  const collect = pseudo => {const cs = getComputedStyle(el,pseudo); return Object.fromEntries(props.map(k => [k,cs.getPropertyValue(k)]));};
  return [el.tagName,el.className.toString(),collect(null),collect('::before'),collect('::after')];
})'''


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('baseline', type=Path)
    p.add_argument('--chromium', help='Path to system Chromium (otherwise Playwright Chromium)')
    args = p.parse_args()
    with zipfile.ZipFile(args.baseline) as z:
        previous = z.read('Cybernetic/theme.css').decode('utf-8')
    current = (ROOT / 'theme.css').read_text(encoding='utf-8')
    fixture = (ROOT / 'tests/fixture.html').read_text(encoding='utf-8')
    schemes = ['default','netrunner','arasaka','militech','cyber-goth','ghost','amber-terminal','white-protocol','custom']
    base = 'theme-dark cybernetic-wp-local cybr-refined-wp-medium '
    cases = [(base+'cn-scheme-'+s, 1280, 900) for s in schemes]
    cases += [(base+c,w,h) for c,w,h in [
        ('cn-interface-minimal',1280,900),('cn-interface-full-hud',1280,900),
        ('cybernetic-interface-classic cn-document-interface-classic',1280,900),
        ('cybernetic-native-fonts cybernetic-plain-document',1280,900),
        ('is-mobile is-phone',390,844),('is-mobile is-phone cn-mobile-compact',320,568),
        ('is-mobile is-tablet',768,1024),('is-mobile is-phone',844,390),
        ('cn-gradient-blackout',1280,900),('cn-gradient-dual cn-scheme-netrunner',1280,900),
    ]]
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.chromium, args=['--no-sandbox'])
        pages=[]
        for stylesheet in (previous,current):
            page=browser.new_page()
            page.route('http**://**/*', lambda route: route.abort())
            page.set_content(fixture)
            page.add_style_tag(content=stylesheet)
            pages.append(page)
        for classes,w,h in cases:
            snapshots=[]
            for page in pages:
                page.set_viewport_size({'width':w,'height':h})
                page.evaluate('(cls) => document.body.className = cls', classes)
                page.evaluate('() => document.fonts.ready')
                snapshots.append(page.evaluate(SNAPSHOT))
            if snapshots[0] != snapshots[1]:
                for a,b in zip(*snapshots):
                    if a!=b:
                        diffs=[(i,k,a[i].get(k),b[i].get(k)) for i in (2,3,4) for k in set(a[i])|set(b[i]) if a[i].get(k)!=b[i].get(k)]
                        raise SystemExit(f'Regression: {classes} {a[:2]} {diffs[:10]}')
            print('PASS',w,h,classes,flush=True)
        page.evaluate("() => document.body.classList.add('cn-reduced-effects')")
        assert page.locator('.modal-bg').evaluate("el => getComputedStyle(el).backdropFilter") == 'none'
        assert page.locator('.modal').evaluate("el => getComputedStyle(el).backdropFilter") == 'none'
        print('PASS reduced effects')
        browser.close()
    print(f'{len(cases)} regression cases + reduced-effects check passed')


if __name__ == '__main__':
    main()
