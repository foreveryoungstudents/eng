#!/usr/bin/env python3
"""ONE-TIME conversion: data-src/legacy/lessons.json -> data-src/basic.json (semantic organisation, no levels).
basic.json is then edited by hand / by batches; do NOT re-run unless you want to reset it."""
import json,re,collections,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ls=json.load(open(R+'/data-src/legacy/lessons.json',encoding='utf-8'))
STYLE=re.compile(r'formal|informal|colloq|формаль|разговор|неформаль',re.I)
FORMAL=re.compile(r'^(Формальн|Строг|Книжн)');INFORMAL=re.compile(r'^(Неформальн|Разговорн)')
def clean_ex(r):
    s,a,t=r[0],r[1],r[2];note=''
    m=re.search(r'\s*\(([^()]*)\)\s*$',s)
    if m and '___' in s[:m.start()]:
        inner=m.group(1).strip(' «»"“”');s=s[:m.start()].rstrip()
        note='' if STYLE.search(inner) else inner
    t=re.sub(r'\s*\([^()]*:[^()]*\)\s*$','',t).strip()
    return {'s':s,'a':a,'tr':t,'note':note}
PILOT={ # lesson 06 — hand-written reasons and nuanced translations (the standard for the remaining lessons)
('06-they-them-their-theirs','Единственное число: their («кто-то, каждый»)'):('Их (their) здесь относится к одному человеку — «каждый», «кто-то». Пол неизвестен или неважен, поэтому вместо his/her английский берёт their.',['Каждый сделал всё, что мог (свой максимум — без указания, мужчина это или женщина).','Кто-то оставил здесь свой зонт (чей именно — неизвестно).','У каждого студента свой стол — по одному на человека.']),
('06-they-them-their-theirs','Единственное число: them («кто-то, каждый»)'):('Them заменяет «ему / ей», когда человек один и его пол неизвестен: someone, somebody, a customer.',['Если кто-нибудь позвонит, передайте ему (или ей — пол неизвестен), что я скоро вернусь.','Кто-то стоит у двери. Впустите этого человека, пожалуйста.','Если позвонит клиент, попросите его (или её) подождать.']),
('06-they-them-their-theirs','Единственное число: they («кто-то, каждый»)'):('They — подлежащее при одном неизвестном человеке; глагол остаётся во множественном числе (are, didn’t).',['Кто-то звонил, но имени не оставил (кто это был — неизвестно).','Если кто-нибудь опоздает, ему (или ей) придётся ждать на улице.','Каждый считает, что прав именно он сам.']),
('06-they-them-their-theirs','Единственное число: themselves («кто-то, каждый»)'):('Themselves возвращает действие к одному человеку неизвестного пола: «сам», «себя».',['Каждый студент должен сделать работу сам, без помощи.','Никто не справится с этим в одиночку.','Кто-нибудь не навредил себе, поднимая тяжести?']),
('06-they-them-their-theirs','Неформальный: than + them'):('В разговорной речи после than ставят them: «чем они». Строгая грамматика требует they are, но живая речь выбирает them.',['Том выше, чем они.','Анна работает усерднее, чем они.','Мой брат старше, чем они.']),
('06-they-them-their-theirs','Формальный: than they are'):('Формальный, книжный вариант: после than идёт полное придаточное they are / they do. В русском ему соответствует «нежели».',['Том выше, нежели они.','Анна работает усерднее, нежели они.','Мой брат старше, нежели они.']),
('06-they-them-their-theirs','Неформальный: as … as + them'):('В разговорной речи после as … as ставят them.',['Анна устала так же, как они.','Том занят так же, как они.','Анна такого же роста, как они.']),
('06-they-them-their-theirs','Формальный: as … as they are'):('Формально после as … as идёт полное сказуемое: they are. Звучит строже и суше.',['Анна устала в той же мере, что и они.','Том занят в той же мере, что и они.','Анна одного с ними роста.']),
('06-they-them-their-theirs','Неформальный: it was them who'):('В живой речи после it was ставят them: так говорят чаще всего. Строгие грамматики требуют they.',['Это они разбили вазу.','Это они выиграли игру.','Это они сказали Анне.']),
('06-they-them-their-theirs','Формальный: it was they who'):('Формальный, подчёркнуто правильный вариант: после it was идёт подлежащее they. Звучит книжно и с усилением — «именно они».',['Вазу разбили именно они.','Игру выиграли именно они.','Анне сказали именно они.']),
('06-they-them-their-theirs','Формальный: their + герундий'):('Формально перед герундием ставят притяжательное their: возражают против «их действия».',['Вы не возражаете против того, что они откроют окно?','Вы не возражаете против их присоединения к нам?','Не будете ли вы возражать, если они подождут здесь?']),
('06-they-them-their-theirs','Неформальный: them + герундий'):('В разговорной речи перед герундием ставят them. Звучит проще и естественнее.',['Вы не возражаете, если они откроют окно?','Вы не против, если они присоединятся к нам?','Вы не против, если они подождут здесь?'])}
out={};pil=0
for k,v in ls.items():
    secs=[];cur=None
    for c in v['c']:
        title=c[1];items=[clean_ex(r) for r in c[2]]
        why=''
        if (k,title) in PILOT:
            why,tr=PILOT[(k,title)]
            for e,t in zip(items,tr): e['tr']=t
            pil+=1
        word=collections.Counter(e['a'].split('|')[0] for e in items).most_common(1)[0][0]
        h=c[3] if len(c)>3 and c[3] else None
        if h is None: h=cur if cur else None
        cur=h
        secs.append([h,{'t':title,'w':word,'why':why,'ex':items}])
    # headings for constructions without a section label: group by the correct word
    sections=[];idx={}
    for h,it in secs:
        h=h or it['w']
        if h not in idx: idx[h]=len(sections);sections.append({'h':h,'items':[]})
        sections[idx[h]]['items'].append(it)
    for s in sections:  # formal variant goes first
        a=s['items']
        for i in range(len(a)-1):
            if INFORMAL.match(a[i]['t']) and FORMAL.match(a[i+1]['t']): a[i],a[i+1]=a[i+1],a[i]
    out[k]={'n':v['n'],'g':v['g'],'f':v['f'],'ipa':v.get('ipa',{}),'sections':sections}
json.dump(out,open(R+'/data-src/basic.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(out),'cards;',sum(len(s['items']) for v in out.values() for s in v['sections']),'constructions;',sum(len(i['ex']) for v in out.values() for s in v['sections'] for i in s['items']),'sentences; pilot constructions:',pil)
print('notes extracted:',sum(1 for v in out.values() for s in v['sections'] for i in s['items'] for e in i['ex'] if e['note']))
E_=out['06-they-them-their-theirs']['sections'];print([ (s['h'],len(s['items'])) for s in E_][:8])
