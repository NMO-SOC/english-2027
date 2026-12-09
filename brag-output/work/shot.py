from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome')
    pg=b.new_page(viewport={'width':1920,'height':1080})
    for n in ['index','10ADVEN1','english']:
        pg.goto(f'http://localhost:8765/{n}.html?today=2027-05-12');pg.wait_for_timeout(1200)
        pg.screenshot(path=f'{n}.png')
    print(pg.evaluate("document.body.scrollHeight"))
    b.close()
