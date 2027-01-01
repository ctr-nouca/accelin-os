from playwright.sync_api import sync_playwright
from threading import Thread
from preview import Handler, ThreadingHTTPServer

with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server, sync_playwright() as p:
    Thread(target=server.serve_forever,daemon=True).start()
    root=f'http://127.0.0.1:{server.server_port}/'
    browser=p.chromium.launch(channel='msedge')
    page=browser.new_page(viewport={'width':320,'height':720})
    page.set_default_timeout(15000)
    for slug in ('','ml-index.html','video-tutorials.html','ml-video-tutorials.html'):
        page.goto(root+slug,wait_until='domcontentloaded')
        if not slug or 'index' in slug:
            page.press('a[href="#demo"]','Enter')
        page.press('#session-player summary','Enter')
        page.press('#session-player [data-jump="510"]','Enter')
        page.wait_for_function("""()=>{
          const v=document.getElementById('session-video')
          return !v.paused && v.currentTime>510 && Array.from(v.textTracks).some(track=>track.cues?.length>30)
        }""")
        assert page.evaluate("Math.abs(document.getElementById('session-video').duration-826.1)<0.2")
        assert page.evaluate('document.documentElement.scrollWidth<=320')
        print(slug or 'home','passed')
    browser.close()
    server.shutdown()
