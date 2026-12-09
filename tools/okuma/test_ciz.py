import sys
from playwright.sync_api import sync_playwright
LIB=open('node_modules/abcjs/dist/abcjs-basic-min.js').read()
nos=[int(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    pg=b.new_page(viewport={'width':1000,'height':900}); logs=[]
    pg.on('console',lambda m:logs.append(m.text)); pg.on('pageerror',lambda e:logs.append('ERR '+str(e)))
    pg.route('**/abcjs-basic-min.js',lambda r:r.fulfill(body=LIB,content_type='application/javascript'))
    for no in nos:
        pg.goto(f'http://localhost:8765/eser.html?no={no}'); pg.wait_for_timeout(1500)
        print(no, pg.evaluate("[ELS.length,NOTES.length,EVENTS.length,TOTAL,KOMA_FA]"), pg.inner_text('#karar').replace('\n',' | '))
        pg.locator('#score').screenshot(path=f'/home/claude/trt/w6/r{no}.png')
        pg.click('#play'); pg.wait_for_timeout(1500); print(pg.evaluate("[playing,document.querySelectorAll('.on').length]")); pg.click('#play')
    print(logs); b.close()
