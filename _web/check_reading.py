"""Reading aids and local settings transfer in Edge."""
from threading import Thread
from playwright.sync_api import sync_playwright
from preview import Handler, ThreadingHTTPServer
import json

with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server, sync_playwright() as p:
    Thread(target=server.serve_forever,daemon=True).start()
    root=f'http://127.0.0.1:{server.server_port}/'
    browser=p.chromium.launch(channel='msedge')
    page=browser.new_page(viewport={'width':320,'height':720})
    page.set_default_timeout(4000)
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(root+'public-roadmap.html')
    page.click('#display summary')
    for key in ('reading','plain','highlight','shortcuts','ruler'):
        page.check('#'+key)
    page.select_option('#pointer','extra')
    page.select_option('#size','200')
    assert page.is_hidden('.content>.panel')
    assert page.is_visible('#reading-rule')
    with page.expect_download() as event:
        page.click('#export-display')
    data=json.loads(event.value.path().read_text())
    page.click('#clear')
    assert page.is_visible('.content>.panel')
    def load(obj):
        with page.expect_file_chooser() as chooser:
            page.click('#import-display')
        chooser.value.set_files(dict(name='settings.json',mimeType='application/json',buffer=json.dumps(obj).encode()))
    load(data)
    page.wait_for_selector('#reading-rule')
    data['options']['pointer']='invalid'
    data['options']['reading']=False
    load(data)
    page.wait_for_function("document.querySelector('#transfer-result').textContent.includes('unchanged')")
    assert page.is_checked('#reading')
    page.goto(root+'ml-public-roadmap.html')
    page.keyboard.press('Alt+Shift+d')
    assert page.is_visible('#pointer') and page.input_value('#pointer')=='extra'
    assert page.evaluate('document.documentElement.scrollWidth<=320')
    page.keyboard.press('Alt+Shift+r')
    assert page.is_hidden('#reading-rule')
    page.keyboard.press('Alt+Shift+m')
    assert page.is_visible('.content>.panel')
    page.keyboard.press('Alt+Shift+t')
    assert page.is_visible('#theme-popup')
    assert not errors,errors
    browser.close()
    server.shutdown()
    print('Reading checks passed')
