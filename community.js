document.addEventListener('DOMContentLoaded',()=>{
  const draft=document.querySelector('.draft')
  if(!draft) return
  const ml=document.documentElement.lang==='ml'
  const fields=[...draft.querySelectorAll('textarea:not([readonly])')]
  const preview=draft.querySelector('[data-preview]')
  const output=preview.querySelector('textarea')
  const status=draft.querySelector('[role=status]')
  const actions=draft.querySelector('[data-actions]')
  actions.hidden=false
  draft.addEventListener('input',()=>{
    preview.hidden=true
    output.value=''
    status.textContent=''
  })
  function review(){
    preview.hidden=false
    output.focus()
    output.select()
  }
  actions.addEventListener('click',async event=>{
    const action=event.target.dataset.action
    if(!action) return
    const parts=fields.filter(field=>field.value.trim()).map(field=>
      field.labels[0].textContent+'\n'+field.value.trim())
    if(!parts.length){
      status.textContent=ml?'ആദ്യം കരടിൽ എന്തെങ്കിലും എഴുതുക.':'Enter some text before continuing.'
      fields[0].focus()
      return
    }
    const text=parts.join('\n\n')+'\n'
    output.value=text
    status.textContent=''
    if(action==='review') review()
    if(action==='copy'){
      try{
        await navigator.clipboard.writeText(text)
        status.textContent=ml?'കരട് പകർത്തി.':'Draft copied.'
      }catch{
        review()
        status.textContent=ml?'തിരഞ്ഞെടുത്ത കരട് പകർത്താൻ കോപ്പി കമാൻഡ് ഉപയോഗിക്കുക.':'Use your copy command on the selected draft.'
      }
    }
    if(action==='download'){
      const link=document.createElement('a')
      link.download='accelin-draft-'+document.documentElement.lang+'.txt'
      link.href=URL.createObjectURL(new Blob([text],{type:'text/plain;charset=utf-8'}))
      link.click()
      setTimeout(()=>URL.revokeObjectURL(link.href),30000)
      status.textContent=ml?'ഡൗൺലോഡ് ആരംഭിച്ചു.':'Draft download requested.'
    }
  })
})
