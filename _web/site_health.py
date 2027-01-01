"""Check published page structure offline. Use --live for public TLS and redirect checks."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import urlopen
import socket
import ssl
import sys
import time
import xml.etree.ElementTree as ET


class Page(HTMLParser):
    def __init__(self,path):
        super().__init__()
        self.ids=[]
        self.targets=[]
        self.path=path
        self.feed(path.read_text(encoding='utf-8-sig'))

    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if 'id' in d:
            self.ids.append(d['id'])
        if tag=='img':
            assert 'alt' in d,self.path
        for key in ('href','src','poster','action'):
            if key in d:
                self.targets.append(d[key])


domain=Path('CNAME').read_text().strip()
base='https://'+domain+'/'
pages={f.name:Page(f) for f in Path('.').glob('*.html')}
locs=[node.text for node in ET.parse('sitemap.xml').findall('.//{*}loc')]
expected={base+('' if key=='index.html' else key) for key in pages if key!='404.html'}
assert len(locs)==len(expected) and set(locs)==expected
for filename,page in pages.items():
    assert not [key for key,count in Counter(page.ids).items() if count>1],filename
    for ref in page.targets:
        url=urlsplit(ref)
        assert url.scheme in ('https','mailto',''),(filename,ref)
        if url.scheme=='mailto' or (url.netloc and url.netloc!=domain):
            continue
        path=url.path.lstrip('/') or ('index.html' if url.path else filename)
        assert Path(path).is_file(),(filename,ref)
        if url.fragment and path in pages:
            assert url.fragment in pages[path].ids,(filename,ref)
print(len(pages),'HTML files checked including 404. Sitemap and local links passed.')

if '--live' in sys.argv:
    failures=[]
    for host in [domain,'www.'+domain]:
        try:
            with socket.create_connection((host,443),timeout=12) as sock:
                with ssl.create_default_context().wrap_socket(sock,server_hostname=host) as conn:
                    expiry=conn.getpeercert()['notAfter']
                    if ssl.cert_time_to_seconds(expiry)-time.time()<14*86400:
                        raise ValueError('Certificate expires within 14 days')
            for scheme in ('https','http'):
                with urlopen(scheme+'://'+host+'/',timeout=15) as response:
                    if response.status!=200 or response.url!=base:
                        raise ValueError('Unexpected destination '+response.url)
            print(host,'passed. Certificate expires',expiry)
        except (OSError,ValueError) as error:
            failures.append(f'{host} {error}')
    if failures:
        sys.exit('\n'.join(failures))
