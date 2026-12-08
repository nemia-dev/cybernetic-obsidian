"""Synthetic Chromium test for independent folder palettes (not native Obsidian)."""
from pathlib import Path
import argparse, zipfile
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
PALETTES={
 'neon':['39F5A0','35D4E5','648CFF','FFAB61','C477FF','F8DF58'],
 'tactical':['4EDBA5','46BCCB','6C91DE','DFA477','B38ADB','DCC765'],
 'cyberpunk':['00F5A0','00D9ED','7080FF','FF935C','DA65F4','F5E642'],
 'original':['30F291','29BECC','3061F2','F2A65A','A130F2','F2D230'],
}
LEGACY='cybr-fc1-gr cybr-fc2-cy cybr-fc3-bl cybr-fc4-me cybr-fc5-vi cybr-fc6-ye cybr-fc7-or cybr-fc8-pi'

def fixture(modern):
    folders=''.join(f'''<div class="nav-folder tree-item is-collapsed" id="folder{i}"><div class="nav-folder-title tree-item-self" id="row{i}"><div class="collapse-icon"><svg class="svg-icon" viewBox="0 0 16 16"><path d="M5 3L10 8L5 13"/></svg></div><span class="nav-folder-title-content" id="label{i}"><span class="iconize-icon">◇</span>Folder {i}</span><span class="tree-item-flair" id="count{i}">10</span></div><div class="nav-folder-children tree-item-children"><div class="nav-file"><div class="nav-file-title" id="nested{i}">Note</div></div></div></div>''' for i in range(1,9))
    tree='<div class="nav-folder mod-root"><div class="nav-folder-children">'+folders+'</div></div>' if modern else '<div class="nav-folder mod-root"></div>'+folders
    return '''<!doctype html><style>.nav-folder-title,.nav-file-title{display:flex;align-items:center;width:290px;height:30px}.collapse-icon{display:flex}svg{width:16px;height:16px}.workspace-leaf-content{width:340px}</style><body><div class="workspace-leaf-content" data-type="file-explorer"><div class="nav-files-container"><div>'''+tree+'''<div class="nav-file tree-item"><div class="nav-file-title" id="file">Root note</div></div></div></div></div><div class="workspace-leaf-content" data-type="markdown"><div class="markdown-preview-view"><h1 id="heading">Heading</h1><p id="bodytext">Text</p></div></div></body>'''

def rgb(hex): return 'rgb('+', '.join(str(int(hex[i:i+2],16)) for i in (0,2,4))+')'
def main():
    p=argparse.ArgumentParser();p.add_argument('baseline',type=Path);p.add_argument('--chromium',default=None);a=p.parse_args()
    css=(ROOT/'theme.css').read_text();old=zipfile.ZipFile(a.baseline).read('Cybernetic/theme.css').decode()
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=a.chromium,args=['--no-sandbox']);pages=[b.new_page(viewport={'width':1000,'height':1000}) for _ in range(2)]
        def snapshot(page):
            page.evaluate("() => document.fonts.ready")
            return page.evaluate("""() => Object.fromEntries([...document.querySelectorAll('[id]')].map(e=>{let s=getComputedStyle(e),p=getComputedStyle(e,'::before');return [e.id,Object.fromEntries([...['--folder-color','color','background-color','background-image','clip-path','padding-left','padding-top','margin-bottom','width','height','box-shadow'].map(k=>[k,s.getPropertyValue(k).trim()]),['marker',p.backgroundColor]])]}))""")
        n=0
        for modern in [False,True]:
            for page,style in zip(pages,[old,css]):
                page.route('http**://**/*',lambda r:r.abort());page.set_content(fixture(modern));page.add_style_tag(content=style);page.mouse.move(900,900)
            before,after=pages
            for device in ['', ' is-mobile is-phone']:
                for scheme in ['', ' cn-scheme-netrunner']:
                    classes='theme-dark cn-motion-off '+LEGACY+device+scheme
                    before.evaluate('(c)=>document.body.className=c',classes)
                    orig=snapshot(before)
                    for palette in ['',*PALETTES]:
                        after.evaluate('(c)=>document.body.className=c',classes+(' cn-folder-palette-'+palette if palette else ''))
                        cur=snapshot(after)
                        for i,c in enumerate(PALETTES[palette or 'neon'],1):
                            assert cur[f'folder{i}']['--folder-color'].lower()=='#'+c.lower(),(modern,device,palette,i,cur[f'folder{i}'])
                            for sel in [f'row{i}',f'label{i}',f'count{i}']:
                                assert cur[sel]['color']==rgb(c),(modern,device,palette,sel,cur[sel]['color'])
                            assert cur[f'nested{i}']['marker']==rgb(c)
                            for k in ['background-color','background-image','clip-path','padding-left','padding-top','margin-bottom','width','height']:
                                assert orig[f'row{i}'][k]==cur[f'row{i}'][k],(modern,device,palette,i,k)
                        for sel in ['row7','row8','file','heading','bodytext']:
                            for k in ['color','background-color','clip-path','--folder-color']:
                                assert orig[sel][k]==cur[sel][k],(modern,device,palette,sel,k)
                        n+=1
                    after.evaluate('(c)=>document.body.className=c',classes+' cn-folder-palette-individual')
                    cur=snapshot(after)
                    assert cur==orig,(modern,device,scheme,'legacy mode',[(i,k,orig[i][k],cur[i][k]) for i in orig for k in orig[i] if orig[i][k]!=cur[i][k]][:12])
                    n+=1
        print(f'PASS {n} folder palette configurations');b.close()
if __name__=='__main__':main()
