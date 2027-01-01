"""Check the community draft workflow without submitting anything."""
from threading import Thread
from pathlib import Path
from playwright.sync_api import sync_playwright
from preview import Handler, ThreadingHTTPServer

with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server, sync_playwright() as p:
    Thread(target=server.serve_forever,daemon=True).start()
    root=f'http://127.0.0.1:{server.server_port}/'
    browser=p.chromium.launch(channel='msedge')
    page=browser.new_page(viewport={'width':320,'height':720})
    page.set_default_timeout(5000)
    page.add_init_script("Object.defineProperty(navigator,'clipboard',{value:undefined})")
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    for prefix in ('','ml-'):
        for slug in ('beta-releases','community','community-guidelines','community-discussion-forum','report-a-bug','request-a-feature','community-events'):
            page.goto(root+prefix+slug+'.html')
            page.evaluate("document.documentElement.style.fontSize='200%'")
            assert page.evaluate('document.documentElement.scrollWidth<=320'),slug
            if slug=='beta-releases':
                assert page.locator('.draft textarea:not([readonly])').count()==5
                href=page.locator('main a[download]').get_attribute('href')
                assert href=='docs/accelin-beta-'+('ml' if prefix else 'en')+'.txt'
                assert page.request.get(root+href).body()==Path(href).read_bytes()
                assert page.locator('main form, main input[type=email]').count()==0
            if not page.locator('.draft').count():
                assert slug in ('community','community-guidelines')
                continue
            page.press('[data-action=review]','Enter')
            assert page.evaluate('document.activeElement.id')=='draft-0'
            sample='പരിശോധന <b>test</b>'
            page.fill('#draft-0',sample)
            page.press('[data-action=copy]','Space')
            assert page.evaluate('document.activeElement.id')=='draft-text'
            assert sample in page.input_value('#draft-text')
            page.fill('#draft-1','Second line')
            assert page.is_hidden('#draft-text')
            page.press('[data-action=review]','Enter')
            with page.expect_download() as result:
                page.press('[data-action=download]','Enter')
            assert result.value.path().read_text(encoding='utf8')==page.input_value('#draft-text')
            assert sample not in page.evaluate('JSON.stringify(localStorage)')
            assert page.evaluate('document.documentElement.scrollWidth<=320'),slug
    assert not errors,errors
    browser.close()
    server.shutdown()
    print('Community checks passed')
