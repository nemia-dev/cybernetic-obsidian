"""Synthetic mobile shape regression. Does not launch Obsidian or a phone."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import argparse, zipfile
ROOT=Path(__file__).resolve().parents[1]
HTML='''<!doctype html><meta charset="utf-8"><style>
body{margin:0;--font-interface:sans-serif}.view-header,.mobile-navbar,.nav-buttons-container,.mobile-tab-switcher-footer{display:flex;align-items:center;min-height:44px;width:100%;}.clickable-icon{flex:0 0 44px;min-height:44px}.workspace-drawer-tab-select,.workspace-drawer-active-tab-header{min-height:44px}.empty-state{display:flex;flex-direction:column}.empty-state-action-list button{display:block;width:100%}.mobile-tab-preview{width:140px;height:180px;border:2px solid red;position:relative}.mobile-tab-preview-embed{position:absolute;inset:0}.metadata-properties-heading{display:block}.collapse-indicator{position:absolute;left:-18px;top:0;width:18px;height:24px}.metadata-properties-title{line-height:24px}.menu{position:relative;width:90%;height:100px;overflow:auto}.nav-files-container{min-height:60px}
</style><body><div class="view-header"><button class="clickable-icon">☰</button><button class="view-action">⋮</button></div><div class="mobile-navbar"><button class="clickable-icon">+</button></div><div class="workspace-drawer"><div class="workspace-leaf-content" data-type="file-explorer"><div class="nav-files-container"></div></div><div class="nav-buttons-container"><button class="clickable-icon">+</button></div><div class="workspace-drawer-tab-select">Przeglądarka plików</div></div><div class="workspace-leaf-content" data-type="empty"><div class="empty-state"><div class="empty-state-container"><div class="empty-state-action-list"><button>Stwórz nowy plik</button><button>Przejdź do pliku</button></div></div></div></div><div class="workspace-leaf-content" data-type="markdown"><div class="markdown-preview-view"><div class="metadata-container is-collapsed"><div class="metadata-properties-heading"><div class="collapse-indicator">›</div><div class="metadata-properties-title">ATRYBUTY</div></div></div></div></div><div class="menu"><div class="menu-item">Action</div><div class="menu-item">Second</div><div class="menu-item">Third</div></div><div class="mobile-tab-switcher"><div class="mobile-tab-preview is-active"><div class="mobile-tab-preview-embed">Preview</div></div><div class="mobile-tab-switcher-footer">Zrobione</div></div></body>'''
SELECTORS=['.view-header .clickable-icon','.mobile-navbar','.nav-buttons-container','.workspace-drawer-tab-select','.empty-state-action-list button','.metadata-container','.menu','.mobile-tab-preview','.mobile-tab-switcher-footer']
def main():
 p=argparse.ArgumentParser();p.add_argument('--chromium',default=None);p.add_argument('--baseline',required=True,type=Path);a=p.parse_args()
 new=(ROOT/'theme.css').read_text();old=zipfile.ZipFile(a.baseline).read('Cybernetic/theme.css').decode()
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox']);page=b.new_page();page.route('http**://**/*',lambda r:r.abort())
  def setup(css,cl):
   page.set_content(HTML);page.add_style_tag(content=css);page.evaluate('(c)=>document.body.className=c',cl);page.evaluate('()=>document.fonts.ready')
  def snapshot():
   return page.evaluate('''ss=>ss.map(s=>{let e=document.querySelector(s),c=getComputedStyle(e),r=e.getBoundingClientRect();return {size:[r.x,r.y,r.width,r.height],paint:c.backgroundImage,clip:c.clipPath,overflow:c.overflowY,bg:c.backgroundColor,pad:c.paddingTop,frame:c.getPropertyValue('--cn-shape-frame').trim()}})''',SELECTORS)
  count=0
  for w,h in [(320,568),(390,844),(430,932),(844,390),(768,1024)]:
   page.set_viewport_size({'width':w,'height':h})
   for cl in ['theme-dark is-mobile is-phone','theme-dark is-mobile is-phone cn-mobile-compact cn-scheme-netrunner','theme-dark is-mobile is-tablet cn-scheme-custom']:
    setup(old,cl);prev=snapshot();setup(new,cl);cur=snapshot()
    for i,(before,after) in enumerate(zip(prev,cur)):
     assert after['paint']!='none',(SELECTORS[i],cl,after)
     assert all(abs(x-y)<=.1 for x,y in zip(before['size'],after['size'])),(SELECTORS[i],before['size'],after['size'])
     assert before['overflow']==after['overflow'],SELECTORS[i]
    for i in [0,4,5,6]:assert cur[i]['clip']=='none',(SELECTORS[i],cur[i]['clip'])
    assert cur[7]['clip'].startswith('polygon(')
    assert 'linear-gradient' in page.locator('.nav-files-container').evaluate("e=>getComputedStyle(e,'::before').backgroundImage")
    assert page.locator('.metadata-container').evaluate("e=>getComputedStyle(e,'::after').content")=='"CONTENT //"'
    assert '6px 6px' in page.locator('.metadata-container').evaluate("e=>getComputedStyle(e,'::after').backgroundSize")
    preview=page.locator('.mobile-tab-preview');active=preview.evaluate('e=>getComputedStyle(e).backgroundImage');preview.evaluate("e=>e.classList.remove('is-active')");assert active!=preview.evaluate('e=>getComputedStyle(e).backgroundImage')
    assert page.locator('.menu').evaluate('e=>e.scrollHeight>e.clientHeight')
    count+=1
  for cl in ['theme-dark','theme-dark cn-interface-full-hud','theme-dark is-mobile is-phone cn-mobile-classic','theme-dark is-mobile is-phone cybernetic-interface-classic','theme-dark is-mobile is-phone cn-interface-minimal']:
   setup(old,cl);prev=snapshot();setup(new,cl);assert prev==snapshot(),cl
  print(f'PASS {count} mobile shape configurations, 5 unchanged desktop/opt-out cases');b.close()
if __name__=='__main__':main()
