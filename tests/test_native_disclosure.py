"""Synthetic regression for absolutely positioned native disclosure controls."""
from pathlib import Path
import argparse, zipfile
from playwright.sync_api import sync_playwright
from test_hierarchy import HTML, prop
ROOT = Path(__file__).resolve().parents[1]
NATIVE = '''.nav-folder-title{position:relative;display:flex;align-items:center;padding-left:24px;box-sizing:border-box}.collapse-icon{position:absolute;left:4px;top:50%;transform:translateY(-50%);width:16px;margin-left:-3px}.iconize-icon{display:inline-flex;flex-shrink:0;margin-left:-4px}.nav-folder-title-content{display:flex;align-items:center;min-width:0}'''

def main():
    p=argparse.ArgumentParser();p.add_argument('--chromium',default=None);p.add_argument('--baseline',type=Path);args=p.parse_args()
    css=(ROOT/'theme.css').read_text(); old=None
    if args.baseline:
        with zipfile.ZipFile(args.baseline) as z: old=z.read('Cybernetic/theme.css').decode()
    fixture=HTML.replace('</style>',NATIVE+'</style>')
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=args.chromium,args=['--no-sandbox'])
        page=browser.new_page(viewport={'width':700,'height':500});page.route('http**://**/*',lambda r:r.abort())
        def setup(sheet):
            page.set_content(fixture);page.add_style_tag(content=sheet);page.mouse.move(600,450)
            page.evaluate('''() => {let row=document.querySelector('#folder');row.style.paddingLeft='24px';let nested=row.cloneNode(true);nested.id='nested';nested.querySelector('#control').id='nested-control';nested.querySelector('#custom').id='nested-custom';let outer=document.createElement('div');outer.className='nav-folder';outer.append(nested);document.querySelector('.nav-folder-children').append(outer);}''')
        def gap(ctrl,ico):
            a=page.locator(ctrl+' svg').bounding_box();b=page.locator(ico).bounding_box();return b['x']-a['x']-a['width']
        if old:
            setup(old);assert gap('#control','#custom')<5.9;print('Baseline gap:',gap('#control','#custom'))
        setup(css);cases=0
        for positioning in ('absolute','relative'):
            page.evaluate('pos=>{for(let e of document.querySelectorAll("#control,#nested-control")){e.style.position=pos;e.style.left="4px";e.style.marginLeft="-16px"}}',positioning)
            for layout in ('sibling','inside-title'):
                page.evaluate('''layout=>{for(let id of ['folder','nested']){let row=document.getElementById(id),icon=row.querySelector('.iconize-icon'),title=row.querySelector('.nav-folder-title-content');icon.style.marginLeft='-4px';if(layout==='inside-title')title.prepend(icon);else title.before(icon);}}''',layout)
                for width in (220,310,440):
                    for scheme in ('default','netrunner','custom'):
                        page.evaluate('(c)=>document.body.className=c','theme-dark cn-scheme-'+scheme)
                        page.evaluate('w=>{document.querySelector("#folder").style.width=w+"px";document.querySelector("#nested").style.width=(w-10)+"px"}',width)
                        for ctrl,ico in (('#control','#custom'),('#nested-control','#nested-custom')):
                            assert gap(ctrl,ico)>=5.9,(positioning,layout,width,ctrl,gap(ctrl,ico))
                            assert prop(page,ctrl,'position')=='relative'
                            assert prop(page,ctrl+' svg','width')=='18px'
                            assert prop(page,ico,'mask-image')=='none'
                        assert prop(page,'#file','width','::before')=='12px';cases+=1
        print(f'PASS {cases} synthetic layouts; gap >= 6px at both levels')
        for mode in ('theme-dark cn-interface-minimal','theme-dark cybernetic-interface-classic','theme-dark is-mobile is-phone cn-mobile-classic'):
            page.evaluate('(c)=>document.body.className=c',mode)
            assert prop(page,'#control svg','mask-image')=='none'
        print('PASS 3 opt-outs');browser.close()
if __name__=='__main__':main()
