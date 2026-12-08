"""Synthetic browser checks for quiet Bases/Dataview surfaces; not Obsidian itself."""
from pathlib import Path
import argparse, zipfile
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
HTML='''<style>
body{margin:0}.bases-tr{height:32px;display:flex;border-bottom:1px solid var(--table-border-color)}.bases-td{width:180px;border-inline-end:1px solid var(--table-border-color);border-bottom:1px solid var(--table-border-color)}.bases-thead{background:var(--bases-table-header-background)}.bases-table-container{width:400px}table{border-collapse:collapse;width:400px}td,th{height:30px;border:1px solid var(--table-border-color)}
</style><body class="theme-dark"><div class="workspace-leaf-content" data-type="bases"><div class="bases-view"><div class="bases-table-container"><div class="bases-thead">Name</div><div class="bases-tbody"><div class="bases-tr" id="b1"><div class="bases-td">Alpha</div></div><div class="bases-tr" id="b2"><div class="bases-td">Beta</div></div></div></div></div></div><div class="markdown-preview-view"><table class="table-view-table" id="dv"><thead><tr><th>Name</th></tr></thead><tbody><tr><td>Alpha</td></tr><tr><td>Beta</td></tr></tbody></table><table id="md"><thead><tr><th>Name</th></tr></thead><tbody><tr><td>Alpha</td></tr><tr><td>Beta</td></tr></tbody></table></div></body>'''
def prop(p,s,k):return p.locator(s).first.evaluate('(e,k)=>getComputedStyle(e).getPropertyValue(k)',k)
def resolve(p,s,k):return p.locator(s).first.evaluate('(e,k)=>{let a=document.createElement("span");a.style.color=`var(${k})`;e.append(a);let c=getComputedStyle(a).color;a.remove();return c}',k)
def main():
    parser=argparse.ArgumentParser();parser.add_argument('baseline',type=Path);parser.add_argument('--chromium',default=None);a=parser.parse_args()
    with zipfile.ZipFile(a.baseline) as z: old=z.read('Cybernetic/theme.css').decode()
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox']);pages=[]
        for css in (old,(ROOT/'theme.css').read_text()):
            p=browser.new_page(viewport={'width':1000,'height':700});p.route('http**://**/*',lambda r:r.abort());p.set_content(HTML);p.add_style_tag(content=css);pages.append(p)
        before,after=pages
        for scheme in ['default','netrunner','arasaka','militech','cyber-goth','ghost','amber-terminal','white-protocol','custom']:
            for p in pages:p.evaluate('(c)=>document.body.className=c','theme-dark cn-scheme-'+scheme);p.mouse.move(900,600)
            assert prop(after,'#b1','border-bottom-color')==resolve(after,'#b1','--cn-base-grid')
            assert prop(after,'#b1 .bases-td','border-bottom-color')==resolve(after,'#b1','--cn-base-grid')
            assert prop(after,'#b1','background-color')!=prop(after,'#b2','background-color')
            assert prop(after,'#dv tbody td','border-bottom-color')==resolve(after,'#dv','--cn-dv-grid')
            assert prop(after,'#dv th','color')==resolve(after,'#dv','--cybr-s0')
            assert prop(after,'#dv tbody tr:nth-child(2) td','background-color')!=prop(after,'#dv tbody td','background-color')
            for s in ['#md th','#md tbody td','#md tbody tr:nth-child(2) td']:
                for k in ['color','background-color','border-bottom-color','border-bottom-width']:
                    assert prop(before,s,k)==prop(after,s,k),(scheme,s,k)
            for s in ['#b1','#b1 .bases-td','#dv tbody td']:
                for k in ['width','height']:assert prop(before,s,k)==prop(after,s,k),(scheme,s,k)
            after.locator('#b2').hover();assert prop(after,'#b2','background-color')==resolve(after,'#b2','--cn-base-hover')
            after.locator('#dv tbody tr:nth-child(2) td').hover();assert prop(after,'#dv tbody tr:nth-child(2) td','background-color')==resolve(after,'#dv','--cn-dv-hover')
            print('PASS',scheme)
        for p in pages:p.evaluate('document.body.className="theme-dark cybernetic-bases-classic cn-plugins-classic"');p.mouse.move(900,600)
        for s in ['#b1','#b2','#dv th','#dv tbody td']:
            for k in ['color','background-color','border-bottom-color']:assert prop(before,s,k)==prop(after,s,k),(s,k)
        print('PASS classic opt-outs');browser.close()
if __name__=='__main__':main()
