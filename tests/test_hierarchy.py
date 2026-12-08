"""Synthetic Chromium checks for Sector/Diamond, not a native Obsidian test."""
from pathlib import Path
import argparse, io, zipfile
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
HTML = '''<style>body{margin:0;background:#06090d} .nav-folder-title,.nav-file-title{display:flex;align-items:center;width:280px;height:30px} .collapse-icon{display:flex;align-items:center;width:20px;flex-shrink:0} svg.svg-icon{width:16px;height:16px} .collapse-icon svg{transform:rotate(90deg)} .collapse-icon.is-collapsed svg{transform:none} .nav-folder-children{padding-left:20px}</style><body class="theme-dark"><div class="workspace-leaf-content" data-type="file-explorer"><div class="nav-header"><div class="nav-buttons-container"></div></div><div class="nav-files-container"><div><div class="nav-folder" style="--folder-color:#f2a65a"><div class="nav-folder-title" id="folder"><div class="collapse-icon" id="control"><svg class="svg-icon" viewBox="0 0 16 16"><path d="M5 3L10 8L5 13" fill="none" stroke="currentColor"/></svg></div><span class="iconize-icon"><svg class="svg-icon" id="custom" viewBox="0 0 16 16"><path d="M2 2H14V14H2Z" fill="currentColor"/></svg></span><span class="nav-folder-title-content">ALCHEMIA</span></div><div class="nav-folder-children"><div class="nav-file"><div class="nav-file-title" id="file"><span class="nav-file-title-content">Rust</span></div></div></div></div></div></div></div><div class="workspace-sidedock-vault-profile">Nume</div><div data-type="tag" class="workspace-leaf-content"><div class="collapse-icon"><svg id="other" class="svg-icon" viewBox="0 0 16 16"><path d="M5 3L10 8L5 13" stroke="currentColor"/></svg></div></div></body>'''

def prop(page, selector, name, pseudo=None):
    return page.locator(selector).first.evaluate('(e,a)=>getComputedStyle(e,a[1]).getPropertyValue(a[0])',[name,pseudo])

def pixels(page):
    # Compare number of colored pixels in identical native control dimensions.
    image = Image.open(io.BytesIO(page.locator('#control svg').screenshot())).convert('RGB')
    return sum(r > 140 and g > 65 and r > b * 1.4 for r,g,b in image.getdata())

def main():
    parser=argparse.ArgumentParser();parser.add_argument('baseline',type=Path);parser.add_argument('--chromium',default=None);a=parser.parse_args()
    with zipfile.ZipFile(a.baseline) as z: old=z.read('Cybernetic/theme.css').decode()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox']);pages=[]
        for css in (old,(ROOT/'theme.css').read_text()):
            p=browser.new_page(viewport={'width':700,'height':500});p.set_content(HTML);p.add_style_tag(content=css);p.mouse.move(600,450);pages.append(p)
        before,after=pages; svg='#control svg'; header='.nav-header'
        assert prop(before,header,'content','::after')=='"///"'
        assert prop(after,header,'content','::after') in ('normal','none')
        for scheme in ['default','netrunner','arasaka','militech','cyber-goth','ghost','amber-terminal','white-protocol','custom']:
            after.evaluate('(c)=>document.body.className=c','theme-dark cn-scheme-'+scheme)
            solid=prop(after,svg,'mask-image'); assert 'data:image/svg+xml' in solid
            assert prop(after,svg,'transform')=='none'
            assert prop(after,svg+' path','opacity')=='0'
            assert prop(after,'#custom','mask-image')=='none' and prop(after,'#custom path','opacity')=='1'
            assert prop(after,'#other','mask-image')=='none'
            assert prop(after,'#file','mask-image','::before')!='none'
            assert prop(after,'#file','background-color','::before')=='rgb(242, 166, 90)'
            after.locator('#control').evaluate('e=>e.classList.add("is-collapsed")')
            outline=prop(after,svg,'mask-image'); assert outline!=solid
            after.locator('#control').evaluate('e=>e.classList.remove("is-collapsed")')
            assert prop(after,svg,'mask-image')==solid
        print('PASS 9 palettes, state changes, icon isolation')
        after.evaluate('document.body.className="theme-dark"')
        solid_pixels=pixels(after)
        after.locator('#control').evaluate('e=>e.classList.add("is-collapsed")')
        outline_pixels=pixels(after)
        assert solid_pixels>outline_pixels>0,(solid_pixels,outline_pixels)
        print('PASS visible mask pixels: solid',solid_pixels,'outline',outline_pixels)
        for cls in ['theme-dark cn-interface-minimal','theme-dark cybernetic-interface-classic','theme-dark is-mobile is-phone cn-mobile-classic']:
            after.evaluate('(c)=>document.body.className=c',cls)
            assert prop(after,svg,'mask-image')=='none'
            assert prop(after,'#file','content','::before') in ('normal','none')
        print('PASS opt-outs')
        after.evaluate('document.body.className="theme-dark cn-interface-full-hud"')
        assert prop(after,svg,'mask-image')!='none'
        after.locator('#file').evaluate('e=>e.classList.add("is-being-renamed")')
        assert prop(after,'#file','content','::before') in ('normal','none')
        print('PASS Full HUD and rename')
        browser.close()
if __name__=='__main__':main()
