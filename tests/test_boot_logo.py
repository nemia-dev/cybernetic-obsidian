"""Seek the actual pseudo-element animation and compare its final static paint."""
from pathlib import Path
import argparse, re, zipfile
from playwright.sync_api import sync_playwright
from test_motion import HTML

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--chromium',default=None)
    parser.add_argument('--baseline',required=True,type=Path)
    args=parser.parse_args()
    old=zipfile.ZipFile(args.baseline).read('Cybernetic/theme.css').decode()
    new=(ROOT/'theme.css').read_text()
    schemes=['default','netrunner','arasaka','militech','cyber-goth','ghost','amber-terminal','white-protocol','custom']
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=args.chromium,args=['--no-sandbox'])
        page=browser.new_page(viewport={'width':1000,'height':800})
        def setup(css,cl,reduce='no-preference'):
            page.emulate_media(reduced_motion=reduce)
            page.set_content(HTML)
            page.add_style_tag(content=css)
            page.evaluate('(cl)=>document.body.className=cl',cl)
        def state():
            return page.evaluate('''()=>{let s=getComputedStyle(document.querySelector('#brand'),'::before');return [s.backgroundImage,s.backgroundSize,s.backgroundPosition,s.color,s.content,s.paddingTop,s.fontSize,s.animationName]}''')
        def seek(f):
            return page.evaluate('''f=>{let a=document.getAnimations().find(x=>x.animationName==='cn-motion-brand');if(!a)throw Error('Missing boot');a.pause();a.currentTime=a.effect.getTiming().duration*f;let s=getComputedStyle(document.querySelector('#brand'),'::before');return [s.backgroundSize,s.backgroundImage,s.color,s.clipPath]}''',f)
        n=0
        for mobile in ['', ' is-mobile is-phone']:
            page.set_viewport_size({'width':390,'height':844} if mobile else {'width':1000,'height':800})
            for protocol in ['dark','light']:
                for scheme in schemes:
                    cl=f'theme-dark cn-protocol-{protocol} cn-scheme-{scheme}'+mobile
                    setup(old,cl+' cn-motion-boot-off');baseline=state()[:7]
                    setup(new,cl)
                    initial=seek(0);assert initial[1].count('data:image/svg+xml')==5 and initial[3]=='none',cl
                    middle=seek(.38);assert middle[0].startswith('0px 0px, 0px 0px,') and middle[0]!=initial[0],(cl,middle[0])
                    end=seek(.90);assert end[0]!=middle[0] and end[2]!=initial[2],cl
                    seek(1.01);assert state()[:7]==baseline,(cl,state()[:7],baseline)
                    n+=1
        for classes,reduce in [('theme-dark cn-motion-off','no-preference'),('theme-light cn-motion-boot-off','no-preference'),('theme-dark','reduce')]:
            setup(new,classes,reduce);assert state()[-1]=='none' and state()[0].count('data:image/svg+xml')==1,classes;n+=1
        browser.close();print(f'PASS {n} boot assembly, static-paint and opt-out configurations')
if __name__=='__main__':main()
