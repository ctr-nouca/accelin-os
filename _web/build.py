from session_media import write_session
from releases import release_page
from community import community
from project import project
"""Run from the repository root with Python 3.11 or newer."""
from pathlib import Path
from html import escape
from media_library import player, titles, lengths, clock, write_media, silent
from guides import load_guides, render_guide
import json
import re

rows = [None]+[line.split('|') for line in Path('_web/pages.txt').read_text(encoding='utf-8-sig').splitlines()]
assert len(rows)==129 and all(len(r)==4 for r in rows[1:])
groups = {1:('Project','പദ്ധതി'),11:('Technology','സാങ്കേതികവിദ്യ'),21:('Accessibility','പ്രാപ്യത'),38:('Applications','ആപ്പുകൾ'),53:('Downloads','ഡൗൺലോഡ്'),63:('Learn','പഠനം'),82:('Community','സമൂഹം'),98:('Funding','ധനസഹായം'),109:('News and research','വാർത്തയും ഗവേഷണവും'),119:('Policies','നയങ്ങൾ')}
langs=['en','ml']
base='https://'+Path('CNAME').read_text().strip()+'/'
def url(n,l):
    return base if n==1 and l==0 else base+file(n,l)
repo='https://github.com/ctr-nouca/accelin-os'
mail='mailto:ctr.nouca@gmail.com'
demo='docs/demos/'
visual=demo+'display-accessibility/'
refs={1:'README.md',11:'docs/architecture',21:'docs/accessibility',38:'docs/architecture',53:'ROADMAP.md',63:'docs/demos',82:'CONTRIBUTING.md',98:'FUNDING.md',109:'docs/linux-migration-barriers.md',119:'docs/licensing.md',125:'CODE_OF_CONDUCT.md',126:'SECURITY.md',128:'TRADEMARKS.md',94:'ROADMAP.md',6:'docs/linux-migration-barriers.md',18:'SECURITY.md'}
related={1:[79,12,94,98],9:[53,94,100],10:[91,126],12:[52,50,79],15:[16,14],17:[39,87],18:[126,119],21:[25,26,33,34],22:[23,79],23:[69,25],25:[26,71],33:[32,79],36:[25,26],37:[87,50],38:[39,50,52],48:[49,73],53:[55,79,94],63:[64,69,71,79],67:[39,78,79],68:[25,26,34],71:[72,93,91],80:[25,72,53],82:[83,85,91],91:[126],98:[100,102,107],109:[95,118],111:[112,10],119:[124,127,10],121:[91,10]}
def file(n,l):
    name='index' if n==1 else 'directory' if not n else re.sub('[^a-z0-9]+','-',rows[n][0].lower()).strip('-')
    return ('ml-' if l else '')+name+'.html'

def a(url,label,attrs=''):
    return f'<a href="{escape(url)}" {attrs}>{label}</a>'

guides=load_guides('_web/guides.txt')
assert set(guides)<={file(i,0) for i in range(2,len(rows))}
related.update({13:[33,22,34,76],22:[39,23,17,79],33:[32,72,94],34:[72,33,94],
                35:[52,50,48],48:[49,73,76],52:[35,50,94],72:[34,33,94],
                76:[13,17,87],87:[91,121],94:[72,55,100]})
refs.update({22:'docs/architecture',33:'docs/demos',34:'docs/architecture',35:'docs/architecture',
             72:'ROADMAP.md',76:'docs/architecture',87:'docs/accessibility'})

