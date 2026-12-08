"""Light preset and dark isolation checks on synthetic Chromium fixture."""
from pathlib import Path
import sys, zipfile
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from build_light import PALETTES, ink, contrast, FOLDERS, lum
from build import ROOT
from test_regression import SNAPSHOT

def main():
 old=Path(sys.argv[1]) if len(sys.argv)>1 else None
 current=(ROOT/'theme.css').read_text(); fixture=(ROOT/'tests/fixture.html').read_text()
 # Native root/children and icon markup representative of both explorer layouts.
 fixture=fixture.replace('<span class="nav-folder-title-content">01-OTCHŁAŃ</span>', '<div class="tree-item-icon collapse-icon"><svg class="svg-icon" width="16" height="16"></svg></div><span class="nav-folder-title-content">01-OTCHŁAŃ</span>')
 fixture=fixture.replace('<div class="nav-file-title is-active">Rust</div>', '<div class="nav-file-title is-active"><span class="nav-file-title-content">Rust</span></div>')
 fixture=fixture.replace('</div></body>', '<div class="menu"><div class="menu-item mod-warning selected"><span class="menu-item-icon">×</span><span class="menu-item-title">Delete</span></div></div></div></body>')
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
  p=browser.new_page(reduced_motion='reduce');p.route('http**://**/*',lambda r:r.abort());p.set_content(fixture);p.add_style_tag(content=current)
  for preset,(bg,side,surface,ink_color,red,cyan,tertiary) in PALETTES.items():
   for width,height,extra in [(1280,900,''),(390,844,'is-mobile is-phone'),(320,568,'is-mobile is-phone'),(768,1024,'is-mobile is-tablet')]:
    p.set_viewport_size({'width':width,'height':height});p.evaluate('(c)=>document.body.className=c','theme-light cn-protocol-light cn-scheme-'+preset+' '+extra)
    p.evaluate('()=>document.fonts.ready');p.wait_for_timeout(120)
    result=p.evaluate('''() => {let g=(s,k,p=null)=>getComputedStyle(document.querySelector(s),p).getPropertyValue(k).trim();return {bg:g('body','background-color'), ink:g('.markdown-preview-view','color'), title:g('.inline-title','color'), accent:g('body','--cybr-s0'),logo:g('body','--cn-landing-logo'),folder:g('.nav-folder.tree-item','--folder-color'),graph:g('.graph-view.color-fill','color'),canvas:g('.canvas-wrapper','background-color'),properties:g('.metadata-container','background-color'),selected:g('.nav-file-title.is-active','color'),header:g('.nav-header','color'),menu:g('.menu-item.mod-warning','color'),wallpaper:g('body','background-image','::before')}}''')
    rgb=lambda h:'rgb('+', '.join(str(int(h[i:i+2],16)) for i in [1,3,5])+')'
    assert result['bg']==rgb(bg),(preset,result)
    assert result['ink']==rgb(ink_color),(preset,result)
    assert result['title']==rgb(ink(red,side)),(preset,result)
    assert result['accent'].lower()==ink(cyan,side).lower(),(preset,result)
    assert result['graph']==rgb(ink(cyan,side)),(preset,result)
    assert result['canvas']==rgb(bg),(preset,result)
    assert result['wallpaper']=='none',(preset,result)
    assert result['folder'].lower()==ink(FOLDERS[0],min((v[1] for v in PALETTES.values()),key=lum)).lower(),(preset,result)
    assert result['selected']==rgb('#F1F4F7'),(preset,result)
    assert 'data:image/svg+xml' in result['logo']
    for c in [red,cyan,tertiary,*FOLDERS]:assert contrast(ink(c,side),side)>=4.5
    print('PASS',preset,width,height,flush=True)
  p.evaluate("()=>{document.body.className='theme-light cn-protocol-light cn-scheme-custom';document.body.style.setProperty('--cn-light-custom-workspace','#C9D0D9');document.body.style.setProperty('--cn-light-custom-primary','#8C2842');}")
  p.wait_for_timeout(120);assert p.locator('body').evaluate("el=>getComputedStyle(el).backgroundColor")=='rgb(201, 208, 217)'
  assert p.locator('.inline-title').first.evaluate("el=>getComputedStyle(el).color")=='rgb(140, 40, 66)'
  print('PASS custom pickers')
  p.evaluate("()=>document.body.removeAttribute('style')")
  if old:
   with zipfile.ZipFile(old) as z: previous=z.read('Cybernetic/theme.css').decode()
   prev=browser.new_page(reduced_motion='reduce');prev.route('http**://**/*',lambda r:r.abort());prev.set_content(fixture);prev.add_style_tag(content=previous)
   for scheme in ['default','netrunner','arasaka','militech','cyber-goth','ghost','amber-terminal','white-protocol','custom']:
    for extra,w,h in [('',1280,900),('is-mobile is-phone',390,844)]:
     classes=f'theme-dark cybernetic-wp-local cn-scheme-{scheme} {extra}'
     for page,cl in [(prev,classes),(p,classes+' cn-light-arctic')]:
      page.set_viewport_size({'width':w,'height':h});page.evaluate('(c)=>document.body.className=c',cl);page.evaluate('()=>document.fonts.ready');page.wait_for_timeout(120)
     a,b=[page.evaluate(SNAPSHOT) for page in [prev,p]]
     # body className intentionally differs; all computed properties must match.
     for x,y in zip(a,b):
      assert x[0]==y[0] and x[2:]==y[2:],(scheme,extra,x[:2],[(i,k,x[i][k],y[i][k]) for i in (2,3,4) for k in x[i] if x[i][k]!=y[i][k]][:6])
     print('PASS dark isolation',scheme,w,flush=True)
  browser.close()
if __name__=='__main__':main()
