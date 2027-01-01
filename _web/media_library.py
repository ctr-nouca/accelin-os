"""Create timed English captions and linear transcripts from the reviewed recordings."""
from pathlib import Path
from html import escape
from describe import notes, silent, base, out

titles={
    'overview':('Accelin in 90 seconds','90 സെക്കൻഡിൽ ആക്സെലിൻ'),
    'demonstration':('Edited highlights','തിരഞ്ഞെടുത്ത ഭാഗങ്ങൾ'),
    'boot':('Boot menu and sign-in','ബൂട്ട് മെനുവും ലോഗിനും'),
    'desktop':('Workspaces and applications','വർക്ക്‌സ്പേസുകളും ആപ്പുകളും'),
    'writer':('Typing in Writer','Writer ൽ ടൈപ്പ് ചെയ്യൽ'),
    'calc':('Addition in Calc','Calc ൽ കൂട്ടൽ'),
    'impress':('Presentation templates','അവതരണ മാതൃകകൾ'),
    'magnifier':('Magnification','വലുതാക്കൽ'),
    'high-contrast':('High contrast','ഉയർന്ന കോൺട്രാസ്റ്റ്'),
    'reading':('Follow the text cursor','ടെക്സ്റ്റ് കർസർ പിന്തുടരുക')}
lengths=dict(zip(titles,[90,190.033,40,74.5,32.5,59,39.5,19.033,16.066,24.033]))
def clock(t):
    return f'{int(t)//60}:{int(t)%60:02}'
def stamp(t):
    m,s=divmod(round(t*1000),60000)
    return f'00:{m:02}:{s//1000:02}.{s%1000:03}'

def read_cues():
    cues={key:[] for key in titles}
    for line in Path('_web/captions.txt').read_text(encoding='utf-8-sig').splitlines():
        if line.startswith('@'):
            key=line[1:]
            continue
        start,end,combined,text=line.split(' ',3)
        start,end=float(start),float(end)
        cues[key].append((start,end,text))
        if combined!='-':
            offset=float(combined)-start
            cues['demonstration'].append((float(combined),end+offset,text))
        if key=='boot':
            cues['overview'].append((start,end,text))
        if key=='desktop' and 54<=start<63:
            cues['overview'].append((start-12,end-12,text))
        if key=='calc' and 8<=start<43:
            cues['overview'].append((start+45.5,end+45.5,text))
    for key,items in cues.items():
        assert items
        for i,(start,end,text) in enumerate(items):
            stop=min(end,items[i+1][0] if i+1<len(items) else lengths[key])
            assert 0<=start<stop<=lengths[key],(key,start,stop)
            items[i]=(start,stop,text)
    return cues

def write_media():
    cues=read_cues()
    out.mkdir(exist_ok=True)
    for key,items in cues.items():
        assert (out/(key+'.m4a')).is_file(),key
        captions='WEBVTT\n\n'+''.join(f'{stamp(a)} --> {stamp(b)}\n{text}\n\n' for a,b,text in items)
        (out/(key+'.vtt')).write_text(captions.rstrip()+'\n',encoding='utf8')
        lines=[titles[key][0],'Times refer to the original video.']
        if key in silent:
            lines+=['Silent demonstration. The following text describes visible actions.']
            events=[(a,'Action',text) for a,b,text in items]
        else:
            lines+=['Reader speech is condensed where announcements overlap or break off. Typing echoes are grouped into words. Visual and spoken events may occur at different times.']
            events=[(a,'Reader',text) for a,b,text in items]
            for line in (base/(key+'.txt')).read_text(encoding='utf-8-sig').splitlines():
                if len(line)>7 and line[2]==':' and line[5:7]=='  ':
                    sec=60*int(line[:2])+int(line[3:5])
                    events.append((sec,'Action',line[7:]))
        lines+=['']+[f'{clock(sec)}  {label} — {text}' for sec,label,text in sorted(events)]
        lines+=['','Additional narration in the audio edition']+[text for _,text in notes[key]]
        (out/(key+'.txt')).write_text('\n'.join(lines)+'\n',encoding='utf8')

def player(key,l,compact=False):
    def tr(en,ml): return (en,ml)[l]
    name=titles[key][l]
    src=(base/('display-accessibility' if key in silent else '')/(key+'.mp4')).as_posix()
    files=(out/key).as_posix()
    poster=' poster="boot-menu.jpg"' if key=='overview' else ''
    vtt=files+'.vtt'
    label='English visual descriptions' if key in silent else 'English captions'
    if key=='overview': poster+=' id="overview"'
    transcript=(out/(key+'.txt')).read_text(encoding='utf8')
    start=transcript.index('\n\n')
    lines=transcript[start:].strip().split('\n\n')[0].splitlines()
    entries=[]
    for line in lines:
        time,content=line.split('  ',1)
        m,s=map(int,time.split(':'))
        entries.append(f'<li><a href="{src}#t={m*60+s}" data-jump="{m*60+s}" aria-label="Play {escape(titles[key][0])} at {time}">{time}</a> {escape(content)}</li>')
    transcript_view=f"""<details class="text-track"><summary>{tr('Read transcript','വിവരണം വായിക്കുക')} · English</summary>
<p>{tr('Select a time to play the original video.','വീഡിയോ കാണാൻ സമയം തിരഞ്ഞെടുക്കുക.')}</p>
<ol lang="en">{''.join(entries)}</ol></details>"""
    if compact:
        transcript_view=''
    return f"""<div class="recording" data-clip="{key}">
<video controls playsinline preload="none"{poster} aria-label="{name}">
<source src="{src}" type="video/mp4">
<track kind="captions" label="{label}" src="{vtt}" srclang="en" default></video>
<div class="transport" hidden>
<button type="button" data-step="-10">{tr('Back 10 seconds','10 സെക്കൻഡ് പിന്നോട്ട്')}</button>
<button type="button" data-step="10">{tr('Forward 10 seconds','10 സെക്കൻഡ് മുന്നോട്ട്')}</button>
<label>{tr('Speed','വേഗം')}<select aria-label="{name} · {tr('Playback speed','വേഗം')}">
<option value="0.5">0.5×</option><option value="0.75">0.75×</option><option value="1" selected>1×</option><option value="1.25">1.25×</option><option value="1.5">1.5×</option><option value="2">2×</option></select></label>
</div><p role="status" class="clip-status"></p>
{transcript_view}
<details><summary>{tr('Listen with audio description','ശബ്ദവിവരണം കേൾക്കുക')} · English</summary>
<p>{tr('A separate audio edition adds spoken descriptions. Its timing differs from the video.','പ്രത്യേക ശബ്ദപതിപ്പിൽ വിവരണം ചേർത്തതിനാൽ സമയം വീഡിയോയിൽ നിന്ന് വ്യത്യസ്തമാണ്.')}</p>
<audio controls preload="none" src="{files}.m4a" aria-label="{name} · {tr('Described audio','ശബ്ദവിവരണം')}"></audio>
<a href="{files}.m4a" download>{name} · {tr('Download audio','ഓഡിയോ ഡൗൺലോഡ്')} (M4A)</a></details>
<div class="links"><a href="{src}" download>{name} (MP4)</a>
<a href="{files}.txt" download>{name} · {tr('Transcript','വിവരണം')} (TXT)</a>
<a href="{vtt}" download>{name} · {tr('Captions','അടിക്കുറിപ്പുകൾ')} (VTT)</a></div></div>"""