def render(n,l):
    def tr(en,ml): return (en,ml)[l]
    def title(i): return rows[i][l] if i else tr('All pages','എല്ലാ താളുകളും')
    def link(i,label=None): return a(file(i,l),label or title(i),'aria-current="page"' if n==i else '')
    def links(nums): return '<div class="links">'+''.join(link(j) for j in nums if j!=n)+'</div>'
    def section(i): return max(x for x in groups if x<=max(i,1))
    g=section(n)
    sections=[
        (tr('Explore','പരിചയപ്പെടാം'),[2,7,12,13,38,94]),
        (tr('Accessibility','പ്രാപ്യത'),[21,22,25,26,33,34,36]),
        (tr('Learn','പഠനം'),[63,64,69,71,79,0]),
        (tr('Participate','പങ്കാളിയാകാം'),[82,85,87,91,100,10])]
    def collection(ids):
        return '<ul>'+''.join('<li>'+link(j)+'</li>' for j in ids)+'</ul>'
    menus=''.join(f'<details class="group"><summary>{label}</summary>{collection(ids)}</details>' for label,ids in sections)
    footgroups=sections[:1]+sections[2:]+[(tr('Policies','നയങ്ങൾ'),[119,121,122,125,126])]
    footer_links=''.join(f'<div><h2>{label}</h2>{collection(ids)}</div>' for label,ids in footgroups)
    def listing(k):
        def item(j):
            terms = ' '.join(rows[j])
            if not n:
                terms+=' '+' '.join(text for row in guides.get(file(j,0),[]) for text in row[1:])
            if j==52: terms+=' Android APK ആൻഡ്രോയ്ഡ്'
            if j==79: terms+=' demo demonstration വീഡിയോ'
            attrs = f' data-terms="{escape(terms)}"' if not n else ''
            return f'<li{attrs}>'+link(j)+'</li>'
        return '<ul>'+''.join(item(j) for j in range(1,129) if section(j)==k)+'</ul>'
    def select(name,label,options):
        return f'<label>{label}<select id="{name}">'+''.join(f'<option value="{v}">{s}</option>' for v,s in options)+'</select></label>'
    choices=[
        ('auto','Follow system','സിസ്റ്റം അനുസരിച്ച്'),
        ('light','Light','വെളിച്ചം'), ('dark','Dark','ഇരുട്ട്'),
        ('contrast','White on black','കറുപ്പിൽ വെള്ള'),
        ('paper','Black on white','വെള്ളയിൽ കറുപ്പ്'),
        ('yellow','Yellow on black','കറുപ്പിൽ മഞ്ഞ'),
        ('gold','Black on yellow','മഞ്ഞയിൽ കറുപ്പ്'),
        ('ocean','Cream on navy','കടും നീലയിൽ ഇളം മഞ്ഞ'),
        ('ice','Navy on pale blue','ഇളം നീലയിൽ കടും നീല'),
        ('sepia','Dark brown on cream','ഇളം മഞ്ഞയിൽ കടും തവിട്ട്')]
    theme=select('theme',tr('Color theme','നിറങ്ങൾ'),[(key,tr(en,ml)) for key,en,ml in choices])
    def spacing(key,label,values):
        return select(key,label,zip(values,tr(['Default','Wide','Extra wide'],['സാധാരണ','കൂടുതൽ','വളരെ കൂടുതൽ'])))
    line=spacing('line',tr('Line spacing','വരികളുടെ അകലം'),['normal','wide','extra'])
    word=spacing('word',tr('Word spacing','വാക്കുകളുടെ അകലം'),['normal','wide','extra'])
    letter=spacing('letter',tr('Letter spacing','അക്ഷരങ്ങളുടെ അകലം'),['normal','wide','extra'])
    size=select('size',tr('Text size','അക്ഷര വലുപ്പം'),[(v,str(v)+'%') for v in [100,112,125,150,175,200]])
    desc=rows[n][2+l] if n else tr('Search 128 topics in English or Malayalam.','128 വിഷയങ്ങൾ ഇംഗ്ലീഷിലോ മലയാളത്തിലോ തിരയുക.')
    if n==1:
        desc=tr('Explore Accelin OS, a Linux distribution for blind and low-vision users. Watch the 13:46 demonstration or 90-second overview with speech and keyboard navigation.',
                'കാഴ്ചയില്ലാത്തവർക്കും കാഴ്ചക്കുറവുള്ളവർക്കുമുള്ള ലിനക്സ് വിതരണമായ ആക്സെലിൻ പരിചയപ്പെടാം. 13 മിനിറ്റ് 46 സെക്കൻഡ് പ്രദർശനമോ 90 സെക്കൻഡ് ആമുഖമോ തിരഞ്ഞെടുക്കാം.')
    if n==79:
        desc=tr('Watch Accelin OS start, sign in and navigate LibreOffice with speech. Explore magnification and high contrast with keyboard walkthroughs and timed text guides.',
                'ആക്സെലിൻ ലോഗിനും ലിബ്രെഓഫീസ് ഉപയോഗവും കേൾക്കാം. സ്ക്രീൻ വലുതാക്കലും കോൺട്രാസ്റ്റും വീഡിയോകളിലും സമയക്കുറിപ്പുകളിലും കാണാം.')
    page_title=title(n)+' · Accelin OS' if n!=1 else 'Accelin OS · '+rows[1][2+l]
    site_id=base+'#website'
    graph=[]
    if n==1:
        graph.append({'@type':'WebSite','@id':site_id,'url':base,'name':'Accelin OS',
                      'alternateName':'Accelin','inLanguage':langs})
    page={'@type':'WebPage','name':page_title,'url':url(n,l),'inLanguage':langs[l],
          'description':desc,'isPartOf':{'@id':site_id}}
    if n in (1,7,19,79,85,90,94,98,100,101,102,109,111,112):
        page['about']={'@type':'Project','@id':base+'#project','name':'Accelin OS',
                       'url':base,'logo':base+'docs/accelin.png','sameAs':[repo],
                       'founder':{'@type':'Person','name':'Noushad C. A.','url':url(7,l)}}
    graph.append(page)
    if n!=1:
        trail=list(dict.fromkeys([1,g,n]))
        page['breadcrumb']={'@type':'BreadcrumbList','itemListElement':[
            {'@type':'ListItem','position':pos,'name':title(i),'item':url(i,l)}
            for pos,i in enumerate(trail,1)]}
    data=json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('<',r'\u003c')
    tag_path=Path('_web/google-verification.txt')
    verification=''
    if n==1 and l==0 and tag_path.exists():
        token=tag_path.read_text(encoding='utf-8-sig').strip()
        if not re.fullmatch(r'[A-Za-z0-9_-]+',token):
            raise ValueError('Expected only the Google ownership verification content value')
        verification=f'<meta name="google-site-verification" content="{token}">'
    alt=1-l
    trail_links=[link(1)]
    if g!=1 and n!=g:
        trail_links.append(link(g,groups[g][l]))
    trail_links.append(f'<span aria-current="page">{title(n)}</span>')
    crumbs='<nav class="crumbs" aria-label="'+tr('Breadcrumb','താളിന്റെ സ്ഥാനം')+'">'+'<span aria-hidden="true">/</span>'.join(trail_links)+'</nav>'
    card='<meta name="twitter:card" content="summary_large_image">' if 'about' in page else ''
    draft_script='<script defer src="community.js"></script>' if n in (55,83,91,92,97) else ''
    if n in (60,61):
        draft_script='<script defer src="release-tools.js"></script>'
    head=f'''<!doctype html>
<html lang="{langs[l]}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(page_title)}</title>{verification}
<script type="application/ld+json">{data}</script>
<meta property="og:type" content="website">{card}
<meta property="og:site_name" content="Accelin OS">
<meta property="og:title" content="{escape(page_title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url(n,l)}">
<meta property="og:image" content="{base}boot-menu.jpg">
<meta property="og:image:alt" content="{tr('Accelin spoken boot menu','ആക്സെലിൻ ബൂട്ട് മെനു')}">
<meta name="description" content="{escape(desc)}">
<link rel="alternate" hreflang="x-default" href="{url(n,0)}">
<link rel="canonical" href="{url(n,l)}">
<link rel="alternate" hreflang="{langs[alt]}" href="{url(n,alt)}">
<link rel="alternate" hreflang="{langs[l]}" href="{url(n,l)}">
<link rel="icon" href="docs/accelin.png"><link rel="stylesheet" href="site.css">
<script src="preferences.js"></script>{draft_script}</head>
<body id="top"><a class="skip" href="#main">{tr('Skip to content','ഉള്ളടക്കത്തിലേക്ക്')}</a>
<header>
<div class="access" id="access" hidden>
<div class="wrap controls">
<button type="button" id="contrast" aria-pressed="false">{tr('High contrast','ഉയർന്ന കോൺട്രാസ്റ്റ്')}</button>
<div class="scale"><button type="button" id="smaller" aria-label="{tr('Decrease text size','അക്ഷരം ചെറുതാക്കുക')}">A−</button>
<span id="percentage">100%</span>
<button type="button" id="larger" aria-label="{tr('Increase text size','അക്ഷരം വലുതാക്കുക')}">A+</button></div>
<details id="display"><summary>{tr('Display settings','കാഴ്ചാ ക്രമീകരണം')}</summary>
<div class="tools">{theme}{size}{line}{word}{letter}
<label><input id="underline" type="checkbox"> {tr('Underline links','ലിങ്കുകൾക്ക് അടിവര')}</label>
<label><input id="motion" type="checkbox"> {tr('Reduce motion','ചലനം കുറയ്ക്കുക')}</label>
<button id="clear">{tr('Reset display','പഴയ ക്രമീകരണം')}</button>
<button id="close-display">{tr('Close settings','അടയ്ക്കുക')}</button></div></details>
<div id="display-status" class="sr" role="status" aria-atomic="true"></div>
</div></div>
<div class="wrap bar mast">
<a class="brand" href="{file(1,l)}"><img src="docs/accelin.png" width="42" height="42" alt="">Accelin</a>
<button id="menu-toggle" hidden aria-expanded="false" aria-controls="primary">{tr('Menu','മെനു')}</button>
<nav id="primary" aria-label="{tr('Main','പ്രധാന മെനു')}">
{menus}
<a class="outline" href="{file(53,l)}">{tr('Download status','ഡൗൺലോഡ് നില')}</a>
<a class="support" href="{file(98,l)}">{tr('Support Accelin','പിന്തുണയ്ക്കുക')}</a>
</nav>
<a class="language" lang="{langs[alt]}" href="{file(n,alt)}">{tr('മലയാളം','English')}</a>
<details class="group searchbox" hidden><summary>{tr('Search','തിരയുക')}</summary>
<form role="search" id="site-search" action="{file(0,l)}">
<label>{tr('Search the site','സൈറ്റിൽ തിരയുക')}<input required type="search" id="site-term" maxlength="100"></label>
<button>{tr('Search','തിരയുക')}</button> {link(0)}</form></details>
</div></header>
<main id="main" tabindex="-1">'''
    foot=f'''</main><footer class="wrap"><nav class="footgroups" aria-label="{tr('Footer','അടിക്കുറിപ്പ്')}">{footer_links}</nav>
<div class="bar"><a href="#top">{tr('Back to top','മുകളിലേക്ക്')}</a>
{link(53)}{link(98)}{a(repo,'GitHub')}</div>
<p class="small">Accelin contributors · CC BY-SA 4.0 · {tr('Documentation adapted from the Accelin project.','ആക്സെലിൻ രേഖകളെ ആധാരമാക്കി.')}</p></footer></body></html>'''
    def video():
        chapters=[(0,'Boot menu','ബൂട്ട് മെനു'),(24,'Sign in','ലോഗിൻ'),(41,'Applications','ആപ്പുകൾ'),(53,'Spreadsheet','സ്പ്രെഡ്ഷീറ്റ്'),(79,'Formula','സൂത്രവാക്യം')]
        controls=''.join(f'<button type="button" data-seek="{sec}" aria-controls="overview">{sec//60}:{sec%60:02} · {label[l]}</button>' for sec,*label in chapters)
        return player('overview',l,compact=n==1)+f'''<fieldset hidden id="chapters"><legend>{tr('Play from','ഇവിടെ നിന്ന് കേൾക്കുക')}</legend>{controls}</fieldset>
<p id="play-status" role="status"></p>'''
    shots={
        'magnifier-start':tr('Zoom is set to 150% with magnification off.','സൂം 150% ആണ്. വലുതാക്കൽ ഓഫാണ്.'),
        'magnifier-150':tr('At 150% the enabled checkbox has focus.','150% സൂമിൽ ഫോക്കസ് ചെക്ക്ബോക്സിലാണ്.'),
        'magnifier-200':tr('At 200% the outlined Zoom list nearly fills the screen.','200% സൂമിൽ ജാലകം സ്ക്രീനിൽ നിറയുന്നു.'),
        'standard':tr('Dark grey Quick Access panel with high contrast unchecked.','ചാരനിറത്തിലുള്ള പാനലിൽ കോൺട്രാസ്റ്റ് തിരഞ്ഞെടുത്തിട്ടില്ല.'),
        'high-contrast':tr('White outlines separate controls on black after saving high contrast.','കറുപ്പിൽ വെളുത്ത വരകൾ നിയന്ത്രണങ്ങൾ വേർതിരിക്കുന്നു.'),
        'library':tr('The text editor shows the full sample library schedule.','ലൈബ്രറിയുടെ മാതൃകാ സമയക്രമം മുഴുവൻ കാണാം.'),
        'reading':tr('Magnified text shows a reading circle at 11 and lunch at 12.30.','വലിയ അക്ഷരത്തിൽ 11 ന് വായനയും 12.30 ന് ഭക്ഷണവും കാണാം.')}
    def session():
        name=tr('Full-length demonstration','മുഴുനീള പ്രദർശനം')
        sections=[(0,'Spoken boot','ബൂട്ട് മെനു'),(40,'Workspaces','പ്രവർത്തന ഇടങ്ങൾ'),
                  (137,'Web reading','വെബ് വായന'),(330,'Writer','റൈറ്റർ'),(374,'Calc','കാൽക്ക്'),
                  (510,'WhatsApp · sign-in hidden','WhatsApp · പ്രവേശനം മറച്ചിരിക്കുന്നു'),(610,'Impress','ഇംപ്രസ്')]
        src='docs/demos/session'
        jumps=''.join(f'<li><a href="{src}.mp4#t={sec}" data-jump="{sec}">{sec//60}:{sec%60:02d} · {tr(en,ml)}</a></li>' for sec,en,ml in sections)
        return f"""<div class="recording" id="session-player">
<h2>{name} · 13:46</h2>
<p>{tr('Recorded in a virtual machine on 28 December 2026. Speech may sound muffled. Spoken and visual notes replace private screens, including WhatsApp sign-in, and third-party media. The original timing is preserved.',
'2026 ഡിസംബർ 28 ന് വെർച്വൽ മെഷീനിൽ പകർത്തിയത്. ശബ്ദം മങ്ങിയേക്കാം. WhatsApp പ്രവേശനം ഉൾപ്പെടെയുള്ള സ്വകാര്യ ദൃശ്യങ്ങൾക്കും മറ്റ് മാധ്യമങ്ങൾക്കും പകരം ശബ്ദവും കുറിപ്പുകളും ചേർത്തിട്ടുണ്ട്. സമയം മാറ്റിയിട്ടില്ല.')}</p>
<video id="session-video" aria-label="{name} · 13:46" controls playsinline preload="none" poster="boot-menu.jpg">
<source src="{src}.mp4" type="video/mp4">
<track kind="captions" srclang="en" label="English speech · condensed" {'' if l else 'default'} src="docs/demos/accessible/session.vtt">
<track kind="subtitles" srclang="ml" label="മലയാളം · ദൃശ്യവിവരണം" {'default' if l else ''} src="docs/demos/accessible/session-ml.vtt">
<track kind="subtitles" srclang="en" label="English action summaries" src="{src}.vtt"></video>
<div class="transport" hidden><button data-step="-10">{tr('Back 10 seconds','10 സെക്കൻഡ് പിന്നോട്ട്')}</button>
<button data-step="10">{tr('Forward 10 seconds','10 സെക്കൻഡ് മുന്നോട്ട്')}</button>
<label>{tr('Speed','വേഗം')}<select><option value="0.5">0.5×</option><option value="0.75">0.75×</option><option value="1" selected>1×</option><option value="1.5">1.5×</option><option value="2">2×</option></select></label></div>
<p role="status" class="clip-status"></p>
<details><summary>{tr('Play from a chapter','അധ്യായം തിരഞ്ഞെടുക്കുക')}</summary><ol>{jumps}</ol></details>
<details><summary>{tr('Listen with audio description','ശബ്ദവിവരണം കേൾക്കുക')} · English</summary>
<p>{tr('Narration pauses the original audio, so chapter times differ.','വിവരണം ചേർത്തതിനാൽ സമയക്രമം വ്യത്യസ്തമാണ്.')}</p>
<audio controls preload="none" aria-label="{name} · English audio description" src="docs/demos/accessible/session.m4a"></audio>
<a download href="docs/demos/accessible/session.m4a">{tr('Download described audio','ശബ്ദവിവരണം ഡൗൺലോഡ് ചെയ്യുക')} (M4A)</a></details>
<p>{tr('Speech may precede the action on screen. Rapid announcements are condensed in the English captions. Malayalam subtitles describe the actions.',
'ദൃശ്യത്തിനു മുമ്പ് ശബ്ദം കേട്ടേക്കാം. വേഗത്തിലുള്ള അറിയിപ്പുകൾ ഇംഗ്ലീഷിൽ ചുരുക്കിയിട്ടുണ്ട്. മലയാളത്തിൽ ദൃശ്യവിവരണം ലഭ്യമാണ്.')}</p>
<div class="links"><a href="docs/demos/accessible/session.txt">English speech (TXT)</a>
<a href="docs/demos/accessible/session.vtt" download>English captions (VTT)</a>
<a lang="ml" href="docs/demos/accessible/session-ml.txt">മലയാളം വിവരണം (TXT)</a>
<a lang="ml" href="docs/demos/accessible/session-ml.vtt" download>മലയാളം ദൃശ്യവിവരണം (VTT)</a></div>
<div class="links"><a href="{src}.mp4" download>{tr('Download full video','മുഴുവൻ വീഡിയോ ഡൗൺലോഡ് ചെയ്യുക')} (MP4)</a>
<a href="{src}.txt">{tr('Timed action summary','സമയക്രമത്തിലുള്ള വിവരണം')} (English TXT)</a>
<a href="{src}.vtt" download>{tr('Action subtitles','വിവരണങ്ങൾ')} (English VTT)</a></div></div>"""
    if n==1:
        main=f'''<div class="hero"><div class="art"><img src="docs/accelin.png" alt=""></div>
<div class="wrap intro"><p class="label">Accelin OS &nbsp; / &nbsp; {tr('Development preview','പരീക്ഷണ പതിപ്പ്')}</p>
<h1>{tr('Accessible Linux<br>from boot to<br><em>shutdown.</em>','തുടക്കം മുതൽ<br>ഷട്ട്ഡൗൺ വരെ<br><em>പ്രാപ്യമായ ലിനക്സ്</em>')}</h1>
<p class="lead">{tr('Accelin is an independent Linux distribution built around speech and keyboard access for blind and low-vision people.','കാഴ്ചയില്ലാത്തവർക്കും കാഴ്ചക്കുറവുള്ളവർക്കും ശബ്ദവും കീബോർഡ് നിയന്ത്രണവും നൽകുന്ന സ്വതന്ത്ര ലിനക്സ് വിതരണമാണ് ആക്സെലിൻ.')}</p>
<div class="actions"><a class="button" href="#demo"><span aria-hidden="true">▶</span> {tr('Full demo · 13:46','മുഴുവൻ വീഡിയോ · 13:46')}</a><a class="outline" href="#short-demo">{tr("Overview · 1:30","ആമുഖം · 1:30")}</a><a class="outline" href="{file(12,l)}">{tr('Explore features','സവിശേഷതകൾ')}</a></div></div></div>
<section class="wrap" id="demo" tabindex="-1">{session()}</section>
<section class="wrap split" id="short-demo" tabindex="-1"><div><p class="label">{tr('Prototype demo · 90 seconds','മാതൃക · 90 സെക്കൻഡ്')}</p>
<h2>{tr('Hear Accelin at work','ആക്സെലിൻ കേൾക്കുക')}</h2><p>{rows[64][2+l]}</p><p class="small">{rows[79][2+l]}</p>{link(79)}</div><div>{video()}</div></section>
<div class="light"><section class="wrap"><p class="label">{tr('Prototype features','മാതൃകയിലെ സൗകര്യങ്ങൾ')}</p><h2>{tr('Inside the development build','പരീക്ഷണ പതിപ്പിൽ')}</h2><div class="grid">'''
        for j in (33,22,25,52):
            main+=f'<article><h3>{link(j)}</h3><p>{rows[j][2+l]}</p></article>'
        main+=f'''</div>{links([12,13,79])}</section></div>
<section class="wrap split story"><div><p class="label">{tr('The founder','സ്ഥാപകൻ')}</p>
<h2>{tr('Why build a new Linux distribution?','പുതിയ ലിനക്സ് വിതരണം എന്തിന്?')}</h2>
<p>{rows[7][2+l]}</p><p>{rows[5][2+l]}</p>{links([7,6])}</div>
<div><h2>{tr('Project milestones','പദ്ധതിയുടെ ഘട്ടങ്ങൾ')}</h2>
<ol class="steps"><li><strong>{tr('December 2026 · Demonstrated','ഡിസംബർ 2026 · പ്രദർശനം')}</strong><p>{rows[95][2+l]}</p></li>
<li><strong>{tr('Next · Private beta','അടുത്തത് · സ്വകാര്യ ബീറ്റ')}</strong><p>{rows[55][2+l]}</p></li>
<li><strong>{tr('Planned · Pilot in India','പദ്ധതി · ഇന്ത്യയിലെ പരീക്ഷണം')}</strong><p>{tr('The first-year goal is to test everyday computing tasks with 50 participants at five institutions.','ആദ്യവർഷം അഞ്ച് സ്ഥാപനങ്ങളിൽ നിന്നുള്ള 50 പേരുമായി ദൈനംദിന കമ്പ്യൂട്ടർ ജോലികൾ പരീക്ഷിക്കുകയാണ് ലക്ഷ്യം.')}</p></li></ol>
{links([19,94,82])}</div></section>
<div class="dark"><section class="wrap split"><div><p class="label">{tr('First-year funding goal','ആദ്യ വർഷത്തെ ലക്ഷ്യം')}</p><h2>USD 90,000</h2>{link(100)}</div>
<div><p>{rows[98][2+l]}</p><p>{rows[9][2+l]}</p>{links([98,90,112])}</div></section></div>'''
    elif not n:
        main=f'''<section class="wrap"><h1>{title(n)}</h1><p>{desc}</p>
<div hidden id="finder"><div role="search"><label>{tr('Find a page','താൾ തിരയുക')} <input type="search" id="query"></label> <button type="button" id="reset-query">{tr('Clear search','തിരച്ചിൽ മായ്ക്കുക')}</button> <output for="query" id="count"></output></div>
<h2>{tr('Saved in this browser','ഈ ബ്രൗസറിൽ സൂക്ഷിച്ചത്')}</h2><ul id="saved"></ul></div>
<nav class="topics" aria-label="{tr('Jump to a section','വിഭാഗത്തിലേക്ക് പോകുക')}">{''.join(a('#topic-'+str(k),v[l]) for k,v in groups.items())}</nav>
<div class="grid" id="catalog" tabindex="-1">'''+''.join(f'<article id="topic-{k}" tabindex="-1"><h2>{groups[k][l]}</h2>{listing(k)}</article>' for k in groups)+'</div></section>'
    else:
        body=release_page(n,l,links,repo)+community(n,l,links,repo,mail)+project(n,l,links,mail)+render_guide(guides.get(file(n,0)),l)
        if n in (98,101,102,111,112):
            brochure=Path('docs')/('accelin-partnership-'+langs[l]+'.txt')
            brochure.write_text('\n\n'.join([
                'Accelin OS · '+tr('Funding and pilot partnerships','ധനസഹായവും സ്ഥാപന സഹകരണവും'),
                rows[1][2+l],rows[7][2+l],rows[95][2+l],
                tr('What independence looks like','സ്വതന്ത്ര ഉപയോഗം'),
                tr('Select an operating system by ear. Review a document by keyboard. Hear a cell value with its headings. These are tasks to evaluate on real equipment with blind and low-vision participants.',
                   'ശബ്ദം കേട്ട് സിസ്റ്റം തിരഞ്ഞെടുക്കുക. കീബോർഡ് ഉപയോഗിച്ച് രേഖ വായിക്കുക. തലക്കെട്ടുകൾക്കൊപ്പം സെല്ലിലെ മൂല്യം കേൾക്കുക. കാഴ്ചയില്ലാത്തവരും കാഴ്ചക്കുറവുള്ളവരും യഥാർത്ഥ ഉപകരണങ്ങളിൽ പരീക്ഷിക്കേണ്ട ജോലികളാണിവ.'),
                rows[100][2+l],rows[55][2+l],rows[102][2+l],
                tr('Suggested first step','ആദ്യ നിർദേശം'),rows[101][2+l],
                tr('Watch the demo','പ്രദർശനം')+' '+url(1,l)+'#demo',
                tr('Review the budget','ബജറ്റ്')+' '+url(100,l),
                tr('Contact the founder','സ്ഥാപകനെ ബന്ധപ്പെടുക')+' '+url(10,l)])+'\n',encoding='utf8')
            body+='<p>'+a(brochure.as_posix(),tr('Download funding and partnership brief (TXT)','ധനസഹായവും സഹകരണവും സംബന്ധിച്ച കുറിപ്പ് ഡൗൺലോഡ് ചെയ്യുക (TXT)'),'download')+'</p>'
        if n==7:
            body+='<h2>'+tr('From accessibility testing to operating system development','പ്രാപ്യതാ പരിശോധനയിൽ നിന്ന് ഓപ്പറേറ്റിങ് സിസ്റ്റം വികസനത്തിലേക്ക്')+'</h2>'
            body+='<p>'+tr('Noushad focuses on moments when a blind user might have to ask for sighted help. Choosing an operating system before login and recovering speech when an application stalls are two examples. Listen to the boot recording and explore the proposed tests for these tasks.',
                          'കാഴ്ചയില്ലാത്ത ഒരാൾക്ക് മറ്റൊരാളുടെ സഹായം വേണ്ടിവരുന്ന ഘട്ടങ്ങളിലാണ് നൗഷാദ് ശ്രദ്ധിക്കുന്നത്. പ്രവേശനത്തിനു മുമ്പുള്ള സിസ്റ്റം തിരഞ്ഞെടുപ്പും ആപ്പ് നിലയ്ക്കുമ്പോൾ ശബ്ദം വീണ്ടെടുക്കുന്നതും ഉദാഹരണങ്ങളാണ്. ബൂട്ട് വീഡിയോയും നിർദേശിച്ച പരീക്ഷണങ്ങളും പരിശോധിക്കാം.')+'</p>'+links([33,34,55,10])
        if n==36:
            body='<button type="button" id="open-settings" hidden>'+tr('Open display settings','കാഴ്ചാ ക്രമീകരണം തുറക്കുക')+'</button>'+body
        if n==109:
            body+='<h2>'+tr('28 December 2026 · Recorded demonstration','2026 ഡിസംബർ 28 · പ്രദർശനം')+'</h2><p>'+rows[64][2+l]+'</p>'+links([79])
            body+='<h2>'+tr('30 December 2026 · Android runtime','2026 ഡിസംബർ 30 · ആൻഡ്രോയ്ഡ് റൺടൈം')+'</h2><p>'+rows[95][2+l]+'</p>'+links([52,94])
        if n==102:
            body+='<h2>'+tr('Propose a pilot','പരീക്ഷണം നിർദേശിക്കാം')+'</h2><ol>'
            for en,ml in [('Choose one task, such as reviewing a spreadsheet without sighted help.','മറ്റൊരാളുടെ സഹായമില്ലാതെ സ്പ്രെഡ്ഷീറ്റ് വായിക്കുന്നതുപോലെ ഒരു ജോലി തിരഞ്ഞെടുക്കുക.'),
                          ('List the devices, languages and support the institution could provide. Leave out participant names.','സ്ഥാപനത്തിന് നൽകാവുന്ന ഉപകരണങ്ങളും ഭാഷകളും സഹായവും രേഖപ്പെടുത്തുക. പങ്കെടുക്കുന്നവരുടെ പേരുകൾ ഒഴിവാക്കുക.'),
                          ('Suggest a way to record barriers and repeat the task after a fix. Agree on consent and privacy before recruiting.','തടസ്സങ്ങൾ രേഖപ്പെടുത്തി പരിഹാരത്തിനു ശേഷം വീണ്ടും പരീക്ഷിക്കാനുള്ള വഴി നിർദേശിക്കുക. ആളുകളെ ചേർക്കുന്നതിനു മുമ്പ് സമ്മതവും സ്വകാര്യതയും സംബന്ധിച്ച് ധാരണയിലെത്തുക.')]:
                body+='<li>'+tr(en,ml)+'</li>'
            body+='</ol>'+links([55,87,98])
        if n in (119,127):
            body+='<h2>'+tr('Drafts and downloads','കരടുകളും ഡൗൺലോഡുകളും')+'</h2><p>'+tr('Community drafts and checksum comparisons run in this browser. Downloaded copies remain on your device. Copying a draft puts its text on your clipboard. Review it before sharing through email or public GitHub Issues.',
                    'കരടുകളും ചെക്ക്സം താരതമ്യവും ബ്രൗസറിൽ പ്രവർത്തിക്കുന്നു. ഡൗൺലോഡ് ചെയ്ത പകർപ്പുകൾ ഉപകരണത്തിൽ തുടരും. പകർത്തുന്ന കരട് ക്ലിപ്പ്ബോർഡിൽ എത്തും. ഇമെയിലിലോ GitHub ലോ പങ്കിടുന്നതിന് മുമ്പ് പരിശോധിക്കുക.')+'</p>'
        if n==124:
            body+='<p>'+tr('Reset display restores appearance settings. To remove a bookmark, open that page and activate Save page again. Clearing browser site data removes both settings and saved links.',
                    'കാഴ്ചാ ക്രമീകരണം പുനഃസ്ഥാപിക്കുന്നത് രൂപം മാറ്റും. സൂക്ഷിച്ച ലിങ്ക് ഒഴിവാക്കാൻ ആ താളിൽ വീണ്ടും സൂക്ഷിക്കൽ ബട്ടൺ അമർത്തുക. സൈറ്റ് ഡാറ്റ നീക്കിയാൽ ക്രമീകരണങ്ങളും ലിങ്കുകളും നീങ്ങും.')+'</p>'
        if n==98:
            body+='<h2>'+tr('Why fund Accelin?','ആക്സെലിന് ധനസഹായം നൽകുന്നത് എന്തിന്?')+'</h2>'
            body+='<p>'+tr('When speech fails before sign-in, a blind user may need someone else to choose an operating system or recover a stalled computer. Accelin brings spoken feedback to these stages. Funding would let testers check whether that independence holds across different keyboards, audio devices and computers.',
                            'പ്രവേശനത്തിനു മുമ്പ് ശബ്ദം നഷ്ടപ്പെട്ടാൽ സിസ്റ്റം തിരഞ്ഞെടുക്കാനോ വീണ്ടെടുക്കാനോ മറ്റൊരാളുടെ സഹായം വേണ്ടിവന്നേക്കാം. ഈ ഘട്ടങ്ങളിൽ ആക്സെലിൻ ശബ്ദസഹായം നൽകുന്നു. വിവിധ കീബോർഡുകളിലും ശബ്ദ ഉപകരണങ്ങളിലും കമ്പ്യൂട്ടറുകളിലും സ്വതന്ത്രമായി പ്രവർത്തിക്കാമോ എന്ന് പരിശോധിക്കാൻ ധനസഹായം സഹായിക്കും.')+'</p>'
            body+='<p>'+tr('For a pilot, record which tasks participants complete independently, where assistance is needed and which barriers remain after retesting. These are proposed measures. No pilot results are claimed.',
                            'പരീക്ഷണത്തിൽ സ്വതന്ത്രമായി പൂർത്തിയാക്കിയ ജോലികളും സഹായം വേണ്ടിവന്ന ഘട്ടങ്ങളും വീണ്ടും പരിശോധിച്ചിട്ടും നിലനിൽക്കുന്ന തടസ്സങ്ങളും രേഖപ്പെടുത്താം. ഇവ നിർദേശങ്ങളാണ്. പരീക്ഷണ ഫലങ്ങളല്ല.')+'</p>'+links([19,55,79])
        if n==87:
            body+=links([55])
        if n==63:
            body+='<p>'+a(manual_path(l),tr('Download all guides in English (TXT)','എല്ലാ സഹായികളും മലയാളത്തിൽ ഡൗൺലോഡ് ചെയ്യുക (TXT)'),'download')+'</p>'
            for en,ml,ids in chapters:
                body+='<h2>'+tr(en,ml)+'</h2>'+collection(ids)
        if n in (64,67):
            body+=links([79,69,71])
        if n==71:
            body+=links([72,91,126])
        if n in (73,74):
            body+=links([48,52,65])
        if n in (75,77):
            body+=links([76,87,85])
        if n==36:
            body+='<h2>'+tr('Reading preferences','വായനാ ക്രമീകരണങ്ങൾ')+'</h2>'
            body+='<p>'+tr('Use A− and A+ to set text size from 100% to 200%. In Display settings you can also adjust line, word and letter spacing, underline links and reduce motion. Escape closes the panel. Reset display restores system preferences without deleting saved pages.',
                           'അക്ഷര വലുപ്പം 100% മുതൽ 200% വരെ മാറ്റാൻ A−, A+ ഉപയോഗിക്കുക. കാഴ്ചാ ക്രമീകരണത്തിൽ വരി, വാക്ക്, അക്ഷരം എന്നിവയുടെ അകലം മാറ്റാം. ലിങ്കുകൾക്ക് അടിവര നൽകാം, ചലനം കുറയ്ക്കാം. Escape അമർത്തി അടയ്ക്കാം. പഴയ ക്രമീകരണം തിരഞ്ഞെടുത്താലും സൂക്ഷിച്ച താളുകൾ നഷ്ടമാകില്ല.')+'</p>'
            body+=links([25,26])
        if n in (119,120,124,127):
            body+='<p><strong>'+tr('Draft for review','പരിശോധനയ്ക്കുള്ള കരട്')+'</strong></p>'
        if n in (16,37):
            body+='<p>'+link(87)+'</p>'
        if n in (29,39,79):
            body+='<p>'+a(repo+'/tree/main/docs/demos',tr('Recording notes and action summaries','വീഡിയോ കുറിപ്പുകളും സംഗ്രഹവും'))+'</p>'
        if n==25:
            body+='<p>'+tr('In the Zoom list, press Down Arrow to change 150% to 200%. Shift + Tab returns to the checkbox. Press Space to switch magnification off.','Zoom പട്ടികയിൽ താഴേയ്ക്കുള്ള അമ്പ് അമർത്തി 150% ൽ നിന്ന് 200% ആക്കുക. Shift + Tab വഴി മടങ്ങി Space അമർത്തി വലുതാക്കൽ ഓഫ് ചെയ്യുക.')+'</p>'
        if n==119:
            body+='<p>'+tr('To remove saved links, open each saved page and press Save page again. Clearing site data removes local preferences and bookmarks.','സൂക്ഷിച്ച താളിൽ വീണ്ടും സൂക്ഷിക്കൽ ബട്ടൺ അമർത്തി നീക്കാം. ബ്രൗസറിലെ സൈറ്റ് ഡാറ്റ മായ്ച്ചാൽ ക്രമീകരണങ്ങളും മായും.')+'</p>'

        if n in (10,99,101,102,103,104,105,106,111,116,121,127,128):
            body+=a(mail,tr('Email the founder','സ്ഥാപകന് ഇമെയിൽ അയയ്ക്കുക'))
        if n in (85,87,89,93,121):
            body+='<p>'+a(repo+'/issues',tr('Open GitHub Issues','GitHub Issues തുറക്കുക'))+'</p>'
        if n in [10,18,126]:
            body+='<p>'+a(repo+'/security/advisories/new',tr('Report a vulnerability privately','സുരക്ഷാ പിഴവ് സ്വകാര്യമായി അറിയിക്കുക'))+'</p>'
        if n in (50,100):
            data={50:[('Calc',tr('Addition','കൂട്ടൽ')),('Writer',tr('Text entry','എഴുത്ത്')),('Impress',tr('Slides','സ്ലൈഡുകൾ'))],100:list(zip(tr(['Equipment','Office','Staff','Tools','User testing','Legal and administration','Hosting','Contingency','Buffer'],['ഉപകരണങ്ങൾ','ഓഫീസ്','വികസനം','സോഫ്റ്റ്‌വെയർ','പരിശോധന','നിയമവും ഭരണവും','ഹോസ്റ്റിങ്','അപ്രതീക്ഷിതം','കരുതൽ']),[40000,10320,29000,4000,1000,1000,400,600,3680]))}[n]
            if n==100:
                assert sum(y for _,y in data[:-1])==86320 and sum(y for _,y in data)==90000
                data=[(x,format(y,',')) for x,y in data]
            body+=f'<table><caption>{title(n)}</caption><tr><th>{tr("Item","ഇനം")}</th><th>{"USD" if n==100 else tr("Demonstrated task","പ്രദർശനം")}</th></tr>'+''.join(f'<tr><th scope="row">{x}</th><td>{y}</td></tr>' for x,y in data)+'</table>'
        if n in (33,22):
            body+='<h2>'+tr('Recordings and text guides','വീഡിയോകളും വിവരണങ്ങളും')+'</h2>'
            body+='<p>'+tr('Recorded in a virtual machine. Speech may sound muffled. English guides summarize selected actions.','വെർച്വൽ മെഷീനിലെ ശബ്ദം മങ്ങിയേക്കാം. ഇംഗ്ലീഷ് കുറിപ്പുകൾ പ്രധാന പ്രവർത്തനങ്ങൾ വിവരിക്കുന്നു.')+'</p>'
        clips={22:['desktop','calc'],33:['boot'],39:['writer','calc','impress'],25:['magnifier','reading'],26:['high-contrast'],79:list(titles)}
        if n in clips:
            if n==79:
                body+=session()
                body+='<nav class="contents" aria-label="'+tr('Choose a video','വീഡിയോ തിരഞ്ഞെടുക്കുക')+'"><ul>'
                body+=''.join(f'<li><a href="#clip-{key}">{titles[key][l]} · {clock(lengths[key])}</a></li>' for key in clips[n])+'</ul></nav>'
                body+='<p>'+tr('Select a time in a transcript to replay that moment. Rapid and interrupted announcements are condensed. The three display videos have no original sound.','വീണ്ടും കേൾക്കാൻ വിവരണത്തിലെ സമയം തിരഞ്ഞെടുക്കുക. വേഗത്തിലുള്ളതും മുറിഞ്ഞതുമായ വായന ചുരുക്കിയിട്ടുണ്ട്. മൂന്ന് ദൃശ്യ വീഡിയോകളിൽ യഥാർത്ഥ ശബ്ദമില്ല.')+'</p>'
            for key in clips[n]:
                suffix=tr(' · Silent',' · നിശ്ശബ്ദം') if key in silent else ''
                body+=f'<h2 tabindex="-1" id="clip-{key}">{titles[key][l]} · {clock(lengths[key])}{suffix}</h2>'
                body+=video() if key=='overview' else player(key,l)
                if n==79:
                    body+='<p>'+a('#main',tr('Back to video list','വീഡിയോ പട്ടികയിലേക്ക്'))+'</p>'
        for j,key,pics in [(25,'magnifier',['magnifier-start','magnifier-150','magnifier-200']),(26,'high-contrast',['standard','high-contrast']),(25,'reading',['library','reading'])]:
            if n in (79,j,112):
                if n==112:
                    body+='<p>'+a(visual+key+'.mp4',titles[key][l]+' MP4')+'</p>'
                else:
                    body+='<h2>'+titles[key][l]+tr(' screenshots',' ചിത്രങ്ങൾ')+'</h2>'
                if n!=j: body+='<p>'+link(j)+'</p>'
                for pic in pics:
                    body+=a(visual+pic+'.png',f'<img class="shot" loading="lazy" src="{visual+pic}.png" alt="{shots[pic]}">')
        if n==112: body+=a('docs/accelin.png',tr('Project logo','ലോഗോ'))
        ref=refs.get(n,refs[g])
        source=repo+('/blob/main/' if ref.endswith('.md') else '/tree/main/')+ref
        nextlinks=links(related.get(n,[g,0]))
        neighbours=[]
        if n>g: neighbours.append(link(n-1,tr('Previous · ','മുൻ താൾ · ')+title(n-1)))
        if n<128 and section(n+1)==g: neighbours.append(link(n+1,tr('Next · ','അടുത്ത താൾ · ')+title(n+1)))
        pager=f'<nav class="pager" aria-label="{tr("Section pages","വിഭാഗത്തിലെ താളുകൾ")}">{"".join(neighbours)}</nav>'
        main=f'''<div class="banner"><div class="wrap">{crumbs}<h1>{title(n)}</h1></div></div>
<div class="wrap content"><article><p class="summary">{escape(desc)}</p>{body}
<p>{a(source,tr('Project reference on GitHub','GitHub രേഖ')+' · '+ref)}</p>
<button id="save" hidden aria-pressed="false">{tr('Save page','താൾ സൂക്ഷിക്കുക')}</button> <span role="status" id="status"></span>
<h2>{tr('Explore further','കൂടുതൽ അറിയുക')}</h2>{nextlinks}{pager}</article>
<nav class="panel" aria-label="{groups[g][l]}"><h2>{groups[g][l]}</h2>{listing(g)}</nav></div>'''
    return head+main+foot

