"""Synthetic Chromium checks for 0.9.6 desktop interactions; not an Obsidian test."""
from pathlib import Path
import argparse, io, zipfile
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]
HTML = '''<style>body{margin:0}.menu{position:fixed;left:40px;top:80px;width:220px;height:120px;padding:8px;box-sizing:border-box}.menu-item{padding:8px}.clickable-icon{display:inline-flex}.workspace-tab-header{display:inline-block;padding:8px}</style><body class="theme-dark"><div class="workspace"><div class="workspace-tab-header-container"><div id="inactive" class="workspace-tab-header tappable"><span class="workspace-tab-header-inner-title">Inactive</span></div><div id="active" class="workspace-tab-header tappable is-active"><span class="workspace-tab-header-inner-title">Active</span></div></div><button id="icon" class="clickable-icon">+</button><button id="settings" class="clickable-icon">Settings</button><div class="menu"><div class="menu-item selected"><span class="menu-item-icon">+</span> New note</div><div class="menu-item">New folder</div></div></div></body>'''

def styles(page, selector):
    return page.locator(selector).evaluate('e=>{let s=getComputedStyle(e);return [s.color,s.backgroundColor,s.backgroundImage,s.clipPath,s.boxShadow,s.position,s.width,s.height]}')

def resolve(page, token):
    return page.evaluate('t=>{const el=document.createElement("span");el.style.color=`var(${t})`;document.body.append(el);const c=getComputedStyle(el).color;el.remove();return c}',token)

def main():
    p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('--chromium',default=None);a=p.parse_args()
    with zipfile.ZipFile(a.baseline) as z: old=z.read('Cybernetic/theme.css').decode()
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox'])
        pages=[]
        for css in (old,(ROOT/'theme.css').read_text()):
            page=b.new_page(viewport={'width':800,'height':500},device_scale_factor=2)
            page.route('http**://**/*',lambda route:route.abort())
            page.set_content(HTML);page.add_style_tag(content=css);pages.append(page)
        before,after=pages
        for scheme in ['default','netrunner','arasaka','militech','cyber-goth','ghost','amber-terminal','white-protocol','custom']:
            after.evaluate('(c)=>document.body.className=c','theme-dark cn-scheme-'+scheme)
            accent=resolve(after,'--cybr-s0');primary=resolve(after,'--cybr-p0')
            after.locator('#icon').hover();assert styles(after,'#icon')[0]==accent,(scheme,styles(after,'#icon'),accent)
            assert styles(after,'#icon')[1]==resolve(after,'--cybr-s2')
            after.locator('#inactive').hover();assert styles(after,'#inactive .workspace-tab-header-inner-title')[0]==accent
            after.locator('#active').hover();assert styles(after,'#active')[1]==primary
            assert styles(after,'.menu-item.selected')[1]==accent
            menu=styles(after,'.menu');assert menu[2].count('linear-gradient')==6 and menu[4]=='none'
            assert menu[5:]==styles(before,'.menu')[5:]
            print('PASS',scheme)
        # Pixel check on both diagonal edges, comparing frame pixels with the interior.
        after.evaluate('document.body.className="theme-dark"');after.mouse.move(600,400)
        im=Image.open(io.BytesIO(after.locator('.menu').screenshot())).convert('RGB');w,h=im.size
        surface=im.getpixel((20,8))
        # At 2x scaling the 8px corner cut intersects x+y=16 device pixels.
        for coords in [[(x,17-x) for x in range(3,14)],[(w-1-x,h-1-(17-x)) for x in range(3,14)]]:
            bright=sum(sum(im.getpixel(xy))>sum(surface)+35 for xy in coords)
            assert bright>=7,(bright,surface,[im.getpixel(xy) for xy in coords])
        print('PASS both diagonal borders (pixel checks)')
        for cls in ['theme-dark cybernetic-interface-classic','theme-dark is-mobile is-phone cn-mobile-classic']:
            for page in pages:
                page.evaluate('(c)=>document.body.className=c',cls);page.locator('#icon').hover()
            for sel in ['#icon','.menu','#active','.menu-item.selected']:
                assert styles(before,sel)==styles(after,sel),(cls,sel)
            print('PASS opt-out',cls)
        b.close()
if __name__=='__main__':main()
