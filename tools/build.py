#!/usr/bin/env python3
"""python3 tools/build.py — data-src/*.json -> data/*.js, then regenerates sw.js (precache list + version)."""
import json,os,hashlib
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(R+'/data',exist_ok=True)
for f in sorted(os.listdir(R+'/data-src')):
    if f.endswith('.json'):
        n=f[:-5];d=json.load(open(f'{R}/data-src/{f}'))
        open(f'{R}/data/{n}.js','w').write('window.FY=window.FY||{};FY.data=FY.data||{};FY.data['+json.dumps(n)+']='+json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+';')
skip={'sw.js','README.md'};A=['./']
for d,_,fs in os.walk(R):
    if any(x in d for x in ('data-src','tools','.git')):continue
    for f in fs:
        p=os.path.relpath(os.path.join(d,f),R).replace(os.sep,'/')
        if f in skip or f=='.gitkeep':continue
        A.append('./'+p)
A.sort();h=hashlib.md5()
for a in A[1:]:h.update(open(R+'/'+a[2:],'rb').read())
sw=f"""const V='fy-{h.hexdigest()[:10]}';const A={json.dumps(A)};
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(A)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V&&x.startsWith('fy-')).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{{const r=e.request;if(r.method!=='GET')return;e.respondWith(caches.match(r,{{ignoreSearch:true}}).then(h=>h||fetch(r).catch(()=>r.mode==='navigate'?caches.match('./index.html'):Response.error())))}});
"""
open(R+'/sw.js','w').write(sw);print(len(A),'files precached, version',V if (V:='fy-'+h.hexdigest()[:10]) else '')
