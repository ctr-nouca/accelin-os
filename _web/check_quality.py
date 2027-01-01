"""Exercise Phase 11 controls using Edge and a local HTTP server."""
from threading import Thread
from playwright.sync_api import sync_playwright
from preview import Handler,ThreadingHTTPServer

with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server, sync_playwright() as p:
    Thread(target=server.serve_forever,daemon=True).start()
    root=f'http://127.0.0.1:{server.server_port}/'
    browser=p.chromium.launch(channel='msedge')
    page=browser.new_page(viewport={'width':1440,'height':920})
    page.set_default_timeout(4500)
    errors=[]
    page.on('pageerror',lambda error:errors.append(str(error)))
    for prefix in ('','ml-'):
        page.goto(root+prefix+'index.html')
        first=page.locator('#primary summary').first
        first.press('ArrowDown')
        assert page.evaluate("document.activeElement.matches('#primary a')")
        page.keyboard.press('End')
        page.keyboard.press('ArrowRight')
        assert page.locator('#primary summary').nth(1).evaluate('e=>document.activeElement===e')
        page.click('.searchbox summary')
        page.fill('#site-term','വീഡിയോ' if prefix else 'video')
        page.wait_for_selector('#suggestions a')
        page.keyboard.press('ArrowDown')
        assert page.evaluate("document.activeElement.matches('#suggestions a')")
        page.keyboard.press('Escape')
        assert page.evaluate("document.activeElement.id==='site-term'")
        page.goto(root+prefix+'accessibility-configuration.html')
        page.click('#open-settings')
        assert page.evaluate("document.activeElement.id==='theme'")
        page.select_option('#keyset','digits')
        page.check('#shortcuts')
        page.click('#close-display')
        page.keyboard.press('Alt+Shift+2')
        assert page.is_visible('#theme-popup')
        page.keyboard.press('Escape')
        page.goto(root+prefix+'video-tutorials.html')
        assert page.input_value('#keyset')=='digits'
        for step in ['10','-10']:
            names=page.locator('[data-step="'+step+'"]').evaluate_all("els=>els.map(e=>e.getAttribute('aria-label'))")
            assert len(set(names))==len(names)==11 and None not in names
        page.locator('#session-player details').last.locator('summary').press('Enter')
        page.locator('#session-player audio').evaluate('a=>a.play()')
        assert page.locator('#session-player audio').evaluate('a=>a.duration>826')
        page.locator('#session-player audio').evaluate('a=>a.pause()')
        page.locator('#session-video').evaluate('v=>v.play()')
        page.wait_for_function("document.querySelector('#session-video').textTracks["+('1' if prefix else '0')+"].cues?.length>30")
        page.locator('#session-video').evaluate('v=>v.pause()')
        shot=page.locator('a:has(> img.shot)').first
        shot.press('Enter')
        assert page.is_visible('#gallery')
        page.keyboard.press('ArrowRight')
        assert page.inner_text('#image-note').startswith('2 /')
        page.keyboard.press('Escape')
        assert shot.evaluate('e=>document.activeElement===e')
        page.set_viewport_size({'width':320,'height':760})
        page.goto(root+prefix+'index.html')
        page.click('#menu-toggle')
        page.locator('#primary summary').first.press('ArrowUp')
        assert page.evaluate("document.activeElement.matches('#primary a')")
        page.set_viewport_size({'width':1440,'height':920})
    assert not errors,errors
    browser.close()
    server.shutdown()
    print('Bilingual navigation, shortcuts, gallery, labels and media passed')
