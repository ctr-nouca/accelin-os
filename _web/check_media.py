"""Run from the repository root using Playwright and Edge."""
from threading import Thread
from playwright.sync_api import sync_playwright
from preview import Handler, ThreadingHTTPServer

with ThreadingHTTPServer(('127.0.0.1',0), Handler) as server, sync_playwright() as p:
    Thread(target=server.serve_forever,daemon=True).start()
    browser=p.chromium.launch(channel='msedge')
    page=browser.new_page(viewport={'width':320,'height':720})
    page.set_default_timeout(7000)
    for prefix in ('','ml-'):
        page.goto(f'http://127.0.0.1:{server.server_port}/{prefix}video-tutorials.html')
        clips=page.locator('[data-clip]')
        assert clips.count()==10
        for clip in clips.all():
            key=clip.get_attribute('data-clip')
            video=clip.locator('video')
            clip.locator('.text-track summary').press('Enter')
            clip.locator('[data-jump]').first.press('Enter')
            page.wait_for_function("""k=>{
              const v=document.querySelector('[data-clip="'+k+'"] video')
              return !v.paused && v.textTracks[0].cues?.length>0
            }""",arg=key)
            clip.locator('select').select_option('0.75')
            assert video.evaluate('v=>v.playbackRate===0.75')
            clip.locator('details summary').last.press('Enter')
            clip.locator('audio').evaluate('a=>a.play()')
            assert video.evaluate('v=>v.paused'),key
            clip.locator('audio').evaluate('a=>a.pause()')
        for size in ('100%','200%'):
            page.evaluate('s=>document.documentElement.style.fontSize=s',size)
            assert page.evaluate('document.documentElement.scrollWidth<=320'),(prefix,size)
        print(prefix or 'en', '10 players passed')
    browser.close()
    server.shutdown()
