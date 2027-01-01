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
  // These palettes style the interface only. Keep media in its original colors.
  const visionThemes=[
    ['protan','Protanopia · blue on ivory','പ്രോട്ടാനോപ്പിയ · ആനക്കൊമ്പ് നിറത്തിൽ നീല'],
    ['deutan','Deuteranopia · amber on navy','ഡ്യൂട്ടറാനോപ്പിയ · കടും നീലയിൽ സ്വർണമഞ്ഞ'],
    ['tritan','Tritanopia · plum on rose','ട്രൈറ്റാനോപ്പിയ · ഇളം പിങ്കിൽ കടും പർപ്പിൾ'],
    ['mono','Achromatopsia · grayscale','അക്രോമാറ്റോപ്സിയ · ചാരനിറങ്ങൾ'],
    ['patterns','Color-independent · shapes and patterns','നിറത്തെ ആശ്രയിക്കാത്ത രൂപങ്ങളും വരകളും']
  ]
  const palettes = [...visionThemes.map(([key])=>key),'contrast','paper','yellow','gold','ocean','ice','sepia']
  const sizes = [100,112,125,150,175,200]
  const defaults = {theme:'auto',size:'100',line:'normal',letter:'normal',word:'normal',underline:false,motion:false,ruler:false,highlight:false,reading:false,plain:false,shortcuts:false,pointer:'normal',keyset:'letters'}
  const options = {...defaults}
  for(const key of Object.keys(options)){
    const value = read(key)
    if(typeof defaults[key]==='boolean') options[key]=value==='true'
    else if(key==='theme' && ['auto','light','dark',...palettes].includes(value)) options.theme=value
    else if(key==='keyset' && value==='digits') options.keyset=value
    else if(key==='pointer' && ['large','extra'].includes(value)) options.pointer=value
    else if(key==='size' && sizes.map(String).includes(value)) options.size=value
    else if(['word','line','letter'].includes(key) && ['wide','extra'].includes(value)) options[key]=value
  }
  const more = matchMedia('(prefers-contrast: more)')
  const dark = matchMedia('(prefers-color-scheme: dark)')
  let preferred = palettes.includes(read('palette')) ? read('palette') : 'contrast'
  let previous = ['auto','light','dark'].includes(read('previous')) ? read('previous') : 'auto'
  function apply(){
    Object.assign(root.dataset,options)
    root.style.fontSize=options.size+'%'
    const automatic=options.theme==='auto' && more.matches
    root.dataset.palette=automatic ? (dark.matches?'contrast':'paper') :
      palettes.includes(options.theme) ? options.theme : ''
  }
  apply()
  document.addEventListener('DOMContentLoaded', () => {
    const settings=byId('display')
    const toggle=byId('contrast')
    const status=byId('display-status')
    // Reuse the localized settings list and its persistence handler.
    const themes=byId('theme')
    themes.options[0].textContent=ml?'ഡിഫോൾട്ട് തീം പുനഃസ്ഥാപിക്കുക · സിസ്റ്റം അനുസരിച്ച്':'Restore default theme · Follow system'
    const beforeIce=themes.querySelector('[value=ice]')
    for(const [key,en,mal] of visionThemes){
      themes.add(new Option(ml?mal:en,key),beforeIce)
    }
    const picker=document.createElement('button')
    const popup=document.createElement('div')
    const label=ml?'പ്രാപ്യതാ തീമുകൾ':'Accessibility themes'
    picker.id='theme-picker'
    picker.type='button'
    picker.textContent=label
    picker.setAttribute('aria-haspopup','menu')
    picker.setAttribute('aria-controls','theme-popup')
    picker.setAttribute('aria-expanded','false')
    popup.id='theme-popup'
    popup.setAttribute('role','menu')
    popup.setAttribute('aria-label',label)
    popup.hidden=true
    toggle.after(picker,popup)
    function dismiss(restore){
      popup.hidden=true
      picker.setAttribute('aria-expanded','false')
      if(restore) picker.focus()
    }
    const items=Array.from(themes.options,choice=>{
      const item=document.createElement('button')
      item.type='button'
      item.tabIndex=-1
      item.setAttribute('role','menuitemradio')
      item.dataset.choice=choice.value
      item.textContent=choice.textContent
      item.onclick=()=>{
        themes.value=choice.value
        themes.dispatchEvent(new Event('change',{bubbles:true}))
        dismiss(true)
      }
      popup.append(item)
      return item
    })
    function openThemes(index){
      popup.hidden=false
      picker.setAttribute('aria-expanded','true')
      items[index].focus()
    }
    picker.onclick=()=>popup.hidden ? openThemes(themes.selectedIndex) : dismiss(true)
    picker.onkeydown=e=>{
      if(!['ArrowDown','ArrowUp'].includes(e.key)) return
      e.preventDefault()
      openThemes(e.key==='ArrowDown'?0:items.length-1)
    }
    popup.onkeydown=e=>{
      const i=items.indexOf(e.target)
      if(e.key==='Tab'){
        dismiss(true)
        return
      }
      if(e.key==='Escape'){
        e.preventDefault()
        dismiss(true)
        return
      }
      const target={ArrowDown:(i+1)%items.length,ArrowUp:(i+items.length-1)%items.length,
                    Home:0,End:items.length-1}[e.key]
      if(typeof target==='number'){
        e.preventDefault()
        items[target].focus()
      }
    }
    function outside(e){
      if(!popup.hidden && !popup.contains(e.target) && e.target!==picker) dismiss(false)
    }
    document.addEventListener('pointerdown',outside)
    document.addEventListener('focusin',outside)
    const tr=(en,mal)=>ml?mal:en
    const tools=byId('clear').parentElement
    const add=(tag,id,text)=>{
      const node=document.createElement(tag)
      node.id=id
      node.textContent=text
      tools.insertBefore(node,byId('clear'))
      return node
    }
    for(const [key,label] of [
      ['ruler',tr('Reading ruler · follows pointer or keyboard focus','വായനാ വര · പോയിന്ററിനോ ഫോക്കസിനോ ഒപ്പം നീങ്ങും')],
      ['highlight',tr('Emphasize keyboard focus','കീബോർഡ് ഫോക്കസ് എടുത്തുകാണിക്കുക')],
      ['reading',tr('Reading mode · hide sidebars and decorative images','വായനാ മോഡ് · വശത്തെ മെനുവും അലങ്കാര ചിത്രങ്ങളും മറയ്ക്കുക')],
      ['plain',tr('Dyslexia-friendly reading · simple type and more spacing','വായിക്കാൻ ലളിതമായ അക്ഷരങ്ങളും കൂടുതൽ ഇടവും')],
      ['shortcuts',tr('Enable Alt + Shift shortcuts','Alt + Shift കുറുക്കുവഴികൾ പ്രവർത്തനക്ഷമമാക്കുക')]
    ]){
      const input=document.createElement('input')
      input.type='checkbox'
      input.id=key
      add('label',key+'-label',' '+label).prepend(input)
    }
    // Allow a second key layout without changing the default shortcut behavior.
    const layoutKeys=document.createElement('select')
    layoutKeys.id='keyset'
    layoutKeys.add(new Option(tr('D, T, R, M','D, T, R, M'),'letters'))
    layoutKeys.add(new Option('1, 2, 3, 4','digits'))
    add('label','keys-label',tr('Alt + Shift · display, themes, ruler, reading mode','Alt + Shift · കാഴ്ച, തീം, വായനാ വര, വായനാ മോഡ്')).append(layoutKeys)
    const pointer=document.createElement('select')
    pointer.id='pointer'
    pointer.add(new Option(tr('System default','സിസ്റ്റം ക്രമീകരണം'),'normal'))
    pointer.add(new Option(tr('Large','വലുത്'),'large'))
    pointer.add(new Option(tr('Extra large','വളരെ വലുത്'),'extra'))
    add('label','pointer-label',tr('Mouse pointer','മൗസ് പോയിന്റർ')).append(pointer)

    const rule=document.createElement('div')
    rule.id='reading-rule'
    rule.setAttribute('aria-hidden','true')
    document.body.append(rule)
    const moveRule=y=>{rule.style.top=Math.max(0,Math.min(innerHeight-4,y))+'px'}
    document.addEventListener('pointermove',e=>{
      if(options.ruler && e.pointerType!=='touch') moveRule(e.clientY+16)
    })
    function followFocus(){
      if(!options.ruler) return
      const box=document.activeElement.getBoundingClientRect()
      moveRule(box.bottom>0 && box.bottom<innerHeight ? box.bottom+5 : innerHeight/2)
    }
    document.addEventListener('focusin',()=>requestAnimationFrame(followFocus))
    window.addEventListener('resize',followFocus)
    document.addEventListener('keydown',e=>{
      if(!options.shortcuts || !e.altKey || !e.shiftKey || e.ctrlKey || e.metaKey ||
         e.repeat || e.defaultPrevented || e.target.closest('input,textarea,select,[contenteditable]')) return
      const key=options.keyset==='digits'?({Digit1:'KeyD',Digit2:'KeyT',Digit3:'KeyR',Digit4:'KeyM'})[e.code]:e.code
      if(!['KeyD','KeyT','KeyR','KeyM'].includes(key)) return
      e.preventDefault()
      if(key==='KeyT') openThemes(themes.selectedIndex)
      else if(key==='KeyD'){
        settings.open=true
        settings.querySelector('summary').focus()
      }else{
        const id=key==='KeyR'?'ruler':'reading'
        options[id]=!options[id]
        const name=id==='ruler'?tr('Reading ruler','വായനാ വര'):tr('Reading mode','വായനാ മോഡ്')
        update(name+' '+(options[id]?tr('on','ഓൺ'):tr('off','ഓഫ്')))
      }
    })

    for(const [id,en,mal] of [['theme','Colors and text','നിറങ്ങളും അക്ഷരങ്ങളും'],['ruler','Reading aids','വായനാ സഹായങ്ങൾ'],['shortcuts','Keyboard shortcuts','കുറുക്കുവഴികൾ']]){
      const heading=document.createElement('strong')
      heading.className='settings-group'
      heading.textContent=tr(en,mal)
      byId(id).closest('label').before(heading)
    }
    const transferTitle=add('strong','transfer-title',tr('Transfer or reset','മാറ്റുകയോ പുനഃസ്ഥാപിക്കുകയോ ചെയ്യുക'))
    transferTitle.className='settings-group'
    const download=add('button','export-display',tr('Export settings','ക്രമീകരണങ്ങൾ ഡൗൺലോഡ് ചെയ്യുക'))
    const upload=add('button','import-display',tr('Import settings','ക്രമീകരണങ്ങൾ ഇറക്കുമതി ചെയ്യുക'))
    const file=document.createElement('input')
    file.type='file'
    file.accept='.json,application/json'
    file.hidden=true
    tools.append(file)
    const result=add('p','transfer-result','')
    result.setAttribute('aria-hidden','true')
    download.onclick=()=>{
      const data=JSON.stringify({version:1,options,previous,preferred},null,2)
      const link=document.createElement('a')
      link.href=URL.createObjectURL(new Blob([data],{type:'application/json'}))
      link.download='accelin-display.json'
      link.click()
      setTimeout(()=>URL.revokeObjectURL(link.href),30000)
    }
    upload.onclick=()=>file.click()
    file.onchange=async()=>{
      const source=file.files[0]
      if(!source) return
      file.value=''
      try{
        if(source.size>16384) throw Error()
        const data=JSON.parse(await source.text())
        if(data.version!==1 || !palettes.includes(data.preferred) ||
           !['light','dark','auto'].includes(data.previous)) throw Error()
        const next={}
        for(const key of Object.keys(defaults)){
          const value=key==='keyset' && !('keyset' in data.options)?'letters':data.options[key]
          if(typeof defaults[key]==='boolean' ? typeof value!=='boolean' :
             !Array.from(byId(key).options).some(o=>o.value===value)) throw Error()
          next[key]=value
        }
        Object.assign(options,next)
        previous=data.previous
        preferred=data.preferred
        update(tr('Settings imported','ക്രമീകരണങ്ങൾ ലഭിച്ചു'))
        result.textContent=status.textContent
      }catch{
        status.textContent=result.textContent=tr('Choose a valid Accelin display JSON file. Settings unchanged.','ശരിയായ ആക്സെലിൻ JSON ഫയൽ തിരഞ്ഞെടുക്കുക. ക്രമീകരണങ്ങൾ മാറ്റിയിട്ടില്ല.')
      }
    }
    function sync(){
      if(options.ruler) requestAnimationFrame(followFocus)
      apply()
      for(const key in options){
        const control=byId(key)
        if(control.type==='checkbox') control.checked=options[key]
        else control.value=options[key]
      }
      for(const item of items) item.setAttribute('aria-checked',item.dataset.choice===options.theme)
      picker.setAttribute('aria-label',label+' ? '+themes.selectedOptions[0].textContent)
      toggle.setAttribute('aria-pressed',Boolean(root.dataset.palette))
      byId('percentage').textContent=options.size+'%'
      byId('smaller').setAttribute('aria-disabled',options.size==='100')
      byId('larger').setAttribute('aria-disabled',options.size==='200')
    }
    function update(message){
      result.textContent=''
      sync()
      const saved=Object.entries({...options,previous,palette:preferred}).map(([k,v])=>write(k,v)).every(Boolean)
      status.textContent=message+(saved?'':ml?' ഈ താളിൽ മാത്രം.':' This page only. Storage unavailable.')
    }
    function themeName(){
      const choice=root.dataset.palette || options.theme
      return [...byId('theme').options].find(o=>o.value===choice).textContent
    }
    for(const key in options){
      const control=byId(key)
      control.onchange=()=>{
        if(key==='theme'){
          if(!palettes.includes(options.theme)) previous=options.theme
          if(palettes.includes(control.value)) preferred=control.value
        }
        options[key]=control.type==='checkbox'?control.checked:control.value
        const value=control.type==='checkbox'?(control.checked?(ml?'ഓൺ':'On'):(ml?'ഓഫ്':'Off')):control.selectedOptions[0].textContent
        update((control.type==='checkbox'?control.labels[0].textContent:control.labels[0].firstChild.textContent).trim()+' '+value)
      }
    }
    toggle.onclick=()=>{
      if(root.dataset.palette){
        preferred=root.dataset.palette
        options.theme=previous==='auto' && more.matches ? (dark.matches?'dark':'light') : previous
      } else {
        previous=options.theme
        options.theme=preferred
      }
      apply()
      update(themeName())
    }
    for(const [id,step] of [['smaller',-1],['larger',1]]){
      byId(id).onclick=()=>{
        const next=sizes[sizes.indexOf(Number(options.size))+step]
        if(!next) return
        options.size=String(next)
        update((ml?'അക്ഷര വലുപ്പം ':'Text size ')+next+'%')
      }
    }
    byId('clear').onclick=()=>{
      Object.assign(options,defaults)
      previous='auto'
      preferred='contrast'
      update(ml?'കാഴ്ചാ ക്രമീകരണം പുനഃസ്ഥാപിച്ചു':'Display settings reset to system defaults')
    }
    function close(){
      settings.open=false
      settings.querySelector('summary').focus()
    }
    byId('close-display').onclick=close
    settings.addEventListener('keydown',e=>{if(e.key==='Escape') close()})
    for(const media of [more,dark]) media.addEventListener('change',sync)
    // Restore the latest preferences when returning via the browser back button.
    window.addEventListener('pageshow',event=>{
      if(event.persisted && read('theme')){
        for(const key of Object.keys(options)){
          const value=read(key)
          const control=byId(key)
          if(control.type==='checkbox') options[key]=value==='true'
          else if([...control.options].some(o=>o.value===value)) options[key]=value
        }
        if(palettes.includes(read('palette'))) preferred=read('palette')
        if(['auto','dark','light'].includes(read('previous'))) previous=read('previous')
        sync()
      }
    })
    sync()
    byId('access').hidden=false
    // Enhance direct screenshot links without removing their no-script fallback.
    const shots=[...document.querySelectorAll('a > img.shot')]
    if(shots.length && window.HTMLDialogElement){
      const viewer=document.createElement('dialog')
      viewer.id='gallery'
      viewer.setAttribute('aria-label',tr('Screenshot viewer','ചിത്രങ്ങൾ'))
      const closeView=document.createElement('button')
      closeView.textContent=tr('Close viewer','അടയ്ക്കുക')
      closeView.onclick=()=>viewer.close()
      const picture=document.createElement('img')
      picture.alt=''
      const description=document.createElement('p')
      description.setAttribute('role','status')
      description.id='image-note'
      viewer.setAttribute('aria-describedby',description.id)
      let current=0
      function showImage(i){
        current=(i+shots.length)%shots.length
        picture.src=shots[current].src
        description.textContent=(current+1)+' / '+shots.length+' · '+shots[current].alt
        viewer.scrollTop=0
      }
      const bar=document.createElement('div')
      bar.className='links'
      bar.append(closeView)
      for(const delta of [-1,1]){
        const button=document.createElement('button')
        button.textContent=delta<0?tr('Previous image','മുൻ ചിത്രം'):tr('Next image','അടുത്ത ചിത്രം')
        button.onclick=()=>showImage(current+delta)
        bar.append(button)
      }
      viewer.append(bar,description,picture)
      document.body.append(viewer)
      viewer.onkeydown=e=>{
        if(!['ArrowLeft','ArrowRight'].includes(e.key)) return
        e.preventDefault()
        showImage(current+(e.key==='ArrowRight'?1:-1))
      }
      shots.forEach((shot,index)=>{
        const anchor=shot.parentElement
        anchor.setAttribute('aria-haspopup','dialog')
        anchor.onclick=e=>{
          if(e.ctrlKey||e.shiftKey||e.metaKey||e.altKey)return
          e.preventDefault()
          showImage(index)
          viewer.showModal()
        }
      })
    }
    const settingsLink=byId('open-settings')
    if(settingsLink){
      settingsLink.hidden=false
      settingsLink.onclick=()=>{
        settings.open=true
        themes.focus()
      }
    }
    const mast=document.querySelector('.mast')
    const primary=byId('primary')
    const toggleMenu=byId('menu-toggle')
    const groups=[...mast.querySelectorAll('details')]
    const search=byId('site-search')
    search.parentElement.hidden=false
    function collapse(except=null){
      for(const group of groups) if(group!==except) group.open=false
    }
    function menu(open){
      toggleMenu.setAttribute('aria-expanded',String(open))
      primary.hidden=!open
      collapse()
    }
    // Match the compact menu to available space, including enlarged text.
    function layout(){
      const compact=mast.clientWidth < parseFloat(getComputedStyle(root).fontSize)*69
      if(compact===toggleMenu.hidden){
        toggleMenu.hidden=!compact
        menu(!compact)
      }
    }
    layout()
    new ResizeObserver(layout).observe(mast)
    toggleMenu.onclick=()=>menu(primary.hidden)
    for(const group of groups){
      group.addEventListener('toggle',()=>{
        if(group.open) collapse(group)
      })
      group.addEventListener('focusout',event=>{
        if(event.relatedTarget && !group.contains(event.relatedTarget)) group.open=false
      })
    }
    document.addEventListener('click',e=>collapse(e.target.closest('.mast details')))
    mast.addEventListener('keydown',e=>{
      if(e.key!=='Escape') return
      const group=e.target.closest('details[open]')
      if(group){
        group.open=false
        group.querySelector('summary').focus()
      } else if(!toggleMenu.hidden && !primary.hidden){
        menu(false)
        toggleMenu.focus()
      }
    })
    // Keep ordinary navigation links and Tab order alongside arrow navigation.
    primary.addEventListener('keydown',event=>{
      if(event.altKey||event.ctrlKey||event.metaKey||event.shiftKey) return
      const key=event.key
      const group=event.target.closest('details')
      const top=[...primary.querySelectorAll('summary,:scope > a')]
      const trigger=group?group.querySelector('summary'):event.target
      if(key==='ArrowLeft'||key==='ArrowRight'){
        event.preventDefault()
        const delta=key==='ArrowRight'?1:-1
        const target=top[(top.indexOf(trigger)+delta+top.length)%top.length]
        collapse()
        target.focus()
        return
      }
      if(!group||!['ArrowDown','ArrowUp','Home','End'].includes(key)) return
      event.preventDefault()
      group.open=true
      const links=[...group.querySelectorAll('a')]
      const index=links.indexOf(event.target)
      const next={Home:0,End:links.length-1,ArrowDown:(index+1)%links.length,
        ArrowUp:index<=0?links.length-1:index-1}
      links[next[key]].focus()
    })

    // Load the public title index once on demand. Search words stay in the browser.
    const termInput=byId('site-term')
    const matches=document.createElement('ul')
    const count=document.createElement('span')
    count.className='sr'
    count.setAttribute('role','status')
    matches.id='suggestions'
    matches.hidden=true
    matches.setAttribute('aria-label',tr('Suggested pages','നിർദേശിക്കുന്ന താളുകൾ'))
    termInput.setAttribute('autocomplete','off')
    termInput.parentElement.after(count,matches)
    let titles,revision=0
    const hideMatches=()=>{
      revision++
      matches.hidden=true
      matches.replaceChildren()
      count.textContent=''
    }
    termInput.addEventListener('input',async()=>{
      hideMatches()
      const current=revision
      const query=termInput.value.trim().normalize().toLowerCase()
      if(query.length<2) return
      try{
        titles??=fetch(search.action).then(response=>{
          if(!response.ok) throw Error()
          return response.text()
        }).then(html=>{
          const directory=document.createElement('template')
          directory.innerHTML=html
          return [...directory.content.querySelectorAll('#catalog li a')].map(a=>[a.textContent,a.getAttribute('href')])
        })
        const index=await titles
        if(current!==revision||!termInput.closest('details').open) return
        for(const [text,href] of index){
          if(!text.normalize().toLowerCase().includes(query)||!/^[a-z0-9-]+\.html$/.test(href)) continue
          const a=document.createElement('a')
          a.textContent=text
          a.href=href
          const li=document.createElement('li')
          li.append(a)
          matches.append(li)
          if(matches.children.length===5) break
        }
        const n=matches.children.length
        matches.hidden=!n
        count.textContent=n?n+tr(' suggestions. Down arrow to explore.',' നിർദേശങ്ങൾ. താഴേക്കുള്ള അമ്പ് അമർത്തുക.'):
          tr('Press Enter to search all pages.','എല്ലാ താളുകളിലും തിരയാൻ Enter അമർത്തുക.')
      }catch{titles=null}
    })
    search.parentElement.addEventListener('toggle',()=>{if(!search.parentElement.open) hideMatches()})
    search.addEventListener('keydown',event=>{
      if(matches.hidden) return
      const choices=[termInput,...matches.querySelectorAll('a')]
      const index=choices.indexOf(event.target)
      if(index<0) return
      if(event.key==='Escape'){
        event.preventDefault()
        event.stopPropagation()
        hideMatches()
        termInput.focus()
      }else if(['ArrowDown','ArrowUp'].includes(event.key)){
        event.preventDefault()
        choices[(index+(event.key==='ArrowDown'?1:-1)+choices.length)%choices.length].focus()
      }
    })
    // Keep search terms out of requests and access logs.
    search.onsubmit=e=>{
      e.preventDefault()
      const term=byId('site-term').value.trim()
      if(!term) return byId('site-term').focus()
      const url=new URL(search.action)
      url.hash=new URLSearchParams({q:term}).toString()
      if(location.href===url.href) showResults()
      else location.assign(url)
    }
    function showResults(){
      const term=new URLSearchParams(location.hash.slice(1)).get('q')
      if(!term || !byId('query')) return
      collapse()
      const input=byId('query')
      input.value=term.slice(0,100)
      input.oninput()
      input.focus()
      input.scrollIntoView({block:'center'})
    }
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
    // Keep the recorded speech and the separate narrated edition from competing.
    const media=[...document.querySelectorAll('.recording video,.recording audio')]
    for(const playing of media) playing.addEventListener('play',()=>{
      for(const other of media) if(other!==playing && !other.paused) other.pause()
    })
    for(const clip of document.querySelectorAll('.recording')){
      const video=clip.querySelector('video')
      const controls=clip.querySelector('.transport')
      const message=clip.querySelector('.clip-status')
      const clipName=video.getAttribute('aria-label')
      for(const control of clip.querySelectorAll('.transport button,summary')){
        control.setAttribute('aria-label',control.textContent.trim()+' · '+clipName)
      }
      controls.querySelector('select').setAttribute('aria-label',tr('Speed','വേഗം')+' · '+clipName)
      controls.hidden=false
      controls.querySelector('select').onchange=e=>{video.playbackRate=Number(e.target.value)}
      const seek=async (time,play)=>{
        try{
          if(video.readyState===0){
            await new Promise((resolve,reject)=>{
              const stop=new AbortController()
              const finish=fn=>()=>{stop.abort();fn()}
              video.addEventListener('loadedmetadata',finish(resolve),{signal:stop.signal})
              video.addEventListener('error',finish(reject),{signal:stop.signal})
              video.load()
            })
          }
          video.currentTime=Math.min(video.duration,Math.max(0,time))
          if(play){await video.play(); video.focus()}
          else message.textContent=Math.floor(video.currentTime)+(ml?' സെക്കൻഡ്':' seconds')
        }catch{
          message.textContent=ml?'വീഡിയോ തുറക്കാനായില്ല. MP4 ഡൗൺലോഡ് ചെയ്യുക.':'Could not play video. Try the MP4 download.'
        }
      }
      for(const step of controls.querySelectorAll('button')){
        step.onclick=()=>seek(video.currentTime+Number(step.dataset.step),false)
      }
      for(const jump of clip.querySelectorAll('[data-jump]')){
        jump.onclick=e=>{
          if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return
          e.preventDefault()
          seek(Number(jump.dataset.jump),true)
        }
      }
    }
    const chapters=byId('chapters')
    if(chapters){
      const player=byId('overview')
      chapters.hidden=false
      for(const button of chapters.querySelectorAll('button')){
        button.onclick=async ()=>{
          const status=byId('play-status')
          try {
            player.currentTime=Number(button.dataset.seek)
            await player.play()
            player.focus()
          } catch {
            status.textContent=ml?'വീഡിയോ തുറക്കാൻ MP4 ലിങ്ക് ഉപയോഗിക്കുക':'Try the Open MP4 link to play this recording.'
          }
        }
      }
    }
    const query=byId('query')
    if(query){
      byId('finder').hidden=false
      const items=[...document.querySelectorAll('#catalog li')]
      items.filter(item=>bookmarks.has(name(item.firstElementChild.href))).forEach(item=>byId('saved').append(item.cloneNode(true)))
      if(!byId('saved').children.length) byId('saved').append(Object.assign(document.createElement('li'),{textContent:ml?'ഇതുവരെ ഇല്ല':'No pages saved yet'}))
      function clearFragment(){
        if(location.hash.startsWith('#q=')) history.replaceState(null,'',location.pathname+location.search)
      }
      query.addEventListener('input',clearFragment)
      byId('reset-query').onclick=()=>{
        clearFragment()
        query.value=''
        query.oninput()
        query.focus()
      }
      query.oninput=()=>{
        const words=query.value.trim().normalize().toLowerCase().split(/\s+/)
        document.querySelector('.topics').hidden=!!query.value.trim()
        for(const item of items) item.hidden=!words.every(word=>item.dataset.terms.normalize().toLowerCase().includes(word))
        for(const group of document.querySelectorAll('#catalog article')) group.hidden=!group.querySelector('li:not([hidden])')
        const count=items.filter(i=>!i.hidden).length
        byId('count').textContent=count ? count+(ml?' ഫലങ്ങൾ':count===1?' result':' results') :
          (ml?'ഫലങ്ങളില്ല. മറ്റൊരു വാക്ക് പരീക്ഷിക്കുക.':'No matches. Try a different word.')
      }
      query.oninput()
      window.addEventListener('hashchange',showResults)
      showResults()
    }
  })
})()
