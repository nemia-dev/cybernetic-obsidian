"""Synthetic Chromium regression checks for 0.9.11, not native Obsidian."""
from pathlib import Path
import argparse, io, zipfile
from playwright.sync_api import sync_playwright
from PIL import Image
from test_hierarchy import HTML, prop, pixels
ROOT=Path(__file__).resolve().parents[1]
# Approximate native tree indent tokens and a constrained footer.
FIXTURE=HTML.replace('</style>', '''.nav-folder-children{margin-inline-start:var(--nav-item-children-margin-start,12px);padding-inline-start:var(--nav-item-children-padding-start,8px)}.nav-file-title{padding-inline-start:8px}.workspace-sidedock-vault-profile{display:flex;align-items:center;height:40px;box-sizing:border-box;padding-bottom:4px}</style>''').replace('>Nume</div>', '><span id="vault-label" style="line-height:28px;flex-shrink:0">Nume</span></div>')

def main():
    p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('--chromium',default=None);a=p.parse_args()
    with zipfile.ZipFile(a.baseline) as z: old=z.read('Cybernetic/theme.css').decode()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox']);pages=[]
        for css in (old,(ROOT/'theme.css').read_text()):
            page=browser.new_page(viewport={'width':700,'height':500});page.route('http**://**/*',lambda r:r.abort());page.set_content(FIXTURE);page.add_style_tag(content=css);page.mouse.move(600,450);pages.append(page)
        before,after=pages; svg='#control svg'; footer='.workspace-sidedock-vault-profile'; children='.nav-folder-children'; toolbar='.nav-header .nav-buttons-container'
        def bounds(p,s):return p.locator(s).first.bounding_box()
        for scheme in ['default','netrunner','arasaka','militech','cyber-goth','ghost','amber-terminal','white-protocol','custom']:
            for w in (220,310,440):
                for page in pages:
                    page.evaluate('(c)=>document.body.className=c','theme-dark cn-scheme-'+scheme)
                    page.locator('#folder').evaluate('(e,w)=>e.style.width=w+"px"',w)
                    page.locator('#file').evaluate('(e,w)=>e.style.width=(w-25)+"px"',w)
                assert prop(after,'#file','width','::before')=='12px' and prop(before,'#file','width','::before')=='16px'
                assert prop(after,svg,'width')=='18px' and prop(after,svg,'height')=='18px'
                assert prop(after,svg,'margin-inline-start')=='4px'
                assert bounds(after,svg)['x']-bounds(after,'#folder')['x']>=4
                assert bounds(after,'#custom')['x']>=bounds(after,svg)['x']+bounds(after,svg)['width']-0.1
                assert prop(after,children,'margin-inline-start')=='7px' and prop(after,children,'padding-inline-start')=='3px'
                assert prop(after,'#file','padding-inline-start')=='8px'
                assert bounds(after,'#file')['x']<bounds(before,'#file')['x']
                assert prop(after,footer,'padding-top')=='24px' and prop(after,footer,'padding-bottom')=='10px'
                assert bounds(after,footer)['height']>=62
                assert bounds(after,'#vault-label')['y']-bounds(after,footer)['y']>=24
                assert prop(before,footer,'background-image')==prop(after,footer,'background-image')
                assert prop(before,toolbar,'padding-top')==prop(after,toolbar,'padding-top')
                assert prop(after,'#custom','mask-image')=='none' and prop(after,'#other','mask-image')=='none'
                solid=prop(after,svg,'mask-image');after.locator('#control').evaluate('e=>e.classList.add("is-collapsed")');assert prop(after,svg,'mask-image')!=solid;after.locator('#control').evaluate('e=>e.classList.remove("is-collapsed")')
        print('PASS 27 palette/row width configurations: smaller diamond, sector clearance, compact nesting, footer space, retained controls')
        for cls in ['theme-dark cn-interface-minimal','theme-dark cybernetic-interface-classic','theme-dark is-mobile is-phone cn-mobile-classic']:
            for p in pages:p.evaluate('(c)=>document.body.className=c',cls)
            for s,k in [(footer,'padding-top'),(footer,'height'),(children,'margin-inline-start'),(children,'padding-inline-start'),(svg,'margin-inline-start'),(svg,'mask-image')]:assert prop(before,s,k)==prop(after,s,k),(cls,s,k)
            assert prop(before,'#file','content','::before')==prop(after,'#file','content','::before')
        print('PASS 3 opt-out modes')
        browser.close()
if __name__=='__main__':main()
