"""Synthetic browser checks for final polish; no native Obsidian runtime."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import argparse
ROOT=Path(__file__).resolve().parents[1]
HTML='''<!doctype html><style>
body{margin:0}.nav-file-title{display:flex;align-items:center;width:240px;height:30px}.metadata-properties-heading{position:relative;display:block}.collapse-indicator{position:absolute;left:-18px;top:0;width:18px;height:24px}.metadata-properties-title{display:block;line-height:24px}.inline-title{font-size:30px}.metadata-container{width:300px}
</style><body><div class="workspace-leaf-content" data-type="file-explorer"><div class="nav-files-container"><div><div class="nav-file tree-item" style="--folder-color:orange"><div class="nav-file-title" id="root"><span>Root</span></div></div><div class="nav-folder" style="--folder-color:#f2a65a"><div class="nav-folder-children"><div class="nav-file"><div class="nav-file-title" id="nested">Nested</div></div></div></div><div class="nav-folder mod-root"><div class="nav-folder-children"><div class="nav-file" style="--folder-color:orange"><div class="nav-file-title" id="root2">Root2</div></div></div></div></div></div></div><div class="workspace-leaf-content" data-type="markdown"><div class="markdown-preview-view"><div id="title" class="inline-title" contenteditable="true">PANDEMONIUM</div><div class="metadata-container is-collapsed" id="metadata"><div class="metadata-properties-heading" id="heading"><div class="collapse-indicator" id="arrow">›</div><div class="metadata-properties-title" id="properties">PROPERTIES</div></div></div><div class="markdown-embed"><div class="inline-title" id="embed">Embedded</div></div><p id="content">Ordinary content</p></div><div class="markdown-source-view is-live-preview"><div class="metadata-container"><div class="metadata-properties-heading" id="heading2"><div class="metadata-properties-title"><span class="collapse-indicator" id="arrow2">›</span><span id="label2">PROPERTIES</span></div></div></div></div></div></body>'''
def main():
 p=argparse.ArgumentParser();p.add_argument('--chromium',default=None);a=p.parse_args();css=(ROOT/'theme.css').read_text()
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox']);page=b.new_page(viewport={'width':1000,'height':900});page.route('http**://**/*',lambda r:r.abort())
  def setup(cl,reduce='no-preference'):
   page.emulate_media(reduced_motion=reduce);page.set_content(HTML);page.add_style_tag(content=css);page.evaluate('(c)=>document.body.className=c',cl);page.mouse.move(950,850)
  def prop(sel,k,pseudo=None):return page.locator(sel).evaluate('(e,a)=>getComputedStyle(e,a[1]).getPropertyValue(a[0]).trim()',[k,pseudo])
  def rect(sel):return page.locator(sel).evaluate('e=>{let r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}')
  n=0
  for mobile in ['',' is-mobile is-phone']:
   setup('theme-dark'+mobile+' cn-motion-off')
   for s in ['#root','#root2']:
    assert prop(s,'background-color','::before') == page.locator(s).evaluate("e=>{let x=document.createElement('span');x.style.color='var(--cn-ui-accent)';e.append(x);let c=getComputedStyle(x).color;x.remove();return c}"),s
    page.locator(s).evaluate("e=>e.classList.add('is-active')")
    assert prop(s,'background-color','::before')==prop(s,'color'),s
   assert prop('#nested','background-color','::before')=='rgb(242, 166, 90)'
   page.locator('#nested').evaluate("e=>e.classList.add('is-active')");assert prop('#nested','background-color','::before')==prop('#nested','color')
   for head,arr,label in [('#heading','#arrow','#properties'),('#heading2','#arrow2','#label2')]:
    h,r,l=rect(head),rect(arr),rect(label)
    assert r[0]>=h[0]+7 and l[0]>=r[0]+r[2]+7,(head,h,r,l)
    assert abs(r[1]+r[3]/2-l[1]-l[3]/2)<2,(head,r,l)
   assert prop('#metadata','content','::after')=='"CONTENT //"'
   n+=1
   for freq,period in [('rare',32),('normal-frequency',16),('often',8)]:
    for intensity,shift in [('subtle','.75px'),('normal-intensity','1.5px'),('strong','3px')]:
     setup('theme-dark'+mobile+' cn-glitch-'+freq+' cn-glitch-'+intensity)
     assert prop('#title','animation-duration')==str(period)+'s'
     assert float(prop('#title','--cn-glitch-shift').removesuffix('px'))==float(shift.removesuffix('px'))
     assert prop('#content','animation-name')=='none' and prop('#embed','animation-name')=='none'
     assert prop('#metadata','content','::after')=='"CONTENT //"'
     # Seek directly into the burst, and ensure the following idle frame restores the original paint.
     page.locator('#title').evaluate('(e,p)=>{let a=e.getAnimations()[0];a.pause();a.currentTime=p*.8*1000-200}',period)
     assert prop('#title','text-shadow')!='none' and prop('#title','translate') not in ('none','0px','0px 0px'),(freq,intensity,prop('#title','text-shadow'))
     page.locator('#title').evaluate('(e,p)=>{e.getAnimations()[0].currentTime=p*.8*1000+100}',period)
     assert prop('#title','translate') in ('none','0px','0px 0px') and (prop('#title','text-shadow')=='none' or prop('#title','text-shadow').count('/ 0)')==2),(freq,intensity,prop('#title','text-shadow'),prop('#title','translate'))
     page.locator('#title').focus();assert prop('#title','animation-name')=='none';assert prop('#title','translate')=='none'
     n+=1
  for cl,reduce in [('cn-motion-off','no-preference'),('cn-motion-text-off','no-preference'),('cn-interface-minimal','no-preference'),('cybernetic-interface-classic','no-preference'),('cn-document-interface-classic','no-preference'),('cybernetic-plain-document','no-preference'),('is-mobile cn-mobile-classic','no-preference'),('','reduce')]:
   setup('theme-dark '+cl,reduce);assert prop('#title','animation-name')=='none',(cl,reduce);n+=1
  print(f'PASS {n} final-polish configurations');b.close()
if __name__=='__main__':main()
