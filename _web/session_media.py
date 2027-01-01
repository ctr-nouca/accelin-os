"""Build alternatives using the public, privacy-edited session timeline only."""
from pathlib import Path
from describe import base, out


def stamp(seconds):
    ms=round(seconds*1000)
    return f'00:{ms//60000:02}:{ms//1000%60:02}.{ms%1000:03}'


def write_session():
    def lines(name):
        return Path('_web',name).read_text(encoding='utf-8-sig').splitlines()

    speech=[]
    for line in lines('session-speech.txt'):
        start,end,text=line.split(' ',2)
        speech.append((float(start),float(end),text))
    offsets={'boot':(0,20),'desktop':(40,112),'calc':(376.5,435),'impress':(608.5,645)}
    for line in lines('captions.txt'):
        if line.startswith('@'):
            section=line[1:]
        elif line.strip() and section in offsets:
            start,end,_,text=line.split(' ',3)
            offset,stop=offsets[section]
            if offset+float(start)<stop:
                speech.append((offset+float(start),min(stop,offset+float(end)),text))
    speech.append((39.1,40,'Desktop ready.'))
    actions=(base/'session.txt').read_text(encoding='utf8').splitlines()[2:]
    ml=lines('session-ml.txt')
    assert len(ml)==len(actions)
    summaries=[]
    for row,translation in zip(actions,ml):
        time,text=row.split('  ',1)
        start=60*int(time[:2])+int(time[3:])
        summaries.append((start,start+6,translation))
        if text.startswith('Recording note:'):
            speech.append((start+.5,start+8,'[Narrator] '+text.split(': ',1)[1]))
    for name,entries in [('session',sorted(speech)),('session-ml',summaries)]:
        last=0
        vtt=['WEBVTT','']
        transcript=[]
        for start,end,text in entries:
            assert last<=start<end<=826.1,(last,start,end)
            last=end
            vtt.extend([f'{stamp(start)} --> {stamp(end)}',text,''])
            transcript.append(stamp(start)[3:8]+'  '+text)
        (out/(name+'.vtt')).write_text('\n'.join(vtt),encoding='utf8')
        (out/(name+'.txt')).write_text('\n'.join(transcript)+'\n',encoding='utf8')
