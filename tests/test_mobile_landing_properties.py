"""Synthetic geometry regression; native Obsidian/Android is not launched."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import argparse, zipfile
ROOT=Path(__file__).resolve().parents[1]
HTML='''<!doctype html><meta charset="utf-8"><style>
body{margin:0;--font-interface: sans-serif}.workspace-leaf-content[data-type="empty"]{height:100vh}.empty-state{height:100%;display:flex;flex-direction:column}.empty-state-container{width:100%;}.metadata-properties-heading{display:block;position:relative}.collapse-indicator{position:absolute;left:-18px;top:0;display:block;width:18px;height:24px}.metadata-properties-title{display:block;line-height:24px}.collapse-indicator svg{width:14px;height:14px}
</style><body><div class="workspace-leaf-content" data-type="empty"><div class="empty-state"><div class="empty-state-container"><div class="empty-state-action-list"><button>Stwórz nowy plik</button><button>Przejdź do pliku</button><button>Zamknij</button></div></div></div></div><div class="workspace-leaf-content" data-type="markdown"><div class="markdown-preview-view"><div class="metadata-container is-collapsed"><div class="metadata-properties-heading"><div class="collapse-indicator"><svg viewBox="0 0 16 16"><path d="M4 3L10 8L4 13"/></svg></div><div class="metadata-properties-title">ATRYBUTY</div></div></div></div></div><div class="workspace-leaf-content" data-type="markdown"><div class="markdown-source-view is-live-preview"><div class="metadata-container"><div class="metadata-properties-heading"><div class="metadata-properties-title"><span class="collapse-indicator"><svg viewBox="0 0 16 16"><path d="M4 3L10 8L4 13"/></svg></span><span class="title-label">ATRYBUTY</span></div></div></div></div></div></body>'''
def main():
 p=argparse.ArgumentParser();p.add_argument('--chromium',default=None);p.add_argument('--baseline',required=True,type=Path);a=p.parse_args()
 new=(ROOT/'theme.css').read_text(); old=zipfile.ZipFile(a.baseline).read('Cybernetic/theme.css').decode()
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox']);page=b.new_page();page.route('http**://**/*',lambda r:r.abort())
  def setup(css,cl):
   page.set_content(HTML);page.add_style_tag(content=css);page.evaluate('(c)=>document.body.className=c',cl)
  def geometry():
   return page.evaluate('''()=>{let q=s=>document.querySelector(s), rect=e=>{let r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}, cs=e=>getComputedStyle(e);return [rect(q('.empty-state-container')),cs(q('.empty-state')).paddingTop,...Array.from(document.querySelectorAll('.metadata-properties-heading')).map(h=>[rect(h),rect(h.querySelector('.collapse-indicator')),rect(h.querySelector('.title-label')||h.querySelector('.metadata-properties-title')),cs(h).display])] }''')
  cases=0
  for w,h in [(320,568),(390,844),(430,932),(844,390),(768,1024)]:
   page.set_viewport_size({'width':w,'height':h})
   for cl in ['theme-dark is-mobile is-phone','theme-dark is-mobile is-phone cn-mobile-compact','theme-dark is-mobile is-tablet']:
    setup(old,cl);prev=geometry();setup(new,cl);g=geometry()
    if h>500: assert g[0][1]>prev[0][1]+10,(w,h,prev[0],g[0]); assert 56<=float(g[1][:-2])<=112
    else: assert g[1]=='12px'
    for heading,arrow,title,display in g[2:]:
     assert display=='flex';assert abs((arrow[1]+arrow[3]/2)-(title[1]+title[3]/2))<=1.5,(heading,arrow,title);assert title[0]>=arrow[0]+arrow[2]+7;assert arrow[0]>=heading[0]+7
    cases+=1
  page.set_viewport_size({'width':1280,'height':900})
  for cl in ['theme-dark','theme-dark is-mobile is-phone cn-mobile-classic','theme-dark is-mobile is-phone cybernetic-interface-classic']:
   setup(old,cl);g=geometry();setup(new,cl);assert g==geometry(),cl
  print(f'PASS {cases} mobile layouts; 3 unchanged desktop/opt-out layouts');b.close()
if __name__=='__main__':main()
