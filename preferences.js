(() => {
  const root = document.documentElement
  const ml = root.lang === 'ml'
  const byId = id => document.getElementById(id)
  const read = key => {
    try { return localStorage.getItem('accelin.'+key) } catch { return null }
  }
  function write(key,value) {
    try { localStorage.setItem('accelin.'+key,value); return true }
    catch { return false }
  }
  function display(theme,size) {
    root.dataset.theme = theme || 'auto'
    root.style.fontSize = (Number(size) >= 100 && Number(size) <= 200 ? size : 100)+'%'
  }
  display(read('theme'),read('size'))
  document.addEventListener('DOMContentLoaded', () => {
    const settings = byId('display')
    settings.hidden = false
    const theme = byId('theme'), size = byId('size')
    theme.value = root.dataset.theme
    size.value = parseInt(root.style.fontSize,10)
    theme.onchange = size.onchange = () => {
      display(theme.value,size.value)
      write('theme',theme.value)
      write('size',size.value)
    }
    byId('clear').onclick = () => {
      theme.value='auto'
      size.value='100'
      theme.onchange()
    }
    document.addEventListener('keydown',e=>{
      if(e.key==='Escape' && settings.open){
        settings.open=false
        settings.querySelector('summary').focus()
      }
    })
    settings.addEventListener('focusout',e=>{
      if(e.relatedTarget && !settings.contains(e.relatedTarget)) settings.open=false
    })
    const bookmarks = new Set((read('saved')||'').split(',').filter(Boolean))
    const name = path => path.split('/').pop().replace(/^ml-/,'')
    const button = byId('save')
    if(button){
      const key = name(location.pathname)
      button.hidden = false
      button.setAttribute('aria-pressed',bookmarks.has(key))
      button.onclick = () => {
        if(bookmarks.has(key)) bookmarks.delete(key)
        else bookmarks.add(key)
        const ok = write('saved',[...bookmarks].join(','))
        button.setAttribute('aria-pressed',bookmarks.has(key))
        byId('status').textContent = !ok ? (ml?'സൂക്ഷിക്കാനായില്ല':'Storage unavailable') :
          bookmarks.has(key) ? (ml?'സൂക്ഷിച്ചു':'Saved in All pages') : (ml?'നീക്കി':'Removed')
      }
    }
    const query=byId('query')
    if(query){
      byId('finder').hidden=false
      const items=[...document.querySelectorAll('#catalog li')]
      items.filter(item=>bookmarks.has(name(item.firstElementChild.href))).forEach(item=>byId('saved').append(item.cloneNode(true)))
      if(!byId('saved').children.length) byId('saved').append(Object.assign(document.createElement('li'),{textContent:ml?'ഇതുവരെ ഇല്ല':'No pages saved yet'}))
      query.oninput=()=>{
        for(const item of items) item.hidden=!item.textContent.toLowerCase().includes(query.value.trim().toLowerCase())
        for(const group of document.querySelectorAll('#catalog article')) group.hidden=!group.querySelector('li:not([hidden])')
        byId('count').textContent=items.filter(i=>!i.hidden).length+(ml?' ഫലങ്ങൾ':' results')
      }
      query.oninput()
    }
  })
})()
