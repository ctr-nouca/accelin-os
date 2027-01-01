"""Read and render bilingual guides. Guide text is escaped, never raw HTML."""
from html import escape
from pathlib import Path
from itertools import groupby

def load_guides(path):
    guides={}
    current=None
    for line_no,line in enumerate(Path(path).read_text(encoding='utf-8-sig').splitlines(),1):
        if not line.strip():
            continue
        if line.startswith('@'):
            current=line[1:]+'.html'
            if current in guides:
                raise ValueError(f'Duplicate guide at line {line_no}')
            guides[current]=[]
            continue
        kind={'# ':'h2','1 ':'li'}.get(line[:2],'p')
        pair=(line if kind=='p' else line[2:]).split('|')
        if not current or len(pair)!=2 or not all(s.strip() for s in pair):
            raise ValueError(f'Incomplete translation at line {line_no}')
        if kind!='h2' and not guides[current]:
            raise ValueError(f'Missing heading at line {line_no}')
        guides[current].append((kind,*pair))
    return guides

def render_guide(blocks,language):
    if not blocks:
        return ''
    label=('On this page','ഈ താളിൽ')[language]
    headings=[escape(row[1+language]) for row in blocks if row[0]=='h2']
    items=''.join(f'<li><a href="#part-{i}">{h}</a></li>' for i,h in enumerate(headings,1))
    parts=[f'<nav class="contents" aria-label="{label}"><strong>{label}</strong><ul>{items}</ul></nav>']
    index=0
    for kind,rows in groupby(blocks,key=lambda row:row[0]):
        if kind=='li':
            parts.append('<ol>')
        for row in rows:
            attr=''
            if kind=='h2':
                index+=1
                attr=f' id="part-{index}" tabindex="-1"'
            parts.append(f'<{kind}{attr}>{escape(row[1+language])}</{kind}>')
        if kind=='li':
            parts.append('</ol>')
    return '\n'.join(parts)
