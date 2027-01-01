from playwright.sync_api import sync_playwright
from preview import Handler, ThreadingHTTPServer
import threading
import json, re
import xml.etree.ElementTree as ET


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
     assert Path(v.split('#')[0]).exists(),v
 locs=[node.text for node in ET.parse('sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
 assert len(set(locs))==len(locs)==258
 assert 'Sitemap: https://accelin.org/sitemap.xml' in Path('robots.txt').read_text()
 titles=set()
 for f in Path('.').glob('*.html'):
  s=f.read_text(encoding='utf8')
  if f.name=='404.html':
   assert 'noindex' in s and '/directory.html' in s
   continue
  Scan().feed(s)
  assert s.count('<h1>')==1
  expected='https://accelin.org/'+('' if f.name=='index.html' else f.name)
  assert f'<link rel="canonical" href="{expected}">' in s
  assert f'<loc>{expected}</loc>' in Path('sitemap.xml').read_text()
  assert expected in locs
  graph=json.loads(re.search(r'<script type="application/ld\+json">(.+?)</script>',s)[1])['@graph']
  page=graph[-1]
  assert page['name'] not in titles and page['url']==expected
  titles.add(page['name'])
  assert page['inLanguage']==('ml' if f.name.startswith('ml-') else 'en')
  if 'breadcrumb' in page:
   assert page['breadcrumb']['itemListElement'][-1]['item']==expected
  else:
   assert graph[0]['@type']=='WebSite'
  versions=dict(re.findall(r'hreflang="(.*?)" href="(.*?)"',s))
  assert versions.keys()=={'en','ml','x-default'}
  assert versions['en']==versions['x-default'] and versions[page['inLanguage']]==expected
  assert set(versions.values())<=set(locs)
 assert len(titles)==258
 root=t.url
 t.keyboard.press('Tab')
 assert t.evaluate('document.activeElement.className')=='skip'
 t.keyboard.press('Enter')
 t.keyboard.press('Tab')
 assert t.evaluate('document.activeElement.hash')=='#demo'
 t.locator('#overview').evaluate('v=>v.play()')
 t.wait_for_timeout(500)
 print(t.evaluate('''()=>{let v=document.querySelector("#overview");return [v.currentTime,v.duration,v.textTracks[0].cues.length]}'''))
 t.locator('[data-seek="53"]').focus()
 t.keyboard.press('Enter')
 t.wait_for_function("document.activeElement.id==='overview' && document.activeElement.currentTime>=53")
 t.locator('#overview').evaluate('v=>v.pause()')
 for slug in ['','ml-index','funding-requirements','ml-video-tutorials','directory','ml-directory','screen-magnifier','ml-funding-requirements']:
  t.goto(root+(slug+'.html' if slug else ''),wait_until='domcontentloaded')
  for w in [320,390,768,940,1440]:
   t.set_viewport_size(dict(width=w,height=960))
   assert t.evaluate('document.documentElement.scrollWidth')<=w,(slug,w)
 t.locator('#display summary').click()
 t.select_option('#theme','contrast')
 t.select_option('#size','200')
 t.keyboard.press('Escape')
 t.locator('#save').click()
 t.goto(root+'directory.html')
 assert t.locator('#saved a').count()==1
 assert t.evaluate('document.documentElement.dataset.theme')=='contrast'
 t.fill('#query','magnifier')
 assert t.locator('#catalog li:visible').count()>=1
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
 t.locator('#menu-toggle').click()
 group=t.locator('#primary summary').first
 group.focus()
 t.keyboard.press('Enter')
 t.keyboard.press('Tab')
 assert t.evaluate("document.activeElement.closest('details').open")
 t.keyboard.press('Escape')
 assert group.evaluate("el=>el===document.activeElement")
 t.keyboard.press('Escape')
 assert t.locator('#primary').is_hidden()
 assert t.evaluate("document.activeElement.id")=='menu-toggle'
 t.locator('#display summary').click()
 t.locator('#clear').click()
 t.locator('#close-display').click()
 t.set_viewport_size(dict(width=1440,height=900))
 t.goto(root)
 assert t.locator('#primary').is_visible()
 t.locator('#primary summary').first.click()
 assert t.locator('#primary ul').first.is_visible()
 t.locator('.searchbox summary').click()
 t.locator('#site-term').fill('spreadsheet')
 t.keyboard.press('Enter')
 t.wait_for_url('**/directory.html#q=spreadsheet')
 t.wait_for_function("document.activeElement.id==='query'")
 assert 0<t.locator('#catalog li:visible').count()<128
 t.locator('.searchbox summary').click()
 t.locator('#site-term').fill('വീഡിയോ')
 t.keyboard.press('Enter')
 t.wait_for_function("document.querySelector('#query').value==='വീഡിയോ'")
 assert 0<t.locator('#catalog li:visible').count()<128
 t.goto(root+'accelin-reader.html')
 assert t.locator('.crumbs a').count()==2
 assert t.locator('.footgroups h2').count()==4
 for prefix in ('','ml-'):
  t.goto(root+prefix+'documentation.html')
  assert t.locator('main article a[href$="spoken-boot-and-dual-boot.html"]').count()>=1
  manual=t.locator('main article a[download]').get_attribute('href')
  response=t.request.get(root+manual)
  assert response.ok and response.body()==Path(manual).read_bytes()
  chapters=re.findall(r'^https://accelin.org/(.+?\.html)$',response.body().decode('utf8').replace('\r',''),re.M)[1:]
  assert len(set(chapters))==len(chapters)==22
  for chapter in chapters:
   assert t.locator('main article a[href="'+chapter+'"]').count()>=1
   assert 'class="contents"' in Path(chapter).read_text(encoding='utf8')
  t.goto(root+prefix+'accessibility-configuration.html')
  t.locator('.contents a').last.press('Enter')
  assert t.evaluate('document.activeElement.id')=='part-3'
  t.goto(root+prefix+'spoken-boot-and-dual-boot.html')
  assert 'Flite' in t.locator('main article').inner_text()
  jump=t.locator('.contents a').nth(1)
  jump.focus()
  t.keyboard.press('Enter')
  assert t.evaluate("document.activeElement.id")=='part-2'
  t.goto(root+prefix+'directory.html')
  t.fill('#query','initramfs')
  assert t.locator('#catalog a[href$="recovery-guide.html"]:visible').count()==1
  t.fill('#query','Flite')
  assert t.locator('#catalog a[href$="spoken-boot-and-dual-boot.html"]:visible').count()==1
 t.set_viewport_size({'width':320,'height':740})
 for prefix in ('','ml-'):
  for slug in ('support-accelin','public-roadmap','funding-requirements','volunteer-opportunities','media-resources-and-press-kit','technology-innovations','press-and-media','contribute-to-accelin'):
   t.goto(root+prefix+slug+'.html')
   assert t.locator('meta[name="twitter:card"]').count()==1
   for summary in t.locator('.project-item summary').all():
    summary.press('Enter')
    assert summary.evaluate('s=>s.parentElement.open')
   for brief in t.locator('a[download][href*="accelin-brief"]').all():
    assert t.request.get(root+brief.get_attribute('href')).ok
   t.evaluate("document.documentElement.style.fontSize='200%'")
   assert t.evaluate('document.documentElement.scrollWidth<=320'),prefix+slug
 print('tests complete')
 b.close()
