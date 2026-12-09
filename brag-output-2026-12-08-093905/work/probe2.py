from playwright.sync_api import sync_playwright
from serve import attach,HOST
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':1920,'height':1080}); attach(c); pg=c.new_page()
    pg.on('pageerror',lambda e:print('pageerror',e))
    pg.goto(f'https://{HOST}/index.html?today=2027-03-02');pg.wait_for_timeout(4000)
    print(pg.evaluate("[document.querySelectorAll('.next').length, document.querySelector('a.plan').outerHTML.slice(0,300)]"))
    print(pg.evaluate("fetch('07EN.html',{cache:'no-cache'}).then(r=>r.text()).then(t=>[t.length,!!t.match(/const TERMS=(\[[\s\S]*?\n\]);/),!!t.match(/^const SAVED=(\{.*\});$/m)])"))
    b.close()
