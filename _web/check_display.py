"""Exercise contrast controls in the local site preview using Edge."""
from threading import Thread
from playwright.sync_api import sync_playwright
from preview import Handler,ThreadingHTTPServer

# Measure solid text colors against the nearest opaque surface.
measure="""() => {
 const rgb=s=>s.match(/[0-9.]+/g).map(Number)
 const lum=s=>rgb(s).slice(0,3).map(v=>v/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4)
   .reduce((sum,x,i)=>sum+x*[.2126,.7152,.0722][i],0)
 const ratios=[]
 for(const el of document.querySelectorAll('a,button,summary,select,label,p,h1,h2,h3,em,th,td,li,legend,span')){
   if(!el.getClientRects().length || !el.innerText.trim())continue
   let node=el
   while(node && getComputedStyle(node).backgroundColor==='rgba(0, 0, 0, 0)')node=node.parentElement
   if(!node)continue
   const a=lum(getComputedStyle(el).color),b=lum(getComputedStyle(node).backgroundColor)
   ratios.push([(Math.max(a,b)+.05)/(Math.min(a,b)+.05),el.outerHTML.slice(0,90)])
 }
 return ratios.sort((a,b)=>a[0]-b[0])[0]
}"""

with ThreadingHTTPServer(('127.0.0.1',0),Handler) as server,sync_playwright() as p:
    Thread(target=server.serve_forever,daemon=True).start()
    b=p.chromium.launch(channel='msedge')
    t=b.new_page()
    root='http://127.0.0.1:'+str(server.server_port)+'/'
    errors=[]
    t.on('pageerror',lambda e:errors.append(str(e)))
    t.goto(root)
    t.keyboard.press('Tab')
    t.keyboard.press('Tab')
    assert t.evaluate("document.activeElement.id")=='contrast'
    t.keyboard.press('Space')
    assert t.locator('#contrast').get_attribute('aria-pressed')=='true'
    for slug in ['','ml-index.html','directory.html','funding-requirements.html','spoken-boot-and-dual-boot.html','ml-recovery-guide.html']:
        t.goto(root+slug)
        t.locator('#display summary').click()
        for theme in ['contrast','paper','yellow','gold','ocean','protan','deutan','tritan','mono','patterns','ice','sepia']:
            t.select_option('#theme',theme)
            assert t.evaluate('document.documentElement.dataset.palette')==theme
            ratio,element=t.evaluate(measure)
            print(slug or 'home',theme,round(ratio,2))
            assert ratio>=7,(theme,element,ratio)
    t.keyboard.press('Escape')
    assert t.evaluate("document.activeElement.tagName")=='SUMMARY'
    t.locator('#contrast').click()
    assert t.locator('#contrast').get_attribute('aria-pressed')=='false'
    t.locator('#contrast').click()
    assert t.evaluate('document.documentElement.dataset.palette')=='sepia'
    t.locator('#larger').click()
    assert t.inner_text('#percentage')=='112%'
    t.locator('#smaller').click()
    assert t.inner_text('#percentage')=='100%'
    t.locator('#display summary').click()
    for key in ['letter','line','word']:
        t.select_option('#'+key,'extra')
    for key in ['underline','motion']:
        t.check('#'+key)
    t.select_option('#size','200')
    t.set_viewport_size(dict(width=320,height=720))
    for slug in ['','ml-index.html','directory.html','ml-funding-requirements.html','ml-spoken-boot-and-dual-boot.html','recovery-guide.html']:
        t.goto(root+slug)
        t.locator('#display summary').click()
        assert t.evaluate('document.documentElement.dataset.palette')=='sepia'
        assert t.evaluate('document.documentElement.scrollWidth')==320,(slug,t.evaluate('document.documentElement.scrollWidth'))
    picker=t.locator('#theme-picker')
    popup=t.locator('#theme-popup')
    assert popup.is_hidden()
    picker.press('Enter')
    assert t.get_by_role('menuitemradio').count()==15
    assert popup.evaluate('m=>m.scrollWidth<=m.clientWidth')
    assert t.evaluate("document.activeElement.dataset.choice")=='sepia'
    t.keyboard.press('ArrowDown')
    assert t.evaluate("document.activeElement.dataset.choice")=='auto'
    t.keyboard.press('Escape')
    assert popup.is_hidden() and t.evaluate("document.activeElement.id")=='theme-picker'
    assert t.input_value('#theme')=='sepia'
    picker.press('ArrowUp')
    t.keyboard.press('Home')
    t.keyboard.press('ArrowUp')
    t.keyboard.press('ArrowUp')
    t.keyboard.press('Space')
    assert t.input_value('#theme')=='ice' and popup.is_hidden()
    t.goto(root+'ml-index.html')
    assert t.input_value('#theme')=='ice'
    picker.click()
    assert popup.locator('[aria-checked=true]').count()==1
    assert popup.evaluate('m=>m.scrollWidth<=m.clientWidth')
    t.keyboard.press('Tab')
    assert popup.is_hidden() and t.evaluate("document.activeElement.id")=='smaller'
    picker.click()
    t.mouse.click(1,1)
    assert popup.is_hidden()
    for value in t.locator('#theme option').evaluate_all('opts=>opts.map(o=>o.value)'):
        picker.click()
        popup.locator('[data-choice='+value+']').click()
        assert t.input_value('#theme')==value and popup.is_hidden()
    t.locator('#display summary').click()
    assert '?' not in picker.inner_text()
    t.select_option('#theme','patterns')
    t.reload()
    assert t.input_value('#theme')=='patterns'
    picker.press('Enter')
    t.keyboard.press('Home')
    t.keyboard.press('Enter')
    assert t.input_value('#theme')=='auto'
    assert t.inner_text('#percentage')=='200%'
    t.locator('#display summary').click()
    t.locator('#clear').click()
    assert t.inner_text('#percentage')=='100%'
    t.emulate_media(contrast='more',color_scheme='dark')
    t.wait_for_function("document.documentElement.dataset.palette==='contrast'",timeout=2000)
    t.emulate_media(contrast='more',color_scheme='light')
    t.wait_for_function("document.documentElement.dataset.palette==='paper'",timeout=2000)
    t.emulate_media(forced_colors='active')
    t.locator('#close-display').click()
    assert t.evaluate("document.activeElement.tagName")=='SUMMARY'
    assert not errors,errors
    print('Display checks passed')
    b.close()
    server.shutdown()
