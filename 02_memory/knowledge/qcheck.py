import json,sys,glob,os,re,unicodedata
def norm(s): s=unicodedata.normalize('NFKC',s); s=re.sub(r'[‘’]',"'",s); s=re.sub(r'[“”]','"',s); return re.sub(r'\s+',' ',s).strip().lower()
cache={}
def text_of(src):
    if src in cache: return cache[src]
    cands=[p for p in glob.glob('inputs/**/*',recursive=True) if os.path.isfile(p) and (os.path.basename(p)==os.path.basename(src) or src in p)]
    t=' '.join(open(p,encoding='utf-8',errors='ignore').read() for p in cands)
    t=re.sub(r'(?m)^\d{4}\t','',t); cache[src]=norm(t); return cache[src]
ok=bad=0; drops=[]
for f in sys.argv[1:]:
    for i,l in enumerate(open(f,encoding='utf-8')):
        try: o=json.loads(l)
        except Exception: drops.append(f'{f}:{i+1} BADJSON'); bad+=1; continue
        q=norm(o.get('quote','')); 
        if len(q)>=15 and q in text_of(o.get('source','')): ok+=1
        else: bad+=1; drops.append(f"{o.get('id')} | {o.get('source','')[:40]} | {o.get('quote','')[:60]}")
print(f'quote OK {ok} / {ok+bad}')
open('raw/QUOTE_CHECK.txt','a').write('\n'.join(drops)+'\n')
