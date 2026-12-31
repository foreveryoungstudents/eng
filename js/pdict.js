/* Phrasal Dictionary: одна карточка на экране. Группа открывается с первой карточки, «Далее» ведёт по группе, родственные глаголы открываются ссылкой.
   Данные: data/phrasal-dict.js. Озвучка, проверка произношения и запись: панель «Голос» (js/extras.js, событие fy-voice) */
(function(){
FY.pages=FY.pages||{};
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const D=()=>FY.data['phrasal-dict']||[];
const MODEL={1:['S + V + частица','нет: объекта нет'],2:['V + O + частица · V + частица + O · V + it / them + частица','да; местоимение только внутри'],3:['V + частица + O','нет: объект всегда после частицы'],4:['V + частица + предлог + O','нет: ничего не вставляется'],0:['устойчивая связка (коллокация / идиома)','—']};
const SPK='<svg viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 9h4l5-4v14l-5-4H3zM16 9a4 4 0 010 6M18.5 6a8 8 0 010 12"/></svg>';
let obs=null;
const voice=d=>dispatchEvent(new CustomEvent('fy-voice',{detail:d}));
let listOpen=true;
addEventListener('hashchange',()=>{if(!/^#pdict/.test(location.hash))listOpen=true});
FY.pages.pdict=(m,id)=>{
 if(obs){obs.disconnect();obs=null}
 const all=D(),c=all.find(x=>x.id===id);
 if(!c)return FY.pages.phrasal(m,null);
 const grp=all.filter(x=>x.group===c.group),i=grp.indexOf(c),prev=grp[i-1],next=grp[i+1],T0=MODEL[c.type]||MODEL[0],T=[c.model||T0[0],c.sep||T0[1]];
 const rel=(c.related||[]).map(r=>grp.find(x=>x.id===r)).filter(Boolean).map(r=>'<a href="#pdict-'+esc(r.id)+'">'+esc(r.verb)+'</a>').join(' · ');
 const short=t=>t.split(/[;,(]/)[0].trim();
 const list='<nav class="pd-list" aria-label="Глаголы группы">'+grp.map(x=>'<a href="#pdict-'+esc(x.id)+'"'+(x===c?' class="on" aria-current="true"':'')+'><b>'+esc(x.verb)+'</b><small>'+esc(short(x.translation))+'</small></a>').join('')+'</nav>';
 const bar='<div class="pd-top"><a class="m-btn'+(prev?'':' off')+'" '+(prev?'href="#pdict-'+esc(prev.id)+'"':'aria-disabled="true"')+'>‹ Назад</a><span class="pd-count">'+(i+1)+' / '+grp.length+'</span>'+(next?'<a class="m-btn pd-next" href="#pdict-'+esc(next.id)+'">Далее ›</a>':'<a class="m-btn pd-next" href="#phrasal">К группам</a>')+'<button type="button" class="m-btn" id="pdl" aria-label="Глаголы группы" aria-expanded="'+listOpen+'">≡</button></div>';
 const card='<article class="pd-card" id="pd-'+esc(c.id)+'"><header><div><h3 class="m-say" data-msay="'+esc(c.verb)+'" data-t="verb" tabindex="0" role="button" aria-label="Выбрать для практики: '+esc(c.verb)+'">'+esc(c.verb)+' '+SPK+'</h3><p class="pd-ipa">'+esc(c.ipa)+(c.variants&&c.variants.length?' · также '+esc(c.variants.join(', ')):'')+'</p></div></header>'
 +'<p class="pd-tr">'+esc(c.translation)+'</p><div class="pd-model">'+esc(T[0])+'</div>'
 +'<p class="pd-ex m-say" data-msay="'+esc(c.example)+'" data-t="example" tabindex="0" role="button">'+esc(c.example)+' '+SPK+'</p><p class="pd-extr">'+esc(c.exampleTranslation)+'</p>'
 +(c.exampleSource?'<p class="pd-src">'+esc(c.exampleSource)+'</p>':'')
 +'<dl class="pd-k"><dt>Раздельный</dt><dd>'+esc(T[1])+'</dd><dt>Стиль</dt><dd>'+esc(c.register||'')+'</dd><dt>Частица</dt><dd>'+esc(c.meaningGroup||'идиома')+'</dd>'+(rel?'<dt>Родственные</dt><dd>'+rel+'</dd>':'')+'</dl>'
 +(c.note?'<p class="pd-note">'+esc(c.note)+'</p>':'')
 +'<div class="pd-bar" role="group" aria-label="Практика произношения"><button type="button" class="m-btn" data-a="play">🔊 Слушать</button><button type="button" class="m-btn" data-a="check">🎙 Проверить произношение</button><button type="button" class="m-btn" data-a="rec">● Записать себя</button></div>'
 +'<p class="pd-pick">Практика: <button type="button" data-t="example" class="on">пример</button> <button type="button" data-t="verb">глагол</button></p><p class="pd-fb" aria-live="polite"></p></article>';
 m.innerHTML='<a class="back" href="#phrasal">‹ Фразовые глаголы</a><h2>'+esc(c.group)+'</h2>'+bar+'<div class="pd-wrap'+(listOpen?'':' closed')+'">'+list+card+'</div>';
 let tgt='example';
 const nav=m.querySelector('.pd-list');if(nav)nav.onclick=e=>{if(e.target.closest('a'))listOpen=false};
 m.querySelector('#pdl').onclick=e=>{listOpen=!listOpen;m.querySelector('.pd-wrap').classList.toggle('closed',!listOpen);e.currentTarget.setAttribute('aria-expanded',listOpen)};
 const pick=t=>{tgt=t;voice({target:t==='verb'?c.verb:c.example});m.querySelectorAll('.pd-pick button').forEach(b=>b.classList.toggle('on',b.dataset.t===t))};
 voice({target:c.example});
 m.querySelector('.pd-pick').onclick=e=>{const b=e.target.closest('button[data-t]');if(b)pick(b.dataset.t)};
 m.querySelectorAll('h3[data-t],p[data-t]').forEach(el=>{el.addEventListener('click',()=>{tgt=el.dataset.t;m.querySelectorAll('.pd-pick button').forEach(b=>b.classList.toggle('on',b.dataset.t===tgt))});el.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();el.click()}})});
 const fb=m.querySelector('.pd-fb'),o=document.querySelector('.fx .o');
 m.querySelector('.pd-bar').onclick=e=>{const b=e.target.closest('button[data-a]');if(!b)return;const fx=document.querySelector('.fx');if(fx&&b.dataset.a!=='play')fx.open=true;voice({target:tgt==='verb'?c.verb:c.example,act:b.dataset.a})};
 if(o){obs=new MutationObserver(()=>{fb.textContent=o.textContent});obs.observe(o,{childList:true,characterData:true,subtree:true})}
};
})();
