from playwright.sync_api import sync_playwright
LIB=open('node_modules/abcjs/dist/abcjs-basic-min.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    pg=b.new_page(viewport={'width':1000,'height':1000}); logs=[]
    pg.on('console',lambda m:logs.append(m.text)); pg.on('pageerror',lambda e:logs.append('ERR '+str(e)))
    pg.route('**/abcjs-basic-min.js',lambda r:r.fulfill(body=LIB,content_type='application/javascript'))
    for no in (1,2,3,4,5,6,7,8,9,61,98,4506):
        pg.goto(f'http://localhost:8765/eser.html?no={no}'); pg.wait_for_timeout(1000)
        r=[]
        for kip in ('ritim','solfej','nota'):
            pg.click(f'[data-kip={kip}]'); pg.wait_for_timeout(350)
            r.append(pg.evaluate("[ELS.length===NOTES.length, CLICKS.length]"))
        print(no, r)
    # ayrıntılı deneme: Halay
    pg.goto('http://localhost:8765/eser.html?no=61'); pg.wait_for_timeout(1000)
    pg.click('[data-kip=ritim]'); pg.wait_for_timeout(400); pg.screenshot(path='/home/claude/trt/w5/k_ritim.png')
    pg.click('#play'); pg.wait_for_timeout(1500); print('ritim çalıyor', pg.evaluate("[playing,OPT.metronom,nextEv,nextCl]")); pg.click('#play')
    pg.click('[data-kip=solfej]'); pg.wait_for_timeout(400); pg.screenshot(path='/home/claude/trt/w5/k_solfej.png')
    pg.fill('#olcuA','2'); pg.fill('#olcuB','3'); pg.dispatch_event('#olcuB','change'); pg.wait_for_timeout(400)
    print('aralık', pg.evaluate("[OPT.a,OPT.b,TOTAL,EVENTS.length,document.getElementById('loop').checked]"))
    pg.check('#say'); pg.check('#artir'); pg.click('#play'); pg.wait_for_timeout(900)
    print('sayarken', pg.evaluate("[playing, curPos().toFixed(2), document.querySelectorAll('.on').length]"))
    pg.wait_for_timeout(7000)
    print('döngüde', pg.evaluate("[playing, curPos().toFixed(2), bpm, document.querySelectorAll('.on').length]")); pg.click('#play')
    pg.click('#kararSes'); pg.wait_for_timeout(200)
    print(logs); b.close()
