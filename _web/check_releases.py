"""Local release preparation tests. No OS image or remote host is needed."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
from playwright.sync_api import sync_playwright
from preview import Handler, ThreadingHTTPServer

with TemporaryDirectory() as directory:
    sample=Path(directory)/'sample.bin'
    sample.write_bytes(b'abc')
    command=[sys.executable,'_web/release_checksum.py',str(sample)]
    record=subprocess.check_output(command,text=True)
    digest='ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
    assert record==digest+'  sample.bin\n'
    sums=Path(directory)/'SHA256SUMS'
    sums.write_text(record,encoding='utf8')
    command.extend(['--check',str(sums)])
    subprocess.run(command,check=True)
    sample.write_bytes(b'abcd')
    assert subprocess.run(command,capture_output=True).returncode==1

with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server, sync_playwright() as p:
    Thread(target=server.serve_forever,daemon=True).start()
    root=f'http://127.0.0.1:{server.server_port}/'
    browser=p.chromium.launch(channel='msedge')
    page=browser.new_page(viewport={'width':320,'height':720})
    page.set_default_timeout(5000)
    errors=[]
    page.on('pageerror',lambda error:errors.append(str(error)))
    for prefix in ('','ml-'):
        for slug in ('download-accelin','stable-releases','beta-releases','development-builds','previous-releases','release-notes','download-mirrors','upgrade-guide','create-installation-media','verification-and-checksums'):
            page.goto(root+prefix+slug+'.html')
            page.evaluate("document.documentElement.style.fontSize='200%'")
            assert page.evaluate('document.documentElement.scrollWidth<=320'),slug
            if slug=='create-installation-media':
                checks=page.locator('#readiness input')
                assert checks.count()==5
                checks.first.press('Space')
                assert '1' in page.inner_text('#readiness [role=status]')
                href=page.locator('main a[download]').get_attribute('href')
                assert page.request.get(root+href).body()==Path(href).read_bytes()
        page.fill('#expected','z'*64)
        page.press('#compare-now','Enter')
        assert page.evaluate("document.activeElement.id")=='expected'
        page.fill('#expected',digest.upper())
        page.fill('#actual',digest)
        page.press('#compare-now','Enter')
        assert ('തുല്യമാണ്' if prefix else 'Values match') in page.inner_text('#comparison')
        page.fill('#actual','0'*64)
        assert not page.inner_text('#comparison')
        page.press('#compare-now','Space')
        assert ('വ്യത്യസ്തമാണ്' if prefix else 'Mismatch') in page.inner_text('#comparison')
        page.click('#clear-hashes')
        assert not page.input_value('#actual') and not page.input_value('#expected')
    assert not errors,errors
    browser.close()
    server.shutdown()
    print('Release checks passed')
