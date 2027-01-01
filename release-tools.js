const mlRelease=document.documentElement.lang==='ml'
const comparisonTool=document.getElementById('compare')
if(comparisonTool){
  const fields=[...comparisonTool.querySelectorAll('input')]
  const result=document.getElementById('comparison')
  comparisonTool.hidden=false
  function resetComparison(){
    result.textContent=''
    for(const field of fields) field.removeAttribute('aria-invalid')
  }
  comparisonTool.addEventListener('input',resetComparison)
  document.getElementById('compare-now').onclick=()=>{
    resetComparison()
    const values=fields.map(field=>field.value.trim().toLowerCase())
    const invalid=values.findIndex(value=>!/^[0-9a-f]{64}$/.test(value))
    if(invalid!==-1){
      fields[invalid].setAttribute('aria-invalid','true')
      fields[invalid].focus()
      result.textContent=mlRelease?'0 മുതൽ 9 വരെയും A മുതൽ F വരെയും ഉള്ള 64 അക്ഷരങ്ങൾ നൽകുക.':'Enter exactly 64 hexadecimal characters using 0–9 and A–F.'
    }else if(values[0]===values[1]){
      result.textContent=mlRelease?'മൂല്യങ്ങൾ തുല്യമാണ്. ഉറവിടം പ്രത്യേകം പരിശോധിക്കുക.':'Values match. Verify the source separately.'
    }else{
      result.textContent=mlRelease?'മൂല്യങ്ങൾ വ്യത്യസ്തമാണ്. ഫയൽ ഉപയോഗിക്കരുത്.':'Mismatch. Stop and do not use the file.'
    }
  }
  document.getElementById('clear-hashes').onclick=()=>{
    for(const field of fields) field.value=''
    resetComparison()
    fields[0].focus()
  }
}
const readiness=document.getElementById('readiness')
if(readiness){
  const tasks=[...readiness.querySelectorAll('input')]
  function countTasks(){
    const done=tasks.filter(task=>task.checked).length
    readiness.querySelector('[role=status]').textContent=mlRelease?
      tasks.length+' ഇനങ്ങളിൽ '+done+' പരിശോധിച്ചു.':done+' of '+tasks.length+' items checked.'
  }
  readiness.addEventListener('change',countTasks)
  window.addEventListener('pageshow',countTasks)
}
