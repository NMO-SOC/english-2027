import sys,os
from playwright.sync_api import sync_playwright
fps=30;dur=21.0;n=int(dur*fps)
mode=sys.argv[1] if len(sys.argv)>1 else 'all'
os.makedirs('frames',exist_ok=True);os.makedirs('stills',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome')
    pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.goto('http://localhost:8765/brag-output/work/stage.html');pg.evaluate('init()')
    pg.wait_for_timeout(800)
    if mode=='stills':
        for t in [float(x) for x in sys.argv[2:]]:
            pg.evaluate(f'render({t})');pg.wait_for_timeout(120);pg.screenshot(path=f'stills/t{t:05.2f}.png')
    else:
        for i in range(n):
            pg.evaluate(f'render({i/fps})');pg.screenshot(path=f'frames/f{i:04d}.png')
    b.close()
