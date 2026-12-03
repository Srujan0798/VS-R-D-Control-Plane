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
        q=norm(o.get('quote',''))
        serial=json.dumps(o,ensure_ascii=False)
        phone=re.search(r'(?<!\d)(?:\+91[\s-]*)?(?:0[\s-]*)?[6-9](?:[\s-]*\d){9}(?!\d)',serial)
        credential=re.search(r'(?i)(?:\b(?:password|passwd|pwd|api[_\s-]*key|secret)\b\s*[:=]\s*\S+|\b(?:otp|one[-\s]*time\s+(?:password|code)|authenticator\s+code)\b\s*(?:is\s*[:=]?|[:=])?\s*\d{4,8}\b|\b(?:bank\s+)?account\s+(?:number|no)\.?\s*(?:is\s*[:=]?|[:=])?\s*\d{6,18}\b)',serial)
        if len(q)>=15 and q in text_of(o.get('source','')) and not phone and not credential: ok+=1
        else:
            bad+=1
            reason='PHONE' if phone else 'CREDENTIAL' if credential else 'QUOTE'
            drops.append(f"{o.get('id')} | {reason} | {o.get('source','')[:40]} | {o.get('quote','')[:60]}")
print(f'quote OK {ok} / {ok+bad}')
open('raw/QUOTE_CHECK.txt','w').write('\n'.join(drops)+'\n')
