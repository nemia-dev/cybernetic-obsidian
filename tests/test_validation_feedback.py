"""Synthetic native validation tooltip contrast, both protocols and native modes."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import re

ROOT=Path(__file__).resolve().parents[1]
SCHEMES=['default','netrunner','arasaka','militech','cyber-goth','ghost','amber-terminal','white-protocol','custom']

def contrast(a,b):
 def lum(c):
  vals=[int(x)/255 for x in re.findall(r'\d+',c)[:3]]
  return sum(w*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x,w in zip(vals,[.2126,.7152,.0722]))
 x,y=sorted((lum(a),lum(b)));return (y+.05)/(x+.05)

with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=browser.new_page(reduced_motion='reduce')
 page.set_content('''<style>.tooltip.mod-error {background-color:var(--background-modifier-error);color:var(--text-on-accent)}</style><div class="tooltip mod-error" id="error">File name cannot contain these characters.</div><div class="notice mod-warning" id="warning">Warning</div><div class="message mod-error" id="message">Error</div><div class="tooltip" id="ordinary">Ordinary tooltip</div>''')
 page.add_style_tag(content=(ROOT/'theme.css').read_text())
 n=0; ratios=[]
 for native in ['dark','light']:
  for protocol in ['dark','light','follow']:
   for scheme in SCHEMES:
    for mobile in ['', ' is-mobile is-phone']:
     cl=f'theme-{native} cn-protocol-{protocol} cn-scheme-{scheme}'+mobile
     page.evaluate('(cl)=>document.body.className=cl',cl)
     page.wait_for_timeout(40)
     data=page.evaluate('''()=>{return Object.fromEntries(['error','warning','message','ordinary'].map(id=>{const s=getComputedStyle(document.getElementById(id));return [id,[s.color,s.backgroundColor,s.clipPath,s.fontWeight]]}))}''')
     mode=native if protocol=='follow' else protocol
     expected=['rgb(255, 240, 239)','rgb(69, 27, 37)'] if mode=='dark' else ['rgb(120, 30, 43)','rgb(243, 217, 219)']
     for key in ['error','warning','message']:
      assert data[key][:2]==expected,(cl,key,data[key],expected)
      ratios.append(contrast(*data[key][:2]));assert ratios[-1]>=4.5
     assert data['ordinary'][1]!=expected[1],(cl,'ordinary changed')
     assert data['ordinary'][2]==data['error'][2],(cl,'geometry changed')
     n+=1
 browser.close();print(f'PASS {n} configurations; minimum contrast {min(ratios):.2f}:1')
