"""Light-only surface seam fix: both lines and all control metrics stay intact."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import zipfile, sys
ROOT=Path(__file__).resolve().parents[1]
BASE=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT.parent.parent/'Cybernetic-v0.10.2.zip'
with zipfile.ZipFile(BASE) as z: old=z.read('Cybernetic/theme.css').decode()
new=(ROOT/'theme.css').read_text()
fixture='''<style>body{margin:0}.workspace-split{width:300px; height:650px;display:flex;flex-direction:column}.workspace-leaf-content{flex:1;display:flex;flex-direction:column}.nav-files-container{flex:1}.nav-header{border-bottom:1px solid #888}.workspace-sidedock-vault-profile{border-top:1px solid #888}.nav-buttons-container{display:flex}</style><body><div class="workspace"><div class="workspace-split mod-left-split"><div class="workspace-leaf-content" data-type="file-explorer"><div class="nav-header"><div class="nav-buttons-container"><button>+</button></div></div><div class="nav-files-container"></div></div><div class="workspace-sidedock-vault-profile">Nume</div></div></div></body>'''
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);pages=[b.new_page(reduced_motion='reduce') for _ in range(2)]
 for p,css in zip(pages,[old,new]):p.set_content(fixture);p.add_style_tag(content=css)
 def read(p,cl):
  p.evaluate('(c)=>document.body.className=c',cl)
  p.evaluate("()=>document.fonts.ready");p.wait_for_timeout(30)
  return p.evaluate('''()=>['.nav-header','.workspace-sidedock-vault-profile','.nav-files-container','.workspace-split'].map(s=>{let e=document.querySelector(s),c=getComputedStyle(e),r=e.getBoundingClientRect();return [c.backgroundColor,c.backgroundImage,c.backgroundSize,c.backgroundPosition,c.backgroundRepeat,c.borderTopColor,c.borderBottomColor,c.boxShadow,r.x,r.y,r.width,r.height]})''')
 schemes=['default','netrunner','arasaka','militech','cyber-goth','ghost','amber-terminal','white-protocol','custom']
 n=0
 for scheme in schemes:
  for native in ['theme-light','theme-dark']:
   for protocol in ['cn-protocol-light','cn-protocol-dark','cn-protocol-follow']:
    cl=f'{native} cn-scheme-{scheme} {protocol}'
    a,c=[read(p,cl) for p in pages]
    light=protocol=='cn-protocol-light' or protocol=='cn-protocol-follow' and native=='theme-light'
    if light:
     for i in [0,1]:
      assert c[i][0]=='rgba(0, 0, 0, 0)',(cl,c[i])
      assert c[i][1]!='none' and a[i][1:]==c[i][1:],(cl,a[i],c[i])
     assert a[2:]==c[2:],cl
    else: assert a==c,(cl,a,c)
    n+=1
 for extra in ['is-mobile is-phone','cn-interface-minimal','cybernetic-interface-classic']:
  cl=f'theme-light cn-protocol-light {extra}';assert read(pages[0],cl)==read(pages[1],cl),cl;n+=1
 print(f'PASS {n} sidebar seam and unchanged geometry checks')
 b.close()
