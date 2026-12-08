"""Dual protocol matrix: both native modes, desktop/mobile, explicit/follow, legacy and custom."""
from pathlib import Path
import sys, zipfile
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from build_light import PALETTES, ink, contrast, FOLDERS, lum
from effective_mode import DARKS
from test_regression import SNAPSHOT
ROOT=Path(__file__).resolve().parents[1]

def main():
 text=(ROOT/'theme.css').read_text(); fixture=(ROOT/'tests/fixture.html').read_text()
 fixture=fixture.replace('</style>','''
 .theme-light .empty-state-action {border:1px solid #888;box-shadow:inset 0 0 0 1px #888;}
 .theme-light .workspace-sidedock-vault-profile {border-top:1px solid #888;}
 .theme-light .nav-header {border-bottom:1px solid #888;}
 </style>''').replace('</body>','<div class="workspace-sidedock-vault-profile">Nume</div></body>')
 rgb=lambda h:'rgb('+', '.join(str(int(h[i:i+2],16)) for i in [1,3,5])+')'
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(reduced_motion='reduce');p.route('http**://**/*',lambda r:r.abort());p.set_content(fixture);p.add_style_tag(content=text)
  def state(native,scheme,protocol,extra=''):
   p.evaluate('(c)=>document.body.className=c',f'{native} cn-scheme-{scheme} {protocol} {extra}');p.evaluate('()=>document.fonts.ready');p.wait_for_timeout(160)
   return p.evaluate('''()=>{let g=(s,k)=>getComputedStyle(document.querySelector(s)).getPropertyValue(k).trim();return [g('body','background-color'),g('body','--cybr-p0'),g('body','--cybr-s0'),g('body','--cybr-t0'),g('body','--cn-ui-text'),g('.empty-state-action','clip-path'),g('.inline-title','color'),g('.nav-folder.tree-item','--folder-color'),g('.graph-view.color-fill','color'),g('.canvas-wrapper','background-color'),g('body','--cn-landing-logo'),g('.empty-state-action','border-top-width'),g('.workspace-sidedock-vault-profile','border-top-color'),g('.nav-header','border-bottom-color')] }''')
  for extra,w,h in [('',1280,900),('is-mobile is-phone',390,844)]:
   p.set_viewport_size({'width':w,'height':h}); seen=set(); folder=None
   for name,(bg,side,surface,fg,primary,accent,tertiary) in PALETTES.items():
    a=state('theme-light',name,'cn-protocol-light',extra); c=state('theme-dark',name,'cn-protocol-light',extra)
    assert a[:12]==c[:12] and (extra or a[12:]==c[12:]),(name,a,c)
    assert a[:5]==[rgb(bg),ink(primary,side),ink(accent,side),ink(tertiary,side),fg],(name,a)
    assert a[6]==rgb(ink(primary,side)) and a[8]==rgb(ink(accent,side)) and a[9]==rgb(bg),(name,a)
    assert 'data:image/svg+xml' in a[10] and (extra or 'polygon' in a[5]),(name,a)
    if not extra:assert a[11:] == ['0px','rgba(0, 0, 0, 0)','rgba(0, 0, 0, 0)'],(name,a)
    if folder is None:folder=a[7]
    assert a[7]==folder
    assert state('theme-light',name,'cn-protocol-follow',extra)==a
    assert a[0] not in seen;seen.add(a[0])
    print('PASS light + follow',name,w,flush=True)
   for name in DARKS:
    a=state('theme-dark',name,'cn-protocol-dark',extra); c=state('theme-light',name,'cn-protocol-dark',extra)
    # Native class may affect simulated native borders; compare palette and primary content.
    assert a[:7]==c[:7] and a[7:11]==c[7:11],(name,a,c)
    assert state('theme-dark',name,'cn-protocol-follow',extra)==a
    print('PASS dark + follow',name,w,flush=True)
   for name in PALETTES:
    a=state('theme-light',name,'cn-protocol-light cn-folder-palette-tactical',extra)
    assert a[7]!=folder
   print('PASS independent folder palette',w,flush=True)
  p.evaluate("()=>{document.body.style.setProperty('--cn-light-custom-workspace','#C9D0D9');document.body.style.setProperty('--cn-light-custom-primary','#8C2842');document.body.style.setProperty('--cn-light-custom-tertiary','#456789');document.body.style.setProperty('--cn-custom-primary','#123456')}")
  a=state('theme-dark','custom','cn-protocol-light');assert a[0]==rgb('#C9D0D9') and a[1]=='#8C2842' and a[3]=='#456789',a
  a=state('theme-light','custom','cn-protocol-dark');assert a[1]=='#123456',a
  p.evaluate("()=>document.body.removeAttribute('style')")
  a=state('theme-dark','light-titanium','');assert a[0]==rgb(PALETTES['default'][0]),a
  a=state('theme-dark','light-titanium','cn-protocol-follow');assert a[0]!=rgb(PALETTES['default'][0]),a
  print('PASS custom and legacy',flush=True)
  b.close()
if __name__=='__main__':main()
