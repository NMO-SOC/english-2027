from playwright.sync_api import sync_playwright
from serve import attach,HOST
JS="""()=>{const o={};for(const [t,w] of [[1,2],[1,9],[2,1],[2,4],[2,10],[2,11],[3,1],[3,9],[3,10],[4,1]]){const td=document.getElementById(`w${t}-${w}`);if(!td){o[`T${t}W${w}`]='-';continue}
 const th=document.querySelector(`#grid`)&&null;o[`T${t}W${w}`]=[...td.querySelectorAll('.lh')].map(x=>x.textContent.trim().replace(/ - .*/,'')).join('|')||(td.className.includes('grey')?'GREY':'none')}
 const heads=[...document.querySelectorAll('th')].filter(h=>/Swimming|Walkathon|Conferences|Cross|Athletics|GAT|Careers|Tech School|excursion|Work Experience/i.test(h.textContent)).map(h=>h.innerText.split(String.fromCharCode(10)).join(' / '));
 return [o,heads]}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':1920,'height':1080}); attach(c)
    for code in ["07EN","08ADVEN1","10EN","EN12","EN34"]:
        pg=c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'https://{HOST}/{code}.html');pg.wait_for_timeout(900)
        r=pg.evaluate(JS); print(code,"errors:",errs); print(" ",r[0]); print(" ",r[1]); pg.close()
    pg=c.new_page();pg.goto(f'https://{HOST}/english.html');pg.wait_for_timeout(1500)
    print("overview WE cells:",pg.evaluate("[...document.querySelectorAll('td')].filter(t=>/Work Experience/.test(t.textContent)).length"))
    b.close()
