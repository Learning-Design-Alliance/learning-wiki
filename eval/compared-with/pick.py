"""pick.py <kind/slug> <out dir> - causal studies behind a design page whose full text is on hand, for its "Compared with" section (README.md)."""
import sys,json,re
sys.path.insert(0,'scripts')
import check_load_bearing as c
from pathlib import Path
D=Path(sys.argv[2]);strip=lambda t:re.sub(r'<!--.*?-->','',t,flags=re.S)
so=c.sources_of();by={}
for l in open('sources/manifest.ndjson'):
    d=json.loads(l)
    if d.get('doi'): by.setdefault(d['doi'].lower(),[]).append(d)
rec={}
for f in Path('observations').glob('*.yaml'):
    m=re.search(r'^  doi: "?([^"\n]+)',f.read_text(),re.M)
    if m: rec.setdefault(m[1].lower(),[]).append(f.stem)
P={sys.argv[1].split('/')[1]:[sys.argv[1]]};(D/'src').mkdir(parents=True,exist_ok=True)
for name,pg in P.items():
    cl=set()
    for f in Path('eval/synthesis').glob('*.json'):
        d=json.load(open(f))
        if d['principle'] in pg:
            for x in d['findings']: cl|={x['hub']}|{m[0] for m in x['members']}
    for p in pg: cl|=set(re.findall(r'\.\./claims/([^)>\s]+)\.md',strip(Path(p+'.md').read_text())))
    st={}
    for s in cl:
        p=Path(f'claims/{s}.md')
        if not p.exists(): continue
        title,ents=c.units(p);raw=strip(p.read_text());kinds=[re.search(r'causal · r([123?])',b) for b in re.split(r'^### ',re.search(r'^## Evidence\n(.*?)(?=^## |\Z)',raw,re.S|re.M)[1],flags=re.M)[1:]]
        if len(kinds)!=len(ents): continue
        for (a,b,subs),k in zip(ents,kinds):
            m=re.search(r'10\.\d{4,9}/[^\s)\]>]+(?:\([^)]*\)[^\s)\]>]*)*',b)
            if not k: continue
            doi=m[0].rstrip('.,;').lower() if m else None;key=doi or b.split('\n')[0]
            h=c.cached_article(b,so.get(s,[])) or (doi and (c.cached_article(b,by.get(doi,[])) or c.open_full_text(doi,b,offline=True)))
            x=st.setdefault(key,dict(doi=doi,cite=[l for l in b.split('\n')[1:] if l.strip()][0][:260],r=k[1],claims={},text=None,rec=rec.get(doi,[])))
            x['claims'][s]=dict(anchor=a,title=title,q=(re.search(r'`q([1-4])',b) or [0,'?'])[1])
            if h and len(h[1])>15000 and not x['text']: x['text']=h[1]
    L=sorted((x for x in st.values() if x['text']),key=lambda x:(not x['rec'],x['r'] not in'23',-len(x['claims'])))
    print(name,'claims',len(cl),'causal studies',len(st),'with full text',len(L),'with a record',sum(bool(x['rec']) for x in L))
    out=[]
    for i,x in enumerate(L[:45]):
        n=f'{name[:2]}{i:02d}';(D/'src'/f'{n}.txt').write_text(x.pop('text'));out.append(dict(n=n,**x));print(' ',n,'r'+x['r'],x['rec'],x['cite'][:120],'|',next(iter(x['claims'].values()))['title'][:90])
    json.dump(out,open(D/f'{name}.json','w'),indent=1)
