import sys
from playwright.sync_api import sync_playwright
from serve import attach,HOST
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':1920,'height':1080}); attach(c); pg=c.new_page()
    for n in ['index','10ADVEN1']:
        pg.goto(f'https://{HOST}/{n}.html?today=2027-03-02');pg.wait_for_timeout(1500);pg.screenshot(path=f'{n}.png')
    print(pg.evaluate("[document.querySelectorAll(\".cpai\").length, document.body.className, document.querySelectorAll(\".wn.cat\").length]"))
    b.close()
