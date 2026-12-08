"""Synthetic Iconize spacing regression test; not a native Obsidian test."""
from pathlib import Path
import argparse
from playwright.sync_api import sync_playwright
from test_hierarchy import HTML, prop
ROOT = Path(__file__).resolve().parents[1]

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--chromium',default=None); args=parser.parse_args()
    fixture=HTML.replace('</style>', '''.nav-folder-title{box-sizing:border-box;align-items:center}.collapse-icon{box-sizing:border-box;flex:0 0 16px;width:16px;padding-right:2px}.iconize-icon{display:inline-flex;margin-left:-4px;flex-shrink:0}.nav-folder-title-content{display:flex;align-items:center;min-width:0}</style>''')
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=args.chromium,args=['--no-sandbox'])
        page=browser.new_page(viewport={'width':700,'height':500}); page.route('http**://**/*',lambda r:r.abort()); page.set_content(fixture); page.add_style_tag(content=(ROOT/'theme.css').read_text()); page.mouse.move(600,450)
        page.evaluate('''() => {const nested=document.querySelector('#folder').cloneNode(true);nested.id='nested';nested.querySelector('#control').id='nested-control';nested.querySelector('#custom').id='nested-custom';const outer=document.createElement('div');outer.className='nav-folder';outer.append(nested);document.querySelector('.nav-folder-children').append(outer);}''')
        cases=0
        for mode in ('',' cn-interface-full-hud'):
            for layout in ('sibling','inside-title'):
                page.evaluate('''layout=>{for(const id of ['folder','nested']){const row=document.getElementById(id);const icon=row.querySelector('.iconize-icon');const title=row.querySelector('.nav-folder-title-content');if(layout==='inside-title') title.prepend(icon);else title.before(icon);}}''',layout)
                for width in (220,310,440):
                    for scheme in ('default','netrunner','custom'):
                        page.evaluate('(c)=>document.body.className=c','theme-dark cn-scheme-'+scheme+mode)
                        page.evaluate('w=>{document.querySelector("#folder").style.width=w+"px";document.querySelector("#nested").style.width=(w-10)+"px"}',width)
                        for ctrl, custom, slot in (('#control','#custom','28px'),('#nested-control','#nested-custom','24px')):
                            marker=page.locator(ctrl+' svg').bounding_box(); icon=page.locator(custom).bounding_box()
                            assert icon['x']-marker['x']-marker['width']>=5.9,(layout,ctrl,marker,icon)
                            assert prop(page,ctrl,'width')==slot
                            assert prop(page,ctrl+' svg','width')=='18px'
                            assert prop(page,custom,'mask-image')=='none'
                        assert prop(page,'#file','width','::before')=='12px'
                        cases+=1
        print(f'PASS {cases} synthetic configurations, both icon placements and both disclosure levels')
        for mode in ('theme-dark cn-interface-minimal','theme-dark cybernetic-interface-classic','theme-dark is-mobile is-phone cn-mobile-classic'):
            page.evaluate('(c)=>document.body.className=c',mode)
            assert prop(page,'#control svg','mask-image')=='none'
            assert prop(page,'#control','width')=='16px'
        print('PASS 3 opt-outs')
        browser.close()
if __name__=='__main__': main()
