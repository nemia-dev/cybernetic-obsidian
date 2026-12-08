"""Typography profiles across effective modes, synthetic Obsidian DOM."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys, zipfile
ROOT=Path(__file__).resolve().parents[1]
CSS=(ROOT/'theme.css').read_text()
fixture='''<style>body{--font-interface:monospace;--font-text:monospace;--font-monospace:monospace;font-family:var(--font-interface)}.cm-line,.markdown-preview-view{font-family:monospace}.cm-content,.cm-header,.inline-title{font-family:monospace}code,pre{font-family:monospace}</style><body><div class="workspace-leaf-content" data-type="markdown"><div class="markdown-source-view mod-cm6 is-live-preview"><div class="inline-title">Rust</div><div class="cm-scroller"><div class="cm-content"><div class="cm-line prose">Zażółć gęślą jaźń</div><div class="cm-line HyperMD-header"><span class="cm-header">Narzędzia</span></div><div class="cm-line HyperMD-codeblock">let x = 1;</div><div class="cm-line"><span class="cm-inline-code">Option</span></div></div></div></div><div class="markdown-preview-view"><h2>Rust</h2><p>Zażółć gęślą jaźń <code>Option</code></p><pre>let x = 1;</pre></div></div></body>'''
profiles={'cn-type-rajdhani':('Rajdhani','Rajdhani','Rajdhani'),'cn-type-system':('system-ui','system-ui','system-ui'),'cn-type-industrial':('Cybernetic Sans','Cybernetic Sans','Cybernetic Sans'),'cn-type-terminal':('Cybernetic Mono','Cybernetic Mono','system-ui'),'cn-type-original':('Cybernetic Sans','Cybernetic Display','monospace')}
selectors=['.prose','.cm-header','.inline-title','.HyperMD-codeblock','.cm-inline-code','.markdown-preview-view','.markdown-preview-view h2','code','pre','body']
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(reduced_motion='reduce');p.set_content(fixture);p.add_style_tag(content=CSS)
 def read(cl):
  p.evaluate('(c)=>document.body.className=c',cl)
  return p.evaluate('(ss)=>ss.map(s=>getComputedStyle(document.querySelector(s)).fontFamily)',selectors)
 n=0
 for native in ['theme-dark','theme-light']:
  for protocol in ['cn-protocol-dark','cn-protocol-light','cn-protocol-follow']:
   for extra in ['', 'is-mobile is-phone']:
    for key,(prose,head,ui) in profiles.items():
     cl=f'{native} {protocol} {extra} {key}';r=read(cl)
     assert prose in r[0] and head in r[1] and head in r[2],(cl,r)
     if key!='cn-type-original':
      assert all('Cybernetic Mono' in r[i] for i in [3,4,7,8]),(cl,r)
      assert prose in r[5] and head in r[6] and ui in r[9],(cl,r)
     n+=1
    assert read(f'{native} {protocol} {extra}')==read(f'{native} {protocol} {extra} cn-type-rajdhani')
    n+=1
    native_fonts=read(f'{native} {protocol} {extra} cybernetic-native-fonts')
    for key in profiles:
     assert read(f'{native} {protocol} {extra} {key} cybernetic-native-fonts')==native_fonts
     n+=1
 b.close()
 print(f'PASS {n} typography checks')
