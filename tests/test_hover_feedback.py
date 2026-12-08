"""Synthetic Chromium checks for desktop hover and Advanced Tables press feedback."""
from pathlib import Path
import argparse, zipfile
from playwright.sync_api import sync_playwright
from test_folder_palettes import fixture
ROOT=Path(__file__).resolve().parents[1]
TOOLBAR='''<div style="position:fixed;top:20px;left:500px;width:200px" data-type="advanced-tables-toolbar"><button id="table" class="nav-action-button"><svg class="svg-icon" style="color:red" viewBox="0 0 16 16"><path stroke="currentColor" d="M2 5H14"/></svg></button><button id="disabled" class="nav-action-button" disabled>Disabled</button></div><div class="view-header" style="position:fixed;top:140px;left:500px;width:200px"><button class="clickable-icon" id="native">+</button></div>'''
HTML=fixture(False).replace('</body>',TOOLBAR+'</body>')
SCHEMES=['default','netrunner','arasaka','militech','cyber-goth','ghost','amber-terminal','white-protocol']
def main():
 p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('--chromium',default=None);a=p.parse_args()
 old=zipfile.ZipFile(a.baseline).read('Cybernetic/theme.css').decode();new=(ROOT/'theme.css').read_text()
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox']);pages=[b.new_page(viewport={'width':1000,'height':1000},reduced_motion='reduce') for _ in range(2)]
  for page,style in zip(pages,[old,new]):
   page.set_content(HTML);page.add_style_tag(content=style);page.mouse.move(950,950);page.evaluate('()=>document.fonts.ready')
  before,after=pages
  def prop(page,sel,key):return page.locator(sel).evaluate('(e,k)=>getComputedStyle(e).getPropertyValue(k).trim()',key)
  def color(page,sel,token):return page.locator(sel).evaluate('''(e,t)=>{const probe=document.createElement('span');probe.style.color=`var(${t})`;e.appendChild(probe);let c=getComputedStyle(probe).color;probe.remove();return c}''',token)
  def state(page,sel):return [prop(page,sel,k) for k in ['color','background-color','box-shadow','clip-path','width','height','padding-left','padding-right','font-weight']]
  n=0
  for mode in ['dark','light']:
   for scheme in SCHEMES:
    cl=f'theme-dark cn-protocol-{mode} cn-scheme-{scheme}'
    for page in pages:
     page.mouse.move(950,950);page.evaluate('(c)=>document.body.className=c',cl)
    after.wait_for_timeout(400)
    rest=state(after,'#row2');assert rest==state(before,'#row2'),(cl,'rest',rest,state(before,'#row2'))
    accent=color(after,'#row2','--folder-color')
    after.locator('#row2').hover()
    assert prop(after,'#row2','color')==accent,(cl,'row',prop(after,'#row2','color'),accent)
    for sel in ['#label2','#count2','#row2 .collapse-icon svg']:
     assert prop(after,sel,'color')==accent,(cl,sel,prop(after,sel,'color'),accent)
    assert prop(after,'#row2','background-color')!=rest[1] and prop(after,'#row2','background-color')!=accent
    assert state(after,'#row2')[3:]==rest[3:],(cl,'geometry',state(after,'#row2'),rest)
    after.mouse.move(950,950);after.wait_for_timeout(300);assert state(after,'#row2')==rest
    after.locator('#table').hover();pa=color(after,'#table','--cn-pl-accent')
    assert prop(after,'#table','color')==pa and prop(after,'#table svg','color')==pa,(cl,'table hover')
    assert prop(after,'#table','background-color')!=pa
    after.mouse.down()
    after.wait_for_timeout(300)
    assert prop(after,'#table','background-color')==pa,(cl,'press bg',prop(after,'#table','background-color'),pa)
    assert prop(after,'#table svg','color')==color(after,'#table','--cn-hover-on-accent'),(cl,'press ink')
    after.mouse.up();after.mouse.move(950,950)
    after.locator('#native').hover();assert prop(after,'#native','color')==color(after,'#native','--cn-ui-accent')
    n+=1
  for cls,sel in [('cybernetic-interface-classic','#row2'),('cn-interface-minimal','#row2'),('cn-plugins-classic','#table'),('is-mobile is-phone cn-mobile-classic','#row2'),('is-mobile is-phone','#row2')]:
   for page in pages:
    page.mouse.move(950,950);page.evaluate('(c)=>document.body.className=c','theme-dark '+cls);page.locator(sel).hover()
   after.wait_for_timeout(400)
   assert state(before,sel)==state(after,sel),(cls,sel,state(before,sel),state(after,sel));n+=1
  b.close();print(f'PASS {n} hover and opt-out configurations')
if __name__=='__main__':main()
