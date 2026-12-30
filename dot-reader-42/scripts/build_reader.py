"""Render a conversation reader from a frozen, authorized transcript. Stdlib only."""
import argparse, html, json, re
from pathlib import Path

STYLE = """*{box-sizing:border-box}html{color-scheme:dark;background:#121212;color:#e9e9eb;scroll-behavior:smooth}body{font:16px/1.6 system-ui,sans-serif;margin:0}main{max-width:780px;margin:auto;padding:1.2rem 1rem 4rem}h1{font-size:1.2rem;font-weight:650;margin:0 0 .8rem}a{color:#b0d8ff}nav{border-block:1px solid #333;padding:.65rem 0;margin:1rem 0;display:flex;gap:.8rem;overflow:auto;white-space:nowrap}article{margin:1.5rem 0;scroll-margin-top:1rem}article.user{margin-left:auto;max-width:min(82%,560px);background:#262629;padding:.85rem 1rem;border-radius:18px}article.assistant{padding:0 .15rem}time,.speaker{font-size:.78rem;color:#b8b8bd}.speaker{font-weight:650}.body{white-space:pre-wrap;overflow-wrap:anywhere;margin-top:.3rem}details{border-left:2px solid #68686e;margin-top:.8rem;padding-left:.7rem;color:#c5c5cd;font-size:.9rem}summary{cursor:pointer;font-weight:600}footer{font-size:.85rem;color:#c5c5cd;border-top:1px solid #333;padding-top:1rem}a:focus-visible,summary:focus-visible{outline:2px solid #a9d4ff;outline-offset:3px}@media(max-width:600px){main{padding:1rem .8rem 3rem}article.user{max-width:94%}nav{font-size:.82rem}}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}"""

def load(path):
    raw=json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(raw,dict) or set(raw)!={'title','messages'} or not isinstance(raw['title'],str) or not raw['title'].strip():
        raise ValueError('Expected title and messages only')
    if not isinstance(raw['messages'],list) or not raw['messages']:
        raise ValueError('Supply at least one message in source order')
    seen=set()
    for m in raw['messages']:
        if not isinstance(m,dict) or not {'id','speaker','time','body'}<=m.keys() or set(m)-{'id','speaker','time','body','note'} or not all(isinstance(v,str) for v in m.values()):
            raise ValueError('Invalid message record')
        if not re.fullmatch(r'[A-Za-z0-9_-]{1,80}',m['id']) or m['id'] in seen or m['speaker'] not in {'user','assistant'}:
            raise ValueError('Use unique stable IDs and user/assistant speakers')
        seen.add(m['id'])
    return raw

def build(raw,out):
    out.mkdir(parents=True,exist_ok=True); title=html.escape(raw['title']); nodes=[]; nav=[]; md=[f"# {raw['title']}\n"]
    for n,m in enumerate(raw['messages'],1):
        i=m['id']; speaker=m['speaker']; label='User' if speaker=='user' else 'Assistant'; stamp=html.escape(m['time']); body=html.escape(m['body'],quote=False)
        nav.append(f'<a href="#{i}">{n}. {label}</a>'); note=''
        if 'note' in m and m['note']:
            note=f'<details><summary>Interpretation note</summary><div class="body">{html.escape(m["note"],quote=False)}</div></details>'
        nodes.append(f'<article class="{speaker}" id="{i}"><div><span class="speaker">{label}</span> <time>{stamp}</time></div><div class="body transcript-body">{body}</div>{note}</article>')
        # Exact body bytes preserved; headings delimit records, notes excluded.
        md.append(f"\n## {n}. {label} | {m['time']} | {i}\n\n{m['body']}\n")
    page=f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{STYLE}</style></head><body><main><h1>{title}</h1><nav aria-label="Chronological timeline">{"".join(nav)}</nav>{"".join(nodes)}<footer><a href="transcript.json" download>Exact transcript JSON</a> · <a href="transcript.md" download>Markdown transcript</a></footer></main></body></html>'
    (out/'reader.html').write_bytes(page.encode());(out/'transcript.json').write_bytes((json.dumps(raw,ensure_ascii=False,indent=2)+'\n').encode());(out/'transcript.md').write_bytes(''.join(md).encode())

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('transcript',type=Path);p.add_argument('output',type=Path);a=p.parse_args();build(load(a.transcript),a.output)
