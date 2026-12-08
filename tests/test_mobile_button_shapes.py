"""Synthetic raised phone header and native navbar action regression."""
from pathlib import Path
import argparse, zipfile
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
HTML='''<!doctype html><meta charset="utf-8"><style>
body{margin:0}.view-header,.mobile-navbar-actions,.nav-buttons-container{display:flex;align-items:center;justify-content:space-between}.mod-raised{display:flex;background-color:#17232b;border-radius:20px}.view-header-icon,.view-action,.mobile-navbar-action,.workspace-drawer-header-icon,.nav-action-button{display:flex;align-items:center;justify-content:center;min-height:44px;min-width:44px;box-sizing:border-box}.view-header-title{flex:1;text-align:center}.mobile-navbar-action[aria-disabled=true]{opacity:.4}
</style><body><div class="view-header"><div class="mod-raised" id="left"><div class="view-header-icon clickable-icon">☰</div></div><div class="view-header-title">Nowa karta</div><div class="mod-raised" id="right"><div class="view-action clickable-icon">▤</div><div class="view-action clickable-icon">⋮</div></div></div><div class="view-header"><div class="view-header-icon" id="standalone">☰</div><div class="view-action" id="overflow">⋮</div></div><div class="mobile-navbar"><div class="mobile-navbar-actions"><div class="mobile-navbar-action" aria-disabled="true" id="disabled">‹</div><div class="mobile-navbar-action" id="nav">+</div><div class="mobile-navbar-action">☰</div></div></div><div class="workspace-drawer"><div class="workspace-drawer-header-icon" id="settings">⚙</div><div class="nav-buttons-container"><div class="nav-action-button" id="drawer">+</div></div></div><div class="workspace-leaf-content" data-type="empty"><div class="empty-state-action-list"><button id="landing">New note</button></div></div></body>'''
SEL=['#left','#right','#left .clickable-icon','#right .view-action','#standalone','#overflow','#nav','#disabled','#settings','#drawer','#landing','.mobile-navbar']
def main():
 p=argparse.ArgumentParser();p.add_argument('--chromium',default=None);p.add_argument('--baseline',required=True,type=Path);a=p.parse_args()
 new=(ROOT/'theme.css').read_text();old=zipfile.ZipFile(a.baseline).read('Cybernetic/theme.css').decode()
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox']);page=b.new_page();page.route('http**://**/*',lambda r:r.abort())
  def setup(css,cl):
   page.set_content(HTML);page.add_style_tag(content=css);page.evaluate('(c)=>document.body.className=c',cl);page.evaluate('()=>document.fonts.ready')
  def snap():
   return page.evaluate('''ss=>ss.map(s=>{let e=document.querySelector(s),c=getComputedStyle(e),r=e.getBoundingClientRect();return {size:[r.x,r.y,r.width,r.height],paint:c.backgroundImage,clip:c.clipPath,bg:c.backgroundColor,frame:c.getPropertyValue('--cn-button-frame').trim(),opacity:c.opacity}})''',SEL)
  count=0
  for w,h in [(320,568),(390,844),(430,932),(844,390),(768,1024)]:
   page.set_viewport_size({'width':w,'height':h})
   for cl in ['theme-dark is-mobile is-phone','theme-dark is-mobile is-phone cn-mobile-compact cn-scheme-netrunner','theme-dark is-mobile is-tablet cn-scheme-custom']:
    setup(old,cl);prev=snap();setup(new,cl);cur=snap()
    for i,(before,after) in enumerate(zip(prev,cur)):
     assert all(abs(x-y)<=.1 for x,y in zip(before['size'],after['size'])),(SEL[i],before['size'],after['size'])
    for i in [0,1,4,5,6,8,9]:
     assert cur[i]['paint'].count('linear-gradient')==9,(SEL[i],cur[i]);assert cur[i]['clip']=='none'
    for i in [2,3]:assert cur[i]['paint']=='none' and cur[i]['bg']=='rgba(0, 0, 0, 0)',(SEL[i],cur[i])
    assert cur[7]['frame']=='transparent' and cur[7]['opacity']==prev[7]['opacity']
    assert cur[10:]==prev[10:]
    for s in ['#nav','#right .view-action','#drawer']:
     locator=page.locator(s).first
     locator.evaluate("e=>e.classList.add('mobile-tap')")
     owner=page.locator('#right') if s.startswith('#right') else locator
     assert owner.evaluate("e=>getComputedStyle(e).getPropertyValue('--cn-button-frame').trim()") not in ('','transparent')
     locator.evaluate("e=>e.classList.remove('mobile-tap')")
    count+=1
  for cl in ['theme-dark','theme-dark is-mobile is-phone cn-mobile-classic','theme-dark is-mobile is-phone cybernetic-interface-classic','theme-dark is-mobile is-phone cn-interface-minimal']:
   setup(old,cl);prev=snap();setup(new,cl);assert prev==snap(),cl
  print(f'PASS {count} mobile configurations and 4 unchanged desktop/opt-out cases');b.close()
if __name__=='__main__':main()
