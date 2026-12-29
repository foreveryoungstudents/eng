#!/usr/bin/env python3
"""python3 tools/merge_edits.py grammar-edits.json — вливает правки из редактора (✎ Сохранить копию правок) в общую базу:
data-src/grammar.json обновляется (старая копия -> grammar.backup.json рядом с папкой проекта), затем запускается build.py (data/*.js + sw.js).
После публикации на сервер: в приложении «✎ Редактировать» -> «Сбросить мои правки на этом устройстве»."""
import json,os,subprocess,sys,shutil
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));G=R+'/data-src/grammar.json'
if len(sys.argv)<2:sys.exit(__doc__)
e=json.load(open(sys.argv[1],encoding='utf8'))
if not isinstance(e.get('over'),dict) or not isinstance(e.get('extra'),list):sys.exit('Это не файл правок грамматики.')
d=json.load(open(G,encoding='utf8'));shutil.copy(G,os.path.join(os.path.dirname(R),'grammar.backup.json'))
for k,v in e['over'].items():
    if 0<=int(k)<len(d):d[int(k)]=v
d+=[{a:b for a,b in c.items() if a!='custom'} for c in e['extra']]
open(G,'w',encoding='utf8').write(json.dumps(d,ensure_ascii=False))
print('глав в базе:',len(d),'(исправлено',len(e['over']),', добавлено',len(e['extra']),')')
subprocess.check_call([sys.executable,R+'/tools/build.py'])
