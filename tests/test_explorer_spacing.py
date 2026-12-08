"""Synthetic Chromium comparison of v0.9.9 and Explorer Spacing."""
from pathlib import Path
import argparse, io, zipfile
from playwright.sync_api import sync_playwright
from PIL import Image
from test_hierarchy import HTML, prop, pixels
ROOT=Path(__file__).resolve().parents[1]

def main():
    p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('--chromium',default=None);a=p.parse_args()
    with zipfile.ZipFile(a.baseline) as z:old=z.read('Cybernetic/theme.css').decode()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox']);pages=[]
        for css in (old,(ROOT/'theme.css').read_text()):
            page=browser.new_page(viewport={'width':700,'height':500});page.route('http**://**/*',lambda r:r.abort());page.set_content(HTML);page.add_style_tag(content=css);page.mouse.move(600,450);pages.append(page)
        before,after=pages; svg='#control svg'; toolbar='.nav-header .nav-buttons-container'; footer='.workspace-sidedock-vault-profile'
        assert prop(after,toolbar,'padding-top')=='6px'
        assert prop(after,footer,'padding-top')=='16px'
        assert prop(after,svg,'width')=='18px' and prop(after,svg,'height')=='18px'
        assert prop(after,'#file','width','::before')=='16px'
        for p in pages:
            assert prop(p,svg,'transform')=='none'
            assert prop(p,'#custom','mask-image')=='none' and prop(p,'#custom','width')=='16px'
            assert prop(p,'#other','mask-image')=='none'
        for collapsed in (False,True):
            for p in pages:p.locator('#control').evaluate('(e,v)=>e.classList.toggle("is-collapsed",v)',collapsed)
            b,n=map(pixels,pages);assert n>b>0,(collapsed,b,n)
            print('PASS sector visible pixels', 'outline' if collapsed else 'solid',b,'->',n)
        for cls in ['theme-dark cn-interface-minimal','theme-dark cybernetic-interface-classic','theme-dark is-mobile is-phone cn-mobile-classic']:
            for p in pages:p.evaluate('(c)=>document.body.className=c',cls)
            for s,k in [(toolbar,'padding-top'),(footer,'padding-top'),(svg,'width'),(svg,'mask-image')]:assert prop(before,s,k)==prop(after,s,k),(cls,s,k)
            assert prop(before,'#file','content','::before')==prop(after,'#file','content','::before')
        print('PASS spacing, marker dimensions, Iconize isolation, opt-outs')
        browser.close()
if __name__=='__main__':main()
