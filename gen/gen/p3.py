import unicodedata
def norm(s):
    s=unicodedata.normalize('NFKD',s or '').lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    s=re.sub(r'\bthe\b','',s)
    return re.sub(r'\s+',' ',s).strip()
def cm(t,q):
    u='https://v3-cinemeta.strem.io/catalog/%s/top/search=%s.json'%(t,urllib.parse.quote(q))
    try: return api(u).get('metas',[])
    except Exception: return []
out={'movie':{},'series':{}}
for media,f,s in items:
    my=None; mc=media
    m=re.search(r'\((\d{4})\)\s*$',media)
    if m: my=int(m.group(1)); mc=media[:m.start()].strip()
    order=['movie','series'] if f and not s else (['series','movie'] if s and not f else ['movie','series'])
    hit=None; ht=None
    for t in order:
        for cand in cm(t,mc)[:6]:
            nc=norm(cand.get('name','')); nq=norm(mc)
            if not (nc==nq or (nq and (nq in nc or nc in nq) and len(nq)>5)): continue
            g=re.search(r'(\d{4})',str(cand.get('releaseInfo','')))
            if my and g and abs(int(g.group(1))-my)>1: continue
            hit=cand; ht=t; break
        if hit: break
        time.sleep(.12)
    if hit:
        out[ht][hit['id']]={'id':hit['id'],'type':ht,'name':hit['name'],'poster':hit.get('poster',''),'releaseInfo':str(hit.get('releaseInfo','')),'description':'Hebrew dubbed'}