chapters=[
    ('Start here','ഇവിടെ തുടങ്ങുക',[64,36,69,67]),
    ('Installation and migration','ഇൻസ്റ്റലേഷനും മാറ്റവും',[65,73,74]),
    ('Speech and recovery','ശബ്ദവും വീണ്ടെടുക്കലും',[33,22,34,71,72]),
    ('Applications and devices','ആപ്പുകളും ഉപകരണങ്ങളും',[35,52,48,17]),
    ('Development and testing','വികസനവും പരിശോധനയും',[75,13,76,77,87,94])
]
guide_ids=[i for _,_,ids in chapters for i in ids]
assert len(guide_ids)==len(guides) and {file(i,0) for i in guide_ids}==set(guides)

def manual_path(l):
    return f'docs/accelin-manual-{langs[l]}.txt'

def write_manual(l):
    lines=['Accelin OS · '+rows[63][l],rows[63][2+l],url(63,l),'']
    lines.extend(f'{num}. {rows[i][l]}' for num,i in enumerate(guide_ids,1))
    for num,i in enumerate(guide_ids,1):
        lines.extend(['',f'{num}. {rows[i][l]}',url(i,l),rows[i][2+l]])
        step=0
        for kind,en,ml in guides[file(i,0)]:
            step=step+1 if kind=='li' else 0
            if kind=='h2':
                lines.append('')
            lines.append((f'{step}. ' if step else '')+(en,ml)[l])
    Path(manual_path(l)).write_text('\n'.join(lines)+'\n',encoding='utf8')

for language in range(len(langs)):
    write_manual(language)

write_media()
write_session()
urls=[]
for l in range(len(langs)):
    for n in range(129):
        dest=file(n,l)
        assert url(n,l) not in urls
        Path(dest).write_text(render(n,l),encoding='utf8')
        urls.append(url(n,l))
Path('sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{u}</loc></url>' for u in urls)+'</urlset>',encoding='utf8')
Path('robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {base}sitemap.xml\n',encoding='utf8')
print(len(urls),'pages')
