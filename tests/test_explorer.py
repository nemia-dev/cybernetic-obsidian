"""Synthetic Chromium checks for Tactical explorer geometry; not native Obsidian."""
from pathlib import Path
import argparse, zipfile
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
HTML='''<style>body{margin:0}#panel{width:320px}.nav-header{display:flex;flex-direction:column;align-items:center;box-sizing:border-box}.nav-buttons-container{display:flex;justify-content:center;gap:8px}.nav-action-button{width:25px;height:24px}.workspace-sidedock-vault-profile{box-sizing:border-box;padding:12px 0}.nav-folder-title{display:flex;align-items:center;justify-content:space-between}</style><body class="theme-dark"><div class="workspace"><div id="panel"><div class="workspace-leaf-content" data-type="file-explorer"><div class="nav-header"><div class="nav-buttons-container"><span class="nav-action-button">+</span><span class="nav-action-button">+</span><span class="nav-action-button">+</span></div></div><div class="nav-files-container"><div><div class="nav-folder mod-root"></div><div class="nav-folder tree-item" style="--folder-color:#30f291"><div id="folder" class="nav-folder-title tree-item-self"><span class="nav-folder-title-content">01-OTCHŁAŃ</span><span class="tree-item-flair">400</span></div><div class="nav-folder-children"><div class="nav-folder"><div id="nested" class="nav-folder-title">Nested</div></div></div></div></div></div></div><div class="workspace-sidedock-vault-profile">Nume</div></div><div class="workspace-leaf-content" data-type="tag"><div id="other" class="nav-header"><div class="nav-buttons-container">Other</div></div></div></div></body>'''
HEADER='.workspace-leaf-content[data-type="file-explorer"] .nav-header'
FOOTER='.workspace-sidedock-vault-profile'
TOOLBAR=HEADER+' .nav-buttons-container'
def prop(p,s,k):return p.locator(s).first.evaluate('(e,k)=>getComputedStyle(e).getPropertyValue(k)',k)
def main():
    parser=argparse.ArgumentParser();parser.add_argument('baseline',type=Path);parser.add_argument('--chromium',default=None);a=parser.parse_args()
    with zipfile.ZipFile(a.baseline) as z:old=z.read('Cybernetic/theme.css').decode()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox']);pages=[]
        for css in (old,(ROOT/'theme.css').read_text()):
            p=browser.new_page(viewport={'width':1000,'height':650});p.route('http**://**/*',lambda r:r.abort());p.set_content(HTML);p.add_style_tag(content=css);p.mouse.move(900,600);pages.append(p)
        before,after=pages
        for width in [220,320,480]:
            for p in pages:p.locator('#panel').evaluate('(e,w)=>e.style.width=w+"px"',width)
            for scheme in ['default','netrunner','arasaka','militech','cyber-goth','ghost','amber-terminal','white-protocol','custom']:
                for p in pages:p.evaluate('(c)=>document.body.className=c','theme-dark cn-scheme-'+scheme)
                assert prop(after,HEADER,'background-size')==prop(after,FOOTER,'background-size')
                assert prop(after,HEADER,'background-image')==prop(after,FOOTER,'background-image')
                assert prop(after,HEADER,'--cn-directory-rule-start').strip()=='76px'
                assert prop(after,FOOTER,'--cn-directory-rule-cut').strip()=='9px'
                assert '76px' in prop(after,HEADER,'background-position') and '76px' in prop(after,FOOTER,'background-position')
                assert prop(after,TOOLBAR,'justify-content')=='flex-end'
                assert prop(after,'#folder','background-image')=='none'
                assert prop(after,'#folder','clip-path')==prop(before,'#folder','clip-path')
                assert prop(after,'#folder','height')==prop(before,'#folder','height')
                assert prop(after,'#folder','color')==prop(before,'#folder','color')
                assert prop(after,'#folder .tree-item-flair','background-color')=='rgba(0, 0, 0, 0)'
                for s in ['#nested','#other','#other .nav-buttons-container']:
                    for k in ['color','background-image','background-color','justify-content','clip-path']:assert prop(after,s,k)==prop(before,s,k),(scheme,s,k)
            print('PASS 9 palettes at',width,'px',flush=True)
        for cls in ['theme-dark cn-interface-minimal','theme-dark cybernetic-interface-classic','theme-dark is-mobile is-phone cn-mobile-classic']:
            for p in pages:p.evaluate('(c)=>document.body.className=c',cls)
            for s in [HEADER,FOOTER,TOOLBAR,'#folder']:
                for k in ['color','background-image','background-size','background-position','background-color','justify-content','clip-path','padding-bottom']:assert prop(before,s,k)==prop(after,s,k),(cls,s,k)
            print('PASS opt-out',cls,flush=True)
        after.evaluate('document.body.className="theme-dark cn-interface-full-hud"')
        assert prop(after,'#folder','background-image')=='none'
        assert prop(after,HEADER,'background-size')==prop(after,FOOTER,'background-size')
        print('PASS Full HUD',flush=True)
        after.evaluate('document.body.className="theme-dark"')
        after.locator('#folder').hover();assert prop(after,'#folder','background-image')=='none'
        print('PASS hover',flush=True);browser.close()
if __name__=='__main__':main()
