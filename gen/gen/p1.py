import json,re,time,urllib.request,urllib.parse
UA={'User-Agent':'dubbi-catalog-builder/1.0'}
def api(u):
    r=urllib.request.Request(u,headers=UA)
    return json.load(urllib.request.urlopen(r,timeout=30))
B='https://dubdb.fandom.com/api.php'
mem=[];cont={}
while True:
    p={'action':'query','list':'categorymembers','cmtitle':'Category:Hebrew-language_dubs','cmlimit':'500','cmtype':'page','format':'json'}
    p.update(cont)
    d=api(B+'?'+urllib.parse.urlencode(p))
    mem+=[x['title'] for x in d['query']['categorymembers'] if x['ns']==0]
    if 'continue' in d: cont=d['continue']; time.sleep(.3)
    else: break
items=[]
for i in range(0,len(mem),50):
