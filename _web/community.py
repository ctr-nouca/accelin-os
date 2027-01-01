"""Community routes and local draft prompts. No account or network needed to draft."""
from html import escape


def community(n,l,links,repo,mail):
    def t(en,ml):
        return (en,ml)[l]

    def heading(label):
        return f'<h2>{label}</h2>'

    def link(url,label):
        return f'<a href="{escape(url)}">{label}</a>'

    issues=repo+'/issues'
    private=link(repo+'/security/advisories/new',t('Report a vulnerability privately','സുരക്ഷാ പിഴവ് സ്വകാര്യമായി അറിയിക്കുക'))
    if n==82:
        routes=[
            ('Ask the community','സമൂഹത്തോട് ചോദിക്കുക',
             'Look for an existing answer or prepare a public question.',
             'നിലവിലുള്ള ഉത്തരം കണ്ടെത്തുക അല്ലെങ്കിൽ പൊതുവായി ചോദിക്കാനുള്ള ചോദ്യം തയ്യാറാക്കുക.',[83,93,84]),
            ('Help remove a barrier','ഒരു തടസ്സം നീക്കാൻ സഹായിക്കുക',
             'Describe a problem you encountered or propose a change you could test.',
             'നേരിട്ട പ്രശ്നം വിവരിക്കുക അല്ലെങ്കിൽ പരീക്ഷിക്കാവുന്ന മാറ്റം നിർദേശിക്കുക.',[91,92,87]),
            ('Start with a small task','ചെറിയ ജോലിയിൽ തുടങ്ങാം',
             'Check one transcript, improve a Malayalam instruction or propose an accessible event.',
             'ഒരു എഴുത്തുപതിപ്പ് പരിശോധിക്കുക, മലയാളം നിർദേശം തിരുത്തുക അല്ലെങ്കിൽ പ്രാപ്യമായ പരിപാടി നിർദേശിക്കുക.',[90,88,89,97])]
        return ''.join(heading(t(en,ml))+'<p>'+t(a,b)+'</p>'+links(ids) for en,ml,a,b,ids in routes)+heading(t('Sensitive reports','രഹസ്യ റിപ്പോർട്ടുകൾ'))+private
    if n==84:
        return (heading(t('Reply accessibly','പ്രാപ്യമായ മറുപടി നൽകാം'))+
                '<p>'+t('Quote only the question you are answering. Name the control and the key you used. Describe the result in text, even when you attach a recording. Ask before sharing another person’s experience.',
                'ഉത്തരം നൽകുന്ന ചോദ്യം മാത്രം ഉദ്ധരിക്കുക. ഉപയോഗിച്ച നിയന്ത്രണവും കീയും പറയുക. റെക്കോർഡിങ് ചേർത്താലും ഫലം എഴുതി വിവരിക്കുക. മറ്റൊരാളുടെ അനുഭവം പങ്കിടും മുമ്പ് അനുമതി ചോദിക്കുക.')+'</p>'+links([125,83,126]))
    prompts={
        83:[('What would you like to do?','എന്താണ് ചെയ്യേണ്ടത്?'),('What have you tried?','എന്തൊക്കെ ശ്രമിച്ചു?'),('What question remains?','ഇനിയും അറിയേണ്ടത് എന്താണ്?')],
        91:[('Page or build and relevant equipment','താൾ അല്ലെങ്കിൽ പതിപ്പും ഉപകരണങ്ങളും'),('Steps and keys used','ഘട്ടങ്ങളും ഉപയോഗിച്ച കീകളും'),('Expected result','പ്രതീക്ഷിച്ച ഫലം'),('What happened instead?','യഥാർത്ഥത്തിൽ സംഭവിച്ചത് എന്താണ്?')],
        92:[('Task and current barrier','ജോലിയും നിലവിലെ തടസ്സവും'),('Suggested change','നിർദേശിക്കുന്ന മാറ്റം'),('How could someone verify it with a keyboard or assistive device?','കീബോർഡോ സഹായ ഉപകരണമോ ഉപയോഗിച്ച് എങ്ങനെ പരിശോധിക്കാം?')],
        97:[('Topic and audience','വിഷയവും പങ്കെടുക്കുന്നവരും'),('Proposed time and time zone','നിർദേശിക്കുന്ന സമയവും സമയമേഖലയും'),('Joining instructions and text alternative','ചേരാനുള്ള നിർദേശങ്ങളും എഴുത്തുപതിപ്പും')]}
    if n not in prompts:
        return ''
    event=n==97
    fields=[('Short title','ചുരുക്ക തലക്കെട്ട്')]+prompts[n]
    body=heading(t('Find a related conversation','ബന്ധപ്പെട്ട ചർച്ച കണ്ടെത്തുക'))
    body+='<p>'+t('Search open and closed issues. If you find the same topic, add your experience there. GitHub posts are public and require a GitHub account.',
                 'തുറന്നതും അവസാനിച്ചതുമായ വിഷയങ്ങൾ തിരയുക. അതേ വിഷയം കണ്ടാൽ അവിടെ നിങ്ങളുടെ അനുഭവം ചേർക്കുക. പൊതുവായി എഴുതാൻ GitHub അക്കൗണ്ട് വേണം.')+'</p>'
    body+='<div class="links">'+link(issues,t('Browse GitHub Issues','GitHub വിഷയങ്ങൾ കാണുക'))+link(issues+'?q=is%3Aissue+is%3Aclosed',t('Closed issues','അവസാനിച്ച വിഷയങ്ങൾ'))+'</div>'
    body+='<p>'+private+'</p>'
    body+=heading(t('Prepare a draft','കരട് തയ്യാറാക്കുക'))
    body+='<p>'+t('Leave out passwords, private logs and identifying details. The draft stays in this tab. Download it before leaving. Nothing is posted automatically.',
                  'പാസ്‌വേഡ്, സ്വകാര്യ ലോഗുകൾ, തിരിച്ചറിയൽ വിവരങ്ങൾ എന്നിവ ഒഴിവാക്കുക. കരട് ഈ ടാബിൽ മാത്രം തുടരും. പോകും മുമ്പ് ഡൗൺലോഡ് ചെയ്യുക. ഒന്നും സ്വയം പ്രസിദ്ധീകരിക്കില്ല.')+'</p>'
    body+='<div class="draft"><noscript>'+t('Use these prompts in your text editor.','ഈ ചോദ്യങ്ങൾ നിങ്ങളുടെ ടെക്സ്റ്റ് എഡിറ്ററിൽ ഉപയോഗിക്കുക.')+'</noscript>'
    for i,pair in enumerate(fields):
        body+=f'<label for="draft-{i}">{t(*pair)}</label><textarea autocomplete="off" id="draft-{i}" rows="{2 if i==0 else 4}"></textarea>'
    body+='<div class="links" hidden data-actions>'
    for key,en,ml in [('review','Review draft','കരട് പരിശോധിക്കുക'),('copy','Copy draft','കരട് പകർത്തുക'),('download','Download TXT','TXT ഡൗൺലോഡ് ചെയ്യുക')]:
        body+=f'<button type="button" data-action="{key}">{t(en,ml)}</button>'
    body+='</div><p role="status" aria-atomic="true"></p><div hidden data-preview><label for="draft-text">'+t('Draft preview','കരട് വായിക്കുക')+'</label><textarea id="draft-text" readonly rows="10"></textarea></div></div>'
    body+=heading(t('Share when ready','തയ്യാറായാൽ പങ്കിടുക'))
    if not event:
        body+='<p>'+t('Open GitHub, choose a template or a blank issue, then paste the relevant parts and review before submitting.',
                     'GitHub തുറന്ന് അനുയോജ്യമായ മാതൃകയോ ശൂന്യമായ വിഷയമോ തിരഞ്ഞെടുക്കുക. ആവശ്യമായ ഭാഗങ്ങൾ ഒട്ടിച്ച് പരിശോധിച്ച ശേഷം സമർപ്പിക്കുക.')+'</p>'
        body+=link(issues+'/new/choose',t('Choose a GitHub issue template','GitHub മാതൃക തിരഞ്ഞെടുക്കുക'))
    body+='<p>'+t('Prefer email? Paste your draft into a message to the founder.','ഇമെയിൽ വഴിയാണെങ്കിൽ കരട് സന്ദേശത്തിൽ ഒട്ടിച്ച് സ്ഥാപകന് അയയ്ക്കുക.')+' '+link(mail,t('Open email app','ഇമെയിൽ ആപ്പ് തുറക്കുക'))+'</p>'
    return body+links([84,125])
