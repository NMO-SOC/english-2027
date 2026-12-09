from playwright.sync_api import sync_playwright
from serve import attach,HOST
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':1920,'height':1080}); attach(c); pg=c.new_page()
    pg.goto(f'https://{HOST}/10ADVEN1.html?today=2027-03-02');pg.wait_for_timeout(1500)
    print(pg.evaluate("""()=>{const L=[...document.querySelectorAll('.les')];const r=L.map(l=>[l.querySelector('.fld').dataset.k,l.querySelector('.lh').textContent.trim().slice(0,40)]).filter(x=>/^1-6-/.test(x[0]));return r}"""))
    pg.evaluate("""()=>{const l=[...document.querySelectorAll('.les')].find(l=>l.querySelector('.fld').dataset.k==='1-6-2-li');l.querySelector('.lh').click()}""")
    pg.wait_for_timeout(400);pg.screenshot(path='open.png',clip={'x':700,'y':370,'width':700,'height':700})
    print(pg.evaluate("""()=>{const p=aiPrompt([...document.querySelectorAll('.les')].find(l=>l.querySelector('.fld').dataset.k==='1-6-2-li'));return p.slice(p.indexOf("THIS LESSON'S"))}"""))
    b.close()
