"""Bilingual release and preparation pages."""
from html import escape
from pathlib import Path


def release_page(n,l,links,repo):
    if not 53 <= n <= 62:
        return ''
    def t(en,ml):
        return (en,ml)[l]
    def heading(en,ml):
        return '<h2>'+t(en,ml)+'</h2>'
    def paragraph(en,ml):
        return '<p>'+t(en,ml)+'</p>'
    releases=f'<p><a href="{repo}/releases">'+t('Check official GitHub Releases','GitHub റിലീസുകൾ പരിശോധിക്കുക')+'</a></p>'
    if n==53:
        return (heading('Release status','റിലീസ് നില')+
                '<dl class="funds">'+''.join(f'<div><dt>{key}</dt><dd>{value}</dd></div>' for key,value in [
                    (t('Stable','സ്ഥിരം'),t('Unreleased','ലഭ്യമല്ല')),
                    (t('Private beta','സ്വകാര്യ ബീറ്റ'),t('Awaiting funding','ധനസഹായം കാത്തിരിക്കുന്നു')),
                    (t('Development build','വികസന പതിപ്പ്'),t('Demo only','പ്രദർശനം മാത്രം'))])+'</dl>'+
                releases+links([54,55,56,58])+heading('Explore without installing','ഇൻസ്റ്റാൾ ചെയ്യാതെ പരിചയപ്പെടാം')+
                links([79,63,15])+heading('Prepare for a future release','ഭാവി റിലീസിനായി തയ്യാറെടുക്കാം')+links([59,60,61,62]))
    if n==54:
        return heading('Identify the right file','ശരിയായ ഫയൽ കണ്ടെത്തുക')+paragraph(
            'Look for an installer named in the release notes for your processor and device. GitHub source archives contain repository files. They cannot be used as Accelin installation media.',
            'നിങ്ങളുടെ പ്രോസസറിനും ഉപകരണത്തിനുമുള്ള ഇൻസ്റ്റാളറിന്റെ പേര് റിലീസ് കുറിപ്പിൽ പരിശോധിക്കുക. GitHub സോഴ്സ് ആർക്കൈവുകൾ ശേഖരത്തിലെ ഫയലുകളാണ്. അവ ഇൻസ്റ്റലേഷൻ മീഡിയയായി ഉപയോഗിക്കാനാവില്ല.')+releases+links([15,58,60])
    if n==55:
        return heading('Help plan a test','പരീക്ഷണം ആസൂത്രണം ചെയ്യാൻ സഹായിക്കുക')+paragraph(
            'Suggest one task you want to complete independently. Include the keyboard, language and audio or braille output you would use. A suggestion does not enroll you in a beta.',
            'സ്വതന്ത്രമായി ചെയ്യാൻ ആഗ്രഹിക്കുന്ന ഒരു ജോലി നിർദേശിക്കുക. കീബോർഡ്, ഭാഷ, ശബ്ദം അല്ലെങ്കിൽ ബ്രെയിൽ ഉപകരണം എന്നിവ ചേർക്കുക. നിർദേശം നൽകുന്നത് ബീറ്റ രജിസ്ട്രേഷനല്ല.')+links([87,92])
    if n==56:
        return heading('Review a demonstration','പ്രദർശനം പരിശോധിക്കുക')+paragraph(
            'Use the recording title and timestamp when reporting a barrier. If the recording lacks an exact build number, leave it unknown.',
            'തടസ്സം അറിയിക്കുമ്പോൾ വീഡിയോയുടെ പേരും സമയവും നൽകുക. കൃത്യമായ പതിപ്പ് അറിയില്ലെങ്കിൽ അങ്ങനെ രേഖപ്പെടുത്തുക.')+links([79,95,91])
    if n==57:
        return releases+links([54,58,62])
    if n==58:
        return heading('What to check in future notes','ഭാവിയിലെ കുറിപ്പിൽ പരിശോധിക്കേണ്ടത്')+paragraph(
            'Check the version, release date, processor architecture, exact filename, byte count and SHA-256. Review tested devices, speech during startup and recovery, known barriers and the supported upgrade path.',
            'പതിപ്പ്, തീയതി, പ്രോസസർ ആർക്കിടെക്ചർ, ഫയൽ പേര്, ബൈറ്റുകളുടെ എണ്ണം, SHA-256 എന്നിവ പരിശോധിക്കുക. പരീക്ഷിച്ച ഉപകരണങ്ങൾ, തുടക്കത്തിലും വീണ്ടെടുക്കലിലുമുള്ള ശബ്ദം, അറിയാവുന്ന തടസ്സങ്ങൾ, നവീകരണ മാർഗം എന്നിവ വായിക്കുക.')+releases+links([93,95,60])
    if n==59:
        return paragraph('Use the project release listing to identify a future mirror. If its filename, size or digest differs from the official entry, stop and report the discrepancy.',
                         'ഭാവിയിൽ മിറർ കണ്ടെത്താൻ പദ്ധതിയുടെ റിലീസ് പട്ടിക ഉപയോഗിക്കുക. ഔദ്യോഗിക പട്ടികയിലെ ഫയൽ പേരോ വലുപ്പമോ ഹാഷോ വ്യത്യസ്തമാണെങ്കിൽ നിർത്തി അറിയിക്കുക.')+releases+links([60,126])
    if n==60:
        body=heading('Calculate SHA-256 on your computer','കമ്പ്യൂട്ടറിൽ SHA-256 കണക്കാക്കുക')
        body+=paragraph('These commands are for a future release. In the download folder, replace FILE.iso with the exact filename. Copy only the 64-character hash from the result.',
                        'ഭാവി റിലീസിനുള്ള കമാൻഡുകളാണിവ. ഡൗൺലോഡ് ഫോൾഡറിൽ FILE.iso എന്നതിന് പകരം ശരിയായ ഫയൽ പേര് നൽകുക. ഫലത്തിൽ നിന്ന് 64 അക്ഷരങ്ങളുള്ള ഹാഷ് മാത്രം പകർത്തുക.')
        for name,cmd,url in [
            ('Windows PowerShell','Get-FileHash -Algorithm SHA256 -LiteralPath "./FILE.iso"','https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash'),
            ('GNU/Linux','sha256sum -- "./FILE.iso"','https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html')]:
            body+=f'<h3>{name}</h3><p><code>{escape(cmd)}</code></p><a href="{url}">{name} '+t('command reference','കമാൻഡ് സഹായം')+'</a>'
        body+=heading('Compare two SHA-256 values','രണ്ട് SHA-256 മൂല്യങ്ങൾ താരതമ്യം ചെയ്യുക')
        body+=paragraph('Use an independently trusted release record for the expected value. A match alone cannot establish who published the file. This tool compares pasted text in your browser. It never reads your image.',
                        'പ്രതീക്ഷിക്കുന്ന മൂല്യം വിശ്വസനീയമായ ഔദ്യോഗിക രേഖയിൽ നിന്ന് എടുക്കുക. മൂല്യങ്ങൾ തുല്യമായതുകൊണ്ട് മാത്രം പ്രസാധകനെ തിരിച്ചറിയാനാവില്ല. ബ്രൗസറിൽ ഒട്ടിച്ച വാചകം മാത്രമാണ് പരിശോധിക്കുന്നത്. ഇമേജ് വായിക്കില്ല.')
        body+='<div class="release-tool" hidden id="compare">'
        for key,label in [('expected',t('Published SHA-256','പ്രസിദ്ധീകരിച്ച SHA-256')),('actual',t('Calculated SHA-256','കണക്കാക്കിയ SHA-256'))]:
            body+=f'<label for="{key}">{label}</label><input dir="ltr" id="{key}" autocomplete="off" spellcheck="false">'
        return body+'<div class="links"><button id="compare-now">'+t('Compare','താരതമ്യം ചെയ്യുക')+'</button><button id="clear-hashes">'+t('Clear both','രണ്ടും മായ്ക്കുക')+'</button></div><p id="comparison" role="status" aria-atomic="true"></p></div>'+releases+links([58,61])
    if n==61:
        title=t('Before writing installation media','ഇൻസ്റ്റലേഷൻ മീഡിയ തയ്യാറാക്കുന്നതിന് മുമ്പ്')
        tasks=[
            t('I have a published installer for my device and its release notes.','എന്റെ ഉപകരണത്തിനുള്ള പ്രസിദ്ധീകരിച്ച ഇൻസ്റ്റാളറും റിലീസ് കുറിപ്പും ലഭിച്ചിട്ടുണ്ട്.'),
            t('I checked the source, filename, size and SHA-256 against the release record.','ഉറവിടം, ഫയൽ പേര്, വലുപ്പം, SHA-256 എന്നിവ റിലീസ് രേഖയുമായി താരതമ്യം ചെയ്തു.'),
            t('I opened a backup copy of my important files on a separate device.','മറ്റൊരു ഉപകരണത്തിൽ പ്രധാന ഫയലുകളുടെ ബാക്കപ്പ് തുറന്നു പരിശോധിച്ചു.'),
            t('I can identify the destination drive by name and capacity without guessing.','ലക്ഷ്യ ഡ്രൈവ് പേരും ശേഷിയും ഉപയോഗിച്ച് കൃത്യമായി തിരിച്ചറിയാം.'),
            t('I can access recovery instructions and audio assistance if startup speech stops.','തുടക്കത്തിലെ ശബ്ദം നിലച്ചാൽ വീണ്ടെടുക്കൽ നിർദേശങ്ങളും ശബ്ദസഹായവും ലഭിക്കും.')]
        note=t('Stop if any item is uncertain. This checklist does not authorize writing a drive or confirm hardware support.',
               'സംശയമുള്ള ഘട്ടത്തിൽ നിർത്തുക. ഈ പട്ടിക ഡ്രൈവിൽ എഴുതാനുള്ള അനുമതിയോ ഉപകരണ പിന്തുണയുടെ സ്ഥിരീകരണമോ അല്ല.')
        path=Path('docs')/('accelin-readiness-'+('en','ml')[l]+'.txt')
        path.write_text('Accelin OS · '+title+'\n\n'+note+'\n\n'+'\n'.join(f'{i}. {x}' for i,x in enumerate(tasks,1))+'\n',encoding='utf8')
        return ('<fieldset class="release-tool" id="readiness"><legend>'+title+'</legend>'+
                ''.join(f'<label><input type="checkbox" autocomplete="off"> {x}</label>' for x in tasks)+
                '<p role="status" aria-atomic="true"></p></fieldset><p>'+note+'</p><a download href="'+path.as_posix()+'">'+
                t('Download checklist (TXT)','പട്ടിക ഡൗൺലോഡ് ചെയ്യുക (TXT)')+'</a>'+links([60,65,72]))
    return heading('Plan a recovery route','വീണ്ടെടുക്കൽ ആസൂത്രണം ചെയ്യുക')+paragraph(
        'Record your current version and accessibility settings. Keep a readable backup and recovery instructions on another device. Wait for notes that explicitly support your starting version before attempting an upgrade.',
        'നിലവിലെ പതിപ്പും പ്രാപ്യതാ ക്രമീകരണങ്ങളും രേഖപ്പെടുത്തുക. മറ്റൊരു ഉപകരണത്തിൽ ബാക്കപ്പും വീണ്ടെടുക്കൽ നിർദേശങ്ങളും സൂക്ഷിക്കുക. നിലവിലെ പതിപ്പിൽ നിന്നുള്ള നവീകരണത്തിന് വ്യക്തമായ പിന്തുണ ലഭിക്കും വരെ കാത്തിരിക്കുക.')+links([58,72,73,74])
