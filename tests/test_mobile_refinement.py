"""Synthetic mobile styling; does not launch Obsidian or Android."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from test_hierarchy import HTML, prop
from test_native_disclosure import NATIVE
import argparse, zipfile
ROOT=Path(__file__).resolve().parents[1]
EXTRA='''<div class="mobile-navbar"><div class="clickable-icon">+</div></div><div class="menu"><div class="menu-item">Action</div></div><div class="workspace-leaf-content" data-type="empty"><div class="empty-state"><div class="empty-state-container"><div class="empty-state-action-list"><button>Stwórz nowy plik</button></div></div></div></div><div class="mobile-tab-switcher"><div class="mobile-tab-title">Long title</div></div>'''
def main():
 p=argparse.ArgumentParser();p.add_argument('--chromium',default=None);p.add_argument('--baseline',type=Path,required=True);a=p.parse_args()
 css=(ROOT/'theme.css').read_text(); old=zipfile.ZipFile(a.baseline).read('Cybernetic/theme.css').decode()
 fixture=HTML.replace('</style>',NATIVE+'</style>').replace('</body>',EXTRA+'</body>')
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox']); page=browser.new_page(viewport={'width':390,'height':844}); page.route('http**://**/*',lambda r:r.abort())
  def setup(sheet,cls):
   page.set_content(fixture);page.add_style_tag(content=sheet);page.evaluate('(c)=>document.body.className=c',cls);page.mouse.move(380,830)
  cases=0
  for w,h in [(320,568),(390,844),(844,390),(768,1024)]:
   page.set_viewport_size({'width':w,'height':h})
   for scheme in ['default','netrunner','custom']:
    setup(css,'theme-dark is-mobile is-phone cn-scheme-'+scheme)
    assert prop(page,'#control svg','mask-image')!='none'
    assert prop(page,'#control svg','width')=='16px'
    assert prop(page,'#file','width','::before')=='10px'
    assert prop(page,'#custom','mask-image')=='none'
    first=page.locator('#control svg').bounding_box();second=page.locator('#custom').bounding_box(); assert second['x']-first['x']-first['width']>=5.9
    assert prop(page,'.menu','clip-path')=='none'
    assert prop(page,'.mobile-navbar .clickable-icon','clip-path')=='none'
    assert prop(page,'.mobile-tab-title','white-space')=='normal'
    assert prop(page,'.empty-state-action-list button','min-height')=='44px'
    cases+=1
  for cls in ['theme-dark is-mobile is-phone cn-mobile-classic','theme-dark is-mobile is-phone cn-interface-minimal']:
   setup(css,cls); assert prop(page,'#control svg','mask-image')=='none'
  for cls in ['theme-dark','theme-dark cn-interface-minimal','theme-dark cn-interface-full-hud']:
   keys=[('#control svg','mask-image',None),('#control svg','width',None),('#file','width','::before'),('#folder','background-color',None),('.menu','clip-path',None),('.empty-state-container','margin-top',None)]
   setup(old,cls); values=[prop(page,*k) for k in keys];setup(css,cls);assert values==[prop(page,*k) for k in keys]
  print(f'PASS {cases} mobile fixture configurations; 2 opt-outs; 3 desktop comparisons');browser.close()
if __name__=='__main__':main()
