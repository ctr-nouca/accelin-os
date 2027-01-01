"""Public planning material only. No build distribution or enrollment."""
from pathlib import Path


def beta_page(l,links):
    def t(en,ml):
        return (en,ml)[l]

    status=t('Enrollment is closed. No public beta, installer or release date is available.',
             'രജിസ്ട്രേഷൻ തുറന്നിട്ടില്ല. പൊതു ബീറ്റയോ ഇൻസ്റ്റാളറോ റിലീസ് തീയതിയോ ലഭ്യമല്ല.')
    stages=[
        t('Now · Review the demonstrations and suggest a task that matters to you.',
          'ഇപ്പോൾ · പ്രദർശനങ്ങൾ പരിശോധിച്ച് നിങ്ങൾക്ക് പ്രധാനപ്പെട്ട ഒരു ജോലി നിർദേശിക്കുക.'),
        t('After funding · Prepare a private evaluation build, select test devices and document known barriers.',
          'ധനസഹായം ലഭിച്ചാൽ · സ്വകാര്യ പരീക്ഷണ പതിപ്പ് തയ്യാറാക്കുക, ഉപകരണങ്ങൾ തിരഞ്ഞെടുക്കുക, അറിയാവുന്ന തടസ്സങ്ങൾ രേഖപ്പെടുത്തുക.'),
        t('Before any public beta · Review accessibility results, recovery options, distribution permissions and release files. Publication requires a separate decision.',
          'പൊതു ബീറ്റയ്ക്ക് മുമ്പ് · പ്രാപ്യതാ ഫലങ്ങൾ, വീണ്ടെടുക്കൽ മാർഗങ്ങൾ, വിതരണ അനുമതികൾ, റിലീസ് ഫയലുകൾ എന്നിവ പരിശോധിക്കുക. പ്രസിദ്ധീകരണത്തിന് പ്രത്യേക തീരുമാനം വേണം.')]
    practice=t('Practice now with the Calc recording','കാൽക്ക് വീഡിയോ ഉപയോഗിച്ച് ഇപ്പോൾ പരിശീലിക്കാം')
    steps=[
        t('Open Video tutorials and find the separate Calc clip. Choose the original video or read its English transcript.',
          'വീഡിയോ പാഠങ്ങളിൽ പ്രത്യേക കാൽക്ക് വീഡിയോ കണ്ടെത്തുക. യഥാർത്ഥ വീഡിയോ കാണുകയോ ഇംഗ്ലീഷ് എഴുത്തുപതിപ്പ് വായിക്കുകയോ ചെയ്യുക.'),
        t('At 0:14 follow A1 with 100. At 0:24 follow B1 with 200. At 0:41 the first row shows 100, 200 and 300.',
          '0:14 ൽ A1 ലെ 100 ഉം 0:24 ൽ B1 ലെ 200 ഉം ശ്രദ്ധിക്കുക. 0:41 ൽ ആദ്യ വരിയിൽ 100, 200, 300 എന്നിവ കാണാം.'),
        t('Could you identify the result and its cell independently? Note the first unclear timestamp. Label this a recording review. It cannot establish how a device performs.',
          'ഫലവും അതിന്റെ സെല്ലും സ്വതന്ത്രമായി തിരിച്ചറിയാനായോ? ആദ്യം വ്യക്തത നഷ്ടപ്പെട്ട സമയം കുറിക്കുക. ഇത് വീഡിയോ അവലോകനമാണെന്ന് രേഖപ്പെടുത്തുക. ഇതിലൂടെ ഉപകരണത്തിന്റെ പ്രകടനം ഉറപ്പിക്കാനാവില്ല.')]
    future=t('Proposed tests for a future evaluation','ഭാവിയിലെ പരീക്ഷണത്തിനുള്ള നിർദേശങ്ങൾ')
    caution=t('Use only an authorized evaluation build on a designated test device. Stop before confirming an unknown action or risking data loss. Mark unavailable tasks as untested.',
              'അനുമതിയുള്ള പരീക്ഷണ പതിപ്പും അതിനായി തിരഞ്ഞെടുത്ത ഉപകരണവും മാത്രം ഉപയോഗിക്കുക. ഫലം വ്യക്തമല്ലാത്തതോ ഡാറ്റ നഷ്ടപ്പെടാവുന്നതോ ആയ പ്രവൃത്തി സ്ഥിരീകരിക്കുന്നതിന് മുമ്പ് നിർത്തുക. ലഭ്യമല്ലാത്ത ജോലികൾ പരിശോധിച്ചിട്ടില്ലെന്ന് രേഖപ്പെടുത്തുക.')
    cases=[
        t('Boot menu · Move one item, then press F2. Does the repeated name match the current selection without an older announcement taking over?',
          'ബൂട്ട് മെനു · അടുത്ത ഇനത്തിലേക്ക് നീങ്ങി F2 അമർത്തുക. പഴയ അറിയിപ്പ് ഇടയിൽ വരാതെ നിലവിലെ ഇനത്തിന്റെ പേര് വീണ്ടും കേൾക്കുന്നുണ്ടോ?'),
        t('Installer · Before any disk changes, check whether the destination, capacity, warning and cancel action are identifiable using the keyboard alone.',
          'ഇൻസ്റ്റാളർ · ഡിസ്കിൽ മാറ്റം വരുത്തും മുമ്പ് കീബോർഡ് മാത്രം ഉപയോഗിച്ച് ലക്ഷ്യ ഡ്രൈവ്, ശേഷി, മുന്നറിയിപ്പ്, റദ്ദാക്കാനുള്ള മാർഗം എന്നിവ തിരിച്ചറിയാമോ എന്ന് പരിശോധിക്കുക.'),
        t('Sign-in · Check that focus reaches the password field and the test password stays private. Do not record or share credentials.',
          'പ്രവേശനം · പാസ്‌വേഡ് ഫീൽഡിൽ ഫോക്കസ് എത്തുന്നുണ്ടോ എന്നും പരീക്ഷണ പാസ്‌വേഡ് രഹസ്യമായി തുടരുന്നുണ്ടോ എന്നും പരിശോധിക്കുക. പ്രവേശന വിവരങ്ങൾ റെക്കോർഡ് ചെയ്യുകയോ പങ്കിടുകയോ ചെയ്യരുത്.'),
        t('Low vision · At 200% magnification, follow focus between controls and check that labels and the active control remain visible.',
          'കാഴ്ചക്കുറവ് · 200% വലുപ്പത്തിൽ നിയന്ത്രണങ്ങൾക്കിടയിൽ ഫോക്കസ് മാറുമ്പോൾ പേരുകളും നിലവിലെ നിയന്ത്രണവും കാണാമോ എന്ന് പരിശോധിക്കുക.'),
        t('Recovery · In a supervised session, identify the option to restart the reader and return without closing an application. Emergency initramfs speech remains planned.',
          'വീണ്ടെടുക്കൽ · മേൽനോട്ടത്തിലുള്ള പരീക്ഷണത്തിൽ റീഡർ വീണ്ടും തുടങ്ങാനുള്ള ഓപ്ഷൻ തിരിച്ചറിഞ്ഞ് ആപ്പ് അടയ്ക്കാതെ മടങ്ങുക. അടിയന്തര initramfs ഷെല്ലിലെ ശബ്ദസഹായം പദ്ധതിയിലാണ്.')]
    title=t('Test worksheet','പരീക്ഷണ കുറിപ്പുകൾ')
    fields=[
        t('Recording title and time, or authorized build and device model','വീഡിയോയുടെ പേരും സമയവും അല്ലെങ്കിൽ അനുമതിയുള്ള പതിപ്പും ഉപകരണ മോഡലും'),
        t('Task, language and accessibility settings','ജോലി, ഭാഷ, പ്രാപ്യതാ ക്രമീകരണങ്ങൾ'),
        t('Keys used and expected feedback','ഉപയോഗിച്ച കീകളും പ്രതീക്ഷിച്ച അറിയിപ്പും'),
        t('What happened? Include the first point where you needed help.','എന്താണ് സംഭവിച്ചത്? ആദ്യം സഹായം വേണ്ടിവന്ന ഘട്ടം ചേർക്കുക.'),
        t('Outcome · independent, needed assistance, blocked or untested','ഫലം · സ്വതന്ത്രമായി പൂർത്തിയാക്കി, സഹായം വേണ്ടിവന്നു, തടസ്സപ്പെട്ടു അല്ലെങ്കിൽ പരിശോധിച്ചിട്ടില്ല')]
    privacy=t('Use sample data. Omit names, passwords, serial numbers and private logs. Keep private build details within the approved test group. Report security concerns privately.',
              'മാതൃകാ വിവരങ്ങൾ ഉപയോഗിക്കുക. പേരുകൾ, പാസ്‌വേഡുകൾ, സീരിയൽ നമ്പറുകൾ, സ്വകാര്യ ലോഗുകൾ എന്നിവ ഒഴിവാക്കുക. സ്വകാര്യ പതിപ്പിന്റെ വിവരങ്ങൾ അംഗീകൃത സംഘത്തിൽ മാത്രം പങ്കിടുക. സുരക്ഷാ പ്രശ്നങ്ങൾ സ്വകാര്യമായി അറിയിക്കുക.')
    path=Path('docs')/('accelin-beta-'+('en','ml')[l]+'.txt')
    path.write_text('\n\n'.join(['Accelin OS',status,practice,*steps,future,caution,*cases,title,privacy,*fields,
        'https://accelin.org/'+('ml-' if l else '')+'video-tutorials.html'])+'\n',encoding='utf8')
    def ordered(items):
        return '<ol>'+''.join(f'<li>{item}</li>' for item in items)+'</ol>'
    body='<p><strong>'+status+'</strong></p>'+ordered(stages)+links([94,98])
    body+=f'<h2>{practice}</h2>'+ordered(steps)+links([79,67])
    body+=f'<h2>{future}</h2><p>{caution}</p>'+ordered(cases)+links([93,72,61])
    body+=f'<h2>{title}</h2><p>{privacy}</p><a download href="{path.as_posix()}">'+t('Download blank worksheet and test instructions (TXT)','നിർദേശങ്ങളും ശൂന്യമായ പരിശീലന പത്രികയും ഡൗൺലോഡ് ചെയ്യുക (TXT)')+'</a>'
    body+='<p>'+t('Draft one observation per task. Download your notes before leaving. This page does not send your draft or register you.',
                  'ഓരോ ജോലിക്കും പ്രത്യേകം കുറിപ്പ് തയ്യാറാക്കുക. പോകും മുമ്പ് കുറിപ്പ് ഡൗൺലോഡ് ചെയ്യുക. ഈ താൾ കുറിപ്പ് അയയ്ക്കുകയോ രജിസ്റ്റർ ചെയ്യുകയോ ചെയ്യില്ല.')+'</p><div class="draft">'
    for i,label in enumerate(fields):
        body+=f'<label for="draft-{i}">{label}</label><textarea id="draft-{i}" rows="3" autocomplete="off"></textarea>'
    body+='<div class="links" hidden data-actions>'
    for key,en,ml in [('review','Review notes','കുറിപ്പ് വായിക്കുക'),('copy','Copy notes','പകർത്തുക'),('download','Download notes (TXT)','കുറിപ്പ് ഡൗൺലോഡ് ചെയ്യുക (TXT)')]:
        body+=f'<button type="button" data-action="{key}">{t(en,ml)}</button>'
    body+='</div><p role="status" aria-atomic="true"></p><div hidden data-preview><label for="draft-text">'+t('Your notes','നിങ്ങളുടെ കുറിപ്പുകൾ')+'</label><textarea id="draft-text" readonly rows="10"></textarea></div></div>'
    return body+'<h2>'+t('Where to send feedback','അഭിപ്രായം എവിടെ അയയ്ക്കാം')+'</h2><p>'+t(
        'Use the bug report for public demonstrations. Suggest a new workflow through the feature request page. Use the security policy for confidential reports.',
        'പൊതു പ്രദർശനത്തിലെ പിഴവ് റിപ്പോർട്ട് ചെയ്യുക. പുതിയ പ്രവർത്തനരീതി നിർദേശിക്കാൻ സൗകര്യം ആവശ്യപ്പെടുന്ന താൾ ഉപയോഗിക്കുക. രഹസ്യ റിപ്പോർട്ടുകൾക്ക് സുരക്ഷാ നയം പിന്തുടരുക.')+'</p>'+links([91,92,126,87])
