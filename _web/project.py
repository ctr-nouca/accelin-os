"""Public project information shared by the two language editions."""
from pathlib import Path
from html import escape
from urllib.parse import quote

def project(n,l,links,mail):
    def t(en,ml): return (en,ml)[l]
    def heading(text): return f'<h2>{text}</h2>'
    def panel(title,text,extra=''):
        return f'<details class="project-item"><summary>{title}</summary><p>{text}</p>{extra}</details>'
    def contact(subject,label):
        return f'<p><a href="{mail}?subject={quote("Accelin - "+subject)}">{label}</a></p>'
    if n==98:
        figures=[
            ('90,000',t('First-year goal','ആദ്യ വർഷത്തെ ലക്ഷ്യം')),
            ('86,320',t('Estimated expenses','കണക്കാക്കിയ ചെലവ്')),
            ('3,680',t('Reserve for price changes','വിലമാറ്റത്തിനുള്ള കരുതൽ'))]
        return (heading(t('One year of development','ഒരു വർഷത്തെ വികസനം'))+
            '<dl class="funds">'+''.join(f'<div><dt>{label}</dt><dd>USD {amount}</dd></div>' for amount,label in figures)+'</dl>'+
            '<p>'+t('LFX approval is pending. No funds have been reported received. There is no public donation link yet.',
            'LFX അംഗീകാരത്തിനായി കാത്തിരിക്കുന്നു. ഇതുവരെ ധനസഹായം ലഭിച്ചതായി റിപ്പോർട്ടില്ല. സംഭാവന നൽകാനുള്ള ലിങ്ക് ലഭ്യമായിട്ടില്ല.')+'</p>'+
            links([100,107,94])+heading(t('Introduce a pilot partner','പരീക്ഷണത്തിൽ പങ്കാളിയാകാൻ'))+
            '<p>'+t('Could your school or disability organization help test an everyday task? Tell Noushad which task, language and equipment you could cover. Please leave out personal information about participants.',
            'നിങ്ങളുടെ സ്ഥാപനത്തിന് ഒരു ദൈനംദിന ജോലി പരീക്ഷിക്കാൻ സഹായിക്കാമോ? ജോലി, ഭാഷ, ലഭ്യമായ ഉപകരണങ്ങൾ എന്നിവ നൗഷാദിനെ അറിയിക്കുക. പങ്കെടുക്കുന്നവരുടെ സ്വകാര്യ വിവരങ്ങൾ അയയ്ക്കരുത്.')+'</p>'+
            contact('Pilot partnership',t('Discuss a pilot by email','പരീക്ഷണത്തെക്കുറിച്ച് ഇമെയിൽ അയയ്ക്കുക'))+links([90,102,112]))
    if n==100:
        return '<p>'+t('Equipment includes computers, assistive devices and testing instruments. Office costs include USD 5,400 for setup and deposit plus USD 4,920 for twelve months of operations. These figures are estimates. LFX expense eligibility is unconfirmed.',
        'കമ്പ്യൂട്ടറുകൾ, സഹായ ഉപകരണങ്ങൾ, പരിശോധനാ ഉപകരണങ്ങൾ എന്നിവ ചെലവിൽ ഉൾപ്പെടുന്നു. ഓഫീസ് സജ്ജീകരണത്തിനും നിക്ഷേപത്തിനും USD 5,400, ഒരു വർഷത്തെ നടത്തിപ്പിന് USD 4,920 എന്നിങ്ങനെയാണ് കണക്ക്. LFX അനുവദിക്കുന്ന ചെലവുകൾ സ്ഥിരീകരിച്ചിട്ടില്ല.')+'</p>'
    if n==94:
        return (heading(t('Explore by development stage','വികസന ഘട്ടങ്ങൾ'))+
            panel(t('Implemented in development builds','വികസന പതിപ്പുകളിൽ ലഭ്യമാണ്'),t('Hear the selected operating system before Linux starts. On the desktop, install supported Android apps and launch them alongside Linux apps. Compatibility varies by app.',
            'ലിനക്സ് തുടങ്ങും മുമ്പ് തിരഞ്ഞെടുത്ത ഓപ്പറേറ്റിങ് സിസ്റ്റത്തിന്റെ പേര് കേൾക്കാം. പിന്തുണയുള്ള ആൻഡ്രോയ്ഡ് ആപ്പുകൾ ഇൻസ്റ്റാൾ ചെയ്ത് ലിനക്സ് ആപ്പുകൾക്കൊപ്പം തുറക്കാം. പിന്തുണ ആപ്പിനനുസരിച്ച് മാറാം.'),links([19,79]))+
            panel(t('In development · What needs testing','വികസനം തുടരുന്നു · പരിശോധിക്കേണ്ടവ'),t('A demo covers one configuration. Check whether speech follows keyboard focus across the boot menu, installer and recovery on each test device. Record the first point where feedback stops.',
            'പ്രദർശനം ഒരു ക്രമീകരണം മാത്രമാണ് കാണിക്കുന്നത്. ഓരോ ഉപകരണത്തിലും ബൂട്ട് മെനു, ഇൻസ്റ്റാളർ, വീണ്ടെടുക്കൽ എന്നിവയിൽ കീബോർഡ് ഫോക്കസിനൊപ്പം ശബ്ദം ലഭിക്കുന്നുണ്ടോ എന്ന് പരിശോധിക്കുക. ശബ്ദം ആദ്യം നിലയ്ക്കുന്ന ഘട്ടം രേഖപ്പെടുത്തുക.'),links([87,93]))+
            panel(t('After funding · Private beta and emergency speech','ധനസഹായം ലഭിച്ചാൽ · സ്വകാര്യ ബീറ്റയും അടിയന്തര ശബ്ദസഹായവും'),t('Prepare a private beta and begin work on speech in the initramfs emergency shell. At six months, review installer accessibility, security and spending. Full source publication is tied to securing one year of operating funds.',
            'സ്വകാര്യ ബീറ്റ തയ്യാറാക്കുകയും initramfs അടിയന്തര ഷെല്ലിൽ ശബ്ദസഹായത്തിനുള്ള ജോലി തുടങ്ങുകയും ചെയ്യും. ആറാം മാസം ഇൻസ്റ്റാളറിന്റെ പ്രാപ്യതയും സുരക്ഷയും ചെലവും വിലയിരുത്തും. ഒരു വർഷത്തെ പ്രവർത്തനത്തിനുള്ള ഫണ്ട് ലഭിക്കുമ്പോൾ മുഴുവൻ സോഴ്സ് കോഡും പ്രസിദ്ധീകരിക്കും.'),links([98,100]))+
            panel(t('Planned · Android gaming','ഭാവി പദ്ധതി · ആൻഡ്രോയ്ഡ് ഗെയിമുകൾ'),t('The aim is to run supported games using the computer’s GPU without a separate simulator or virtual machine. No release date is set.',
            'പ്രത്യേക സിമുലേറ്ററോ വെർച്വൽ മെഷീനോ ഇല്ലാതെ കമ്പ്യൂട്ടറിന്റെ GPU ഉപയോഗിച്ച് ഗെയിമുകൾ പ്രവർത്തിപ്പിക്കുകയാണ് ലക്ഷ്യം. തീയതി തീരുമാനിച്ചിട്ടില്ല.')))
    if n==19:
        return (heading(t('From boot to the desktop','ബൂട്ട് മുതൽ ഡെസ്ക്ടോപ്പ് വരെ'))+
            '<p>'+t('The graphical boot menu uses eSpeak NG and Flite. Move between operating systems to hear each selection, or press F2 to repeat it. The installer and recovery environment have their own speech support. Emergency initramfs shell speech is planned.',
            'ഗ്രാഫിക്കൽ ബൂട്ട് മെനു eSpeak NG, Flite എന്നിവ ഉപയോഗിക്കുന്നു. തിരഞ്ഞെടുപ്പ് മാറ്റുമ്പോൾ പേര് കേൾക്കാം. വീണ്ടും കേൾക്കാൻ F2 അമർത്തുക. ഇൻസ്റ്റാളറിലും വീണ്ടെടുക്കൽ സംവിധാനത്തിലും ശബ്ദസഹായമുണ്ട്. initramfs അടിയന്തര ഷെല്ലിലെ ശബ്ദസഹായം പദ്ധതിയിലാണ്.')+'</p><p>'+
            t('Accelin’s accessibility framework sends application context to its screen reader. The founder reports less delay when moving between cells. Listen to the Calc recording to judge the response during arrow-key navigation. No comparative timing measurements are published here.',
            'ആക്സെലിന്റെ പ്രാപ്യതാ സംവിധാനം ആപ്പിലെ വിവരങ്ങൾ സ്ക്രീൻ റീഡറിന് കൈമാറുന്നു. സെല്ലുകൾ മാറുമ്പോൾ കാലതാമസം കുറഞ്ഞതായി സ്ഥാപകൻ പറയുന്നു. ആരോ കീകൾ ഉപയോഗിക്കുമ്പോഴുള്ള പ്രതികരണം കാൽക്ക് വീഡിയോയിൽ കേൾക്കാം. താരതമ്യ സമയക്കണക്കുകൾ ഇവിടെ ലഭ്യമല്ല.')+'</p><p>'+
            t('Supported Android packages install from APK files and open from the Accelin desktop. GPU support for gaming remains a future goal.',
            'പിന്തുണയുള്ള ആൻഡ്രോയ്ഡ് ആപ്പുകൾ APK ഫയലിൽ നിന്ന് ഇൻസ്റ്റാൾ ചെയ്ത് ഡെസ്ക്ടോപ്പിൽ തുറക്കാം. ഗെയിമുകൾക്കുള്ള GPU പിന്തുണ ഭാവി ലക്ഷ്യമാണ്.')+'</p>'+links([79,33,34,94]))
    if n in (85,90):
        roles=[
            (86,t('Development','വികസനം'),t('Outline a repeatable keyboard test for one application. Include the expected focus and spoken feedback after each key.',
            'ഒരു ആപ്പിനായി ആവർത്തിക്കാവുന്ന കീബോർഡ് പരീക്ഷണം എഴുതുക. ഓരോ കീ അമർത്തുമ്പോഴും പ്രതീക്ഷിക്കുന്ന ഫോക്കസും ശബ്ദവും ചേർക്കുക.')),
            (87,t('Accessibility testing','പ്രാപ്യതാ പരിശോധന'),t('Try a demonstration transcript with your screen reader. Report the browser, the timestamp and what you expected to hear.',
            'സ്ക്രീൻ റീഡർ ഉപയോഗിച്ച് വീഡിയോയുടെ എഴുത്തുപതിപ്പ് വായിക്കുക. ബ്രൗസർ, സമയം, പ്രതീക്ഷിച്ച അറിയിപ്പ് എന്നിവ രേഖപ്പെടുത്തുക.')),
            (88,t('Documentation','രേഖകൾ'),t('Choose a guide and rewrite one unclear step. Include the page link and the proposed wording.',
            'ഒരു സഹായിയിലെ അവ്യക്തമായ നിർദേശം തിരുത്തുക. താളിന്റെ ലിങ്കും പുതിയ വാചകവും നൽകുക.')),
            (89,t('Translation','പരിഭാഷ'),t('Compare the English and Malayalam versions of one page. Suggest a clearer translation for a control or instruction.',
            'ഒരു താളിന്റെ ഇംഗ്ലീഷ്, മലയാളം പതിപ്പുകൾ താരതമ്യം ചെയ്യുക. ഒരു നിർദേശത്തിനോ ബട്ടണിനോ കൂടുതൽ വ്യക്തമായ പരിഭാഷ നിർദേശിക്കുക.'))]
        return (heading(t('Choose a first task','ആദ്യ ജോലി തിരഞ്ഞെടുക്കുക'))+
            ''.join(panel(label,text,links([i])) for i,label,text in roles)+
            contact('Volunteer',t('Email your proposed contribution','നിങ്ങളുടെ നിർദേശം ഇമെയിൽ ചെയ്യുക'))+links([79,84,102]))
    if n in (111,112):
        brief=t('Accelin is an independent Linux distribution developed in Kerala, India. Its spoken boot menu lets blind users hear which operating system is selected before Linux starts. Desktop demonstrations show speech feedback in Writer, Calc and Impress.',
        'കേരളത്തിൽ വികസിപ്പിക്കുന്ന സ്വതന്ത്ര ലിനക്സ് വിതരണമാണ് ആക്സെലിൻ. ലിനക്സ് ആരംഭിക്കും മുമ്പേ തിരഞ്ഞെടുത്ത ഓപ്പറേറ്റിങ് സിസ്റ്റത്തിന്റെ പേര് ബൂട്ട് മെനുവിൽ കേൾക്കാം. റൈറ്റർ, കാൽക്ക്, ഇംപ്രസ് എന്നിവയിലെ ശബ്ദസഹായം പ്രദർശനങ്ങളിൽ കാണാം.')
        bio=t('Noushad C. A. is a blind developer from Kerala with over ten years of accessibility testing experience. He leads Accelin independently.',
        'കേരളത്തിൽ നിന്നുള്ള കാഴ്ചയില്ലാത്ത ഡെവലപ്പറാണ് നൗഷാദ് സി. എ. പ്രാപ്യതാ പരിശോധനയിൽ പത്ത് വർഷത്തിലേറെ പരിചയമുള്ള അദ്ദേഹം സ്വതന്ത്രമായി ആക്സെലിന് നേതൃത്വം നൽകുന്നു.')
        status=t('The recordings show a development build. Accelin seeks USD 90,000 for one year of operations. Private beta preparation depends on funding.',
        'റെക്കോർഡിങ്ങുകൾ വികസന പതിപ്പിൽ നിന്നുള്ളതാണ്. ഒരു വർഷത്തെ പ്രവർത്തനത്തിന് USD 90,000 ആണ് ലക്ഷ്യം. സ്വകാര്യ ബീറ്റ തയ്യാറാക്കാൻ ധനസഹായം ആവശ്യമാണ്.')
        path=Path('docs')/('accelin-brief-'+('en','ml')[l]+'.txt')
        path.write_text('\n\n'.join(['Accelin OS',brief,bio,status,'https://accelin.org/','https://github.com/ctr-nouca/accelin-os'])+'\n',encoding='utf8')
        return (heading(t('Project introduction','പദ്ധതി പരിചയം'))+f'<p>{brief}</p><p>{status}</p>'+
            heading(t('About the founder','സ്ഥാപകനെക്കുറിച്ച്'))+f'<p>{bio}</p><a download href="{path.as_posix()}">'+
            t('Download project overview and biography (TXT)','പരിചയവും ജീവചരിത്രവും ഡൗൺലോഡ് ചെയ്യുക (TXT)')+'</a>'+links([112,79,128]))
    return ''
