import os
os.makedirs('catalog/movie',exist_ok=True)
os.makedirs('catalog/series',exist_ok=True)
def yr(r):
    m=re.search(r'(\d{4})',r['releaseInfo'])
    return int(m.group(1)) if m else 0
for t,cid in [('movie','dubbi-movies'),('series','dubbi-series')]:
    metas=sorted(out[t].values(),key=lambda r:(-yr(r),r['name']))
    json.dump({'metas':metas},open('catalog/%s/%s.json'%(t,cid),'w'),ensure_ascii=False)
    print(t,len(metas))
