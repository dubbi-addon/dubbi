    q={'action':'query','prop':'revisions|categories','rvprop':'content','rvslots':'main','cllimit':'500','format':'json','formatversion':'2','titles':'|'.join(mem[i:i+50])}
    d=api(B+'?'+urllib.parse.urlencode(q))
    for pg in d['query']['pages']:
        cs={c['title'] for c in pg.get('categories',[])}
        f='Category:Hebrew-language film dubs' in cs
        s='Category:Hebrew-language TV show dubs' in cs or 'Category:Hebrew-language TV special dubs' in cs
        rv=pg.get('revisions') or []
        if not(f or s) or not rv: continue
        c=rv[0].get('slots',{}).get('main',{}).get('content','')
        m=re.search(r'\|\s*media\s*=\s*(.+)',c)
        if m: items.append((m.group(1).strip().strip('"'),f,s))
    time.sleep(.25)
