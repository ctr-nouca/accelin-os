from playwright.sync_api import sync_playwright
from preview import Handler, ThreadingHTTPServer
import threading


server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
 b=p.chromium.launch(channel='msedge')
 t=b.new_page()
 t.goto('http://127.0.0.1:'+str(server.server_port))
 from pathlib import Path
 from html.parser import HTMLParser
 class Scan(HTMLParser):
  def handle_starttag(self,tag,attrs):
   for k,v in attrs:
    if k in ('src','href') and not v.startswith(('#','https','mailto:')):
     assert Path(v).exists(),v
 for f in Path('.').glob('*.html'):
  s=f.read_text(encoding='utf8')
  Scan().feed(s)
  assert s.count('<h1>')==1
  expected='https://accelin.org/'+('' if f.name=='index.html' else f.name)
  assert f'<link rel="canonical" href="{expected}">' in s
  assert f'<loc>{expected}</loc>' in Path('sitemap.xml').read_text()
 root=t.url
 t.keyboard.press('Tab')
 assert t.evaluate('document.activeElement.className')=='skip'
 t.keyboard.press('Enter')
 t.keyboard.press('Tab')
 assert t.evaluate('document.activeElement.hash')=='#demo'
 t.locator('video').evaluate('v=>v.play()')
 t.wait_for_timeout(500)
 print(t.evaluate('''()=>{let v=document.querySelector("video");return [v.currentTime,v.duration,v.textTracks[0].cues.length]}'''))
 t.locator('[data-seek="53"]').focus()
 t.keyboard.press('Enter')
 t.wait_for_function("document.activeElement.id==='overview' && document.activeElement.currentTime>=53")
 t.locator('video').evaluate('v=>v.pause()')
 for slug in ['','ml-index','funding-requirements','ml-video-tutorials','directory','ml-directory','screen-magnifier','ml-funding-requirements']:
  t.goto(root+(slug+'.html' if slug else ''),wait_until='domcontentloaded')
  for w in [320,390,768,940,1440]:
   t.set_viewport_size(dict(width=w,height=960))
   assert t.evaluate('document.documentElement.scrollWidth')<=w,(slug,w)
 t.locator('summary').click()
 t.select_option('#theme','contrast')
 t.select_option('#size','200')
 t.keyboard.press('Escape')
 t.locator('#save').click()
 t.goto(root+'directory.html')
 assert t.locator('#saved a').count()==1
 assert t.evaluate('document.documentElement.dataset.theme')=='contrast'
 t.fill('#query','magnifier')
 assert t.locator('#catalog li:visible').count()==1
 t.set_viewport_size(dict(width=320,height=720))
 print('200 percent width',t.evaluate('document.documentElement.scrollWidth'))
 assert t.evaluate('document.documentElement.scrollWidth')==320
 t.fill('#query','ആൻഡ്രോയ്ഡ്')
 assert t.locator('#catalog li:visible').count()>=1
 t.fill('#query','zzzzzz')
 assert 'No matches' in t.locator('#count').inner_text()
 t.locator('#reset-query').click()
 assert t.locator('#catalog li:visible').count()==128
 assert t.evaluate("document.activeElement.id==='query'")
 t.goto(root+'ml-directory.html')
 t.fill('#query','Android')
 assert t.locator('#catalog li:visible').count()>=1
 for slug in ['index','ml-index','video-tutorials','ml-accelin-reader']:
  t.goto(root+slug+'.html')
  assert t.evaluate('document.documentElement.scrollWidth')==320,slug
 print('tests complete')
 b.close()
