import sys,os
from playwright.sync_api import sync_playwright
from serve import attach,HOST
fps=30;dur=30.5;n=int(dur*fps)
mode=sys.argv[1] if len(sys.argv)>1 else 'all'
os.makedirs('frames',exist_ok=True);os.makedirs('stills',exist_ok=True)
STAGE=os.path.abspath('stage.html')
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome');c=b.new_context(viewport={'width':1920,'height':1080});attach(c)
    # serve the stage page from the same fake host so the plan iframes are same-origin
    c.route(f"https://{HOST}/stage.html",lambda r:r.fulfill(status=200,body=open(STAGE,'rb').read(),content_type='text/html; charset=utf-8'))
    pg=c.new_page();pg.on('console',lambda m:print('console:',m.text) if m.type=='error' else None);pg.on('pageerror',lambda e:print('pageerror',e))
    pg.goto(f'https://{HOST}/stage.html');pg.evaluate('init()')
    pg.wait_for_timeout(600)
    if mode=='stills':
        for t in [float(x) for x in sys.argv[2:]]:
            pg.evaluate(f'render({t})');pg.wait_for_timeout(150);pg.screenshot(path=f'stills/t{t:05.2f}.png')
    else:
        for i in range(n):
            pg.evaluate(f'render({i/fps})');pg.screenshot(path=f'frames/f{i:04d}.png')
    b.close()
