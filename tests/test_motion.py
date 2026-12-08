"""Synthetic motion and opt-out checks; not a native Obsidian test."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import argparse, zipfile
ROOT=Path(__file__).resolve().parents[1]
HTML='''<!doctype html><meta charset=utf-8><style>body{margin:0}.nav-folder-title{display:flex;align-items:center}.collapse-icon{display:flex;align-items:center}.empty-state{height:600px}.empty-state-container{display:flex;flex-direction:column}.empty-state-action-list{display:flex;flex-direction:column}.mobile-navbar-action{display:block;width:44px;height:44px}</style><body><div class="workspace-leaf-content" data-type="file-explorer"><div class="nav-files-container"><div><div class="nav-folder is-collapsed" id="folder"><div class="nav-folder-title"><div class="collapse-icon" id="sector"><svg class="svg-icon" viewBox="0 0 16 16"><path d="M4 3L11 8 4 13"/></svg></div><span class="iconize-icon" id="icon">X</span><span class="nav-folder-title-content">Folder</span></div><div class="nav-folder-children">Child</div></div></div></div></div><div class="workspace-leaf-content" data-type="empty"><div class="empty-state"><div class="empty-state-container" id="brand"><div class="empty-state-action-list" id="actions"><button class="empty-state-action" id="button">New note</button></div></div></div></div><div class="mobile-navbar"><div class="mobile-navbar-action" id="nav">+</div><div class="mobile-navbar-action" id="disabled" aria-disabled="true">-</div></div><div class="menu" id="menu">Menu</div><div class="modal" id="modal">Modal</div></body>'''
def main():
 p=argparse.ArgumentParser();p.add_argument('--chromium',default=None);p.add_argument('--baseline',required=True,type=Path);a=p.parse_args()
 css=(ROOT/'theme.css').read_text();old=zipfile.ZipFile(a.baseline).read('Cybernetic/theme.css').decode()
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844});page.route('http**://**/*',lambda r:r.abort())
  def setup(cl,stylesheet=css,reduce='no-preference'):
   page.emulate_media(reduced_motion=reduce);page.set_content(HTML);page.add_style_tag(content=stylesheet);page.evaluate('(c)=>document.body.className=c',cl)
  def prop(sel,k,pseudo=None):return page.locator(sel).evaluate('(e,a)=>getComputedStyle(e,a[1]).getPropertyValue(a[0]).trim()',[k,pseudo])
  def geom():return page.evaluate('''()=>['#sector','#icon','#brand','#button','#nav'].map(s=>{let r=document.querySelector(s).getBoundingClientRect();return [r.x,r.y,r.width,r.height]})''')
  n=0
  for mobile in ['', ' is-mobile is-phone']:
   for speed,f in [('normal',1),('fast',.7),('slow',1.5)]:
    cl='theme-dark'+mobile+' cn-motion-'+speed;setup(cl)
    assert prop('#brand','animation-name','::before')=='cn-motion-brand'
    assert abs(float(prop('#brand','animation-duration','::before').removesuffix('s'))-.82*f)<.001
    assert prop('#menu','animation-name')=='cn-motion-menu'
    assert prop('#sector','opacity','::after')=='0'
    assert prop('#sector','width','::after')==('16px' if mobile else '18px')
    page.locator('#folder').evaluate("e=>e.classList.remove('is-collapsed')")
    page.wait_for_timeout(45)
    v=float(prop('#sector','opacity','::after'));assert 0<v<1,(cl,v)
    page.wait_for_timeout(410);assert prop('#sector','opacity','::after')=='1'
    page.locator('#folder').evaluate("e=>e.classList.add('is-collapsed')")
    page.wait_for_timeout(410);assert prop('#sector','opacity','::after')=='0'
    if mobile:
     page.locator('#nav').evaluate("e=>e.classList.add('mobile-tap')");page.wait_for_timeout(260);assert prop('#nav','scale')=='0.96'
     page.locator('#disabled').evaluate("e=>e.classList.add('mobile-tap')");assert prop('#disabled','scale')=='none'
    n+=1
  for cl,reduce in [('theme-dark cn-motion-off','no-preference'),('theme-dark','reduce'),('theme-dark cn-interface-minimal','no-preference'),('theme-dark cybernetic-interface-classic','no-preference'),('theme-dark is-mobile cn-mobile-classic','no-preference')]:
   setup(cl,reduce=reduce);assert 'cn-motion' not in prop('#brand','animation-name','::before');assert 'cn-motion' not in prop('#menu','animation-name');assert prop('#sector','content','::after') in ('none','normal');n+=1
  for group,selector,pseudo in [('boot','#brand','::before'),('panels','#menu',None),('buttons','#sector','::after')]:
   setup('theme-dark cn-motion-'+group+'-off');assert 'cn-motion' not in prop(selector,'animation-name',pseudo)
   if group=='buttons':assert prop(selector,'content',pseudo) in ('none','normal')
   n+=1
  for cl in ['theme-dark','theme-dark is-mobile is-phone']:
   setup(cl,old);page.evaluate('()=>document.fonts.ready');before=geom();setup(cl);page.evaluate('()=>document.fonts.ready');page.wait_for_timeout(1100);after=geom();assert all(abs(x-y)<.2 for a,z in zip(before,after) for x,y in zip(a,z)),(cl,before,after);n+=1
  # Test actual interpolated paint, not merely the existence of a transition.
  setup('theme-dark is-mobile is-phone')
  page.wait_for_timeout(1100)
  for selector,token in [('#nav','--cn-button-frame'),('#button','--cn-shape-frame')]:
   el=page.locator(selector)
   start=prop(selector,token)
   start_paint=prop(selector,'background-image')
   el.evaluate("e=>e.classList.add('mobile-tap')")
   page.wait_for_timeout(70)
   middle=prop(selector,token);middle_paint=prop(selector,'background-image')
   page.wait_for_timeout(300)
   end=prop(selector,token);end_paint=prop(selector,'background-image')
   assert start!=middle and middle!=end and start!=end,(selector,start,middle,end)
   assert start_paint!=middle_paint and middle_paint!=end_paint,(selector,'paint did not interpolate')
   el.evaluate("e=>e.classList.remove('mobile-tap')")
   page.wait_for_timeout(300)
   assert prop(selector,token)==start,(selector,'failed to restore color')
   n+=1
  b.close();print(f'PASS {n} motion, preference, opt-out, layout and paint configurations')
if __name__=='__main__':main()
