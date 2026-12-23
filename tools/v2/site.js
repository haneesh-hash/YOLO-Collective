(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches,fine=matchMedia('(hover:hover) and (pointer:fine)').matches;
const B=document.body;
if(calm)B.classList.remove('pre');else requestAnimationFrame(()=>requestAnimationFrame(()=>{B.classList.add('go');B.classList.remove('pre')}));

/* menu */
const top_=$('#top'),sheet=$('#sheet'),mb=$('#menuBtn');
const menu=o=>{sheet.classList.toggle('open',o);mb.setAttribute('aria-expanded',o);B.style.overflow=o?'hidden':'';if(o)$('#closeBtn').focus();else mb.focus()};
mb.addEventListener('click',()=>menu(true));$('#closeBtn').addEventListener('click',()=>menu(false));
$$('#sheet a').forEach(a=>a.addEventListener('click',()=>{if(sheet.classList.contains('open'))menu(false)}));
addEventListener('keydown',e=>{if(e.key==='Escape'&&sheet.classList.contains('open'))menu(false)});
/* the menu sheet is mobile only: widening the window closes it and unlocks scrolling */
{const wide=matchMedia('(min-width:1000px)');wide.addEventListener&&wide.addEventListener('change',()=>{if(wide.matches&&sheet.classList.contains('open'))menu(false)})}

/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('.rv').forEach(e=>calm?e.classList.add('in'):io.observe(e));

/* rails: arrow buttons */
$$('[data-rail]').forEach(n=>{const r=$('#'+n.dataset.rail);n.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>r.scrollBy({left:(b.dataset.d==='1'?1:-1)*Math.min(r.clientWidth*.8,440),behavior:calm?'auto':'smooth'})))});

/* scroll: header, bottom bar, photo parallax, hero lean */
const mbar=$('#mbar'),pars=$$('[data-par]'),hero=$('.ph .bg');let mx=0,my=0,sx=0,sy=0,raf=0;
const kick=()=>{if(!raf)raf=requestAnimationFrame(frame)};
function frame(){raf=0;const y=scrollY,vh=innerHeight;top_.classList.toggle('solid',y>40);if(mbar)mbar.classList.toggle('on',y>vh*.6);
 if(calm)return;sx+=(mx-sx)*.08;sy+=(my-sy)*.08;
 for(const p of pars){const r=p.parentElement.getBoundingClientRect();if(r.bottom<0||r.top>vh)continue;
  const k=p===hero?Math.min(y,vh)*.32:(r.top+r.height/2-vh/2)*-.1;p.style.transform=`translate3d(${p===hero?(-sx*14).toFixed(2):0}px,${(k-(p===hero?sy*10:0)).toFixed(1)}px,0)`}
 if(Math.abs(mx-sx)>.002||Math.abs(my-sy)>.002)kick()}
addEventListener('scroll',kick,{passive:true});addEventListener('resize',kick);kick();
if(fine&&!calm&&hero)addEventListener('pointermove',e=>{if(scrollY>innerHeight)return;mx=e.clientX/innerWidth*2-1;my=e.clientY/innerHeight*2-1;kick()},{passive:true});

/* booking bars: Stayflexi for Outdoors and Social, WhatsApp for Homes */
const D=s=>new Date(s+'T00:00:00'),iso=d=>`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`,add=(d,n)=>{const x=new Date(d);x.setDate(x.getDate()+n);return x};
const closed=d=>{const m=d.getMonth(),day=d.getDate();return(m===0&&day>=15)||m===1};
$$('form.bk').forEach(f=>{const w=f.querySelector('select'),ci=f.querySelector('[name=ci]'),co=f.querySelector('[name=co]'),go=f.querySelector('.btn'),msg=f.nextElementSibling,nn=f.querySelector('em'),fixed=f.dataset.hotel;
 const now=new Date();let d0=add(now,7);while(d0.getDay()!==5)d0=add(d0,1);ci.min=iso(now);ci.value=iso(d0);co.value=iso(add(d0,2));
 const upd=()=>{const h=w?w.value:fixed;co.min=ci.value?iso(add(D(ci.value),1)):iso(now);let err='';const t0=D(iso(now));
  if(!ci.value||!co.value)err='Choose your check in and check out dates.';
  else if(D(ci.value)<t0)err='Check in can’t be in the past.';
  else if(D(co.value)<=D(ci.value))err='Check out must be after check in.';
  else if((D(co.value)-D(ci.value))/864e5>30)err='For stays longer than 30 nights, message us on WhatsApp.';
  else if(h==='28012'){for(let d=D(ci.value);d<D(co.value);d=add(d,1))if(closed(d)){err='The domes close from mid-January to the end of February. Try other dates, or stay at YOLO Social.';break}}
  if(msg&&msg.classList.contains('msg'))msg.textContent=err;go.setAttribute('aria-disabled',!!err);
  const n=ci.value&&co.value?Math.round((D(co.value)-D(ci.value))/864e5):0;if(nn)nn.textContent=n>0?`${n} night${n>1?'s':''}`:'';
  if(h==='homes'){go.textContent='Ask on WhatsApp';go.href=`https://wa.me/919816152788?text=${encodeURIComponent(`Hi YOLO, I'd like to stay at YOLO Homes from ${ci.value} to ${co.value}.`)}`}
  else{go.textContent='See rooms and prices';go.href=`https://bookingengine.stayflexi.com/?hotel_id=${h}&checkin=${ci.value}&checkout=${co.value}`}};
 [w,ci,co].forEach(x=>x&&x.addEventListener('change',upd));ci.addEventListener('change',()=>{if(co.value&&D(co.value)<=D(ci.value))co.value=iso(add(D(ci.value),2));upd()});upd();
 /* a disabled button must not open the booking engine from the keyboard either; log dates guests wanted during the closure */
 go.addEventListener('click',e=>{if(go.getAttribute('aria-disabled')==='true')e.preventDefault()});
 const seen=new Set();[w,ci,co].forEach(x=>x&&x.addEventListener('change',()=>{if(window.yoloTrack&&msg&&/close/.test(msg.textContent)&&!seen.has(ci.value)){seen.add(ci.value);yoloTrack('dates_unavailable',{stay:'Outdoors Jispa',checkin:ci.value,checkout:co.value})}}))});

/* filter lists (experiences, journal) */
$$('[data-filter]').forEach(bar=>{const list=$('#'+bar.dataset.filter),items=[...list.children],cnt=$('#'+bar.dataset.count),ms=bar.querySelector('select');let cat='all';
 const M=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
 const runs=(s,m)=>!s||/year|evening/i.test(s)||s.split('&').some(p=>{const[a,b]=p.split(/[–-]/).map(x=>M.indexOf(x.trim().slice(0,3)));if(a<0||b<0)return true;return a<=b?m>=a&&m<=b:m>=a||m<=b});
 /* when a type and month leave nothing, say so and offer a way back instead of a blank list */
 const emp=document.createElement('div');emp.className='emp';emp.hidden=true;emp.innerHTML=`<p>No ${bar.dataset.many} match that.</p><button type="button">Show all ${bar.dataset.many}</button>`;list.after(emp);
 const apply=()=>{let n=0;const m=ms?+ms.value:-1;items.forEach(i=>{const ok=(cat==='all'||i.dataset.cat===cat)&&(m<0||runs(i.dataset.season,m));i.hidden=!ok;if(ok)n++});if(cnt)cnt.textContent=`${n} ${n===1?bar.dataset.one:bar.dataset.many}`;emp.hidden=n>0};
 const pick=b=>{cat=b.dataset.c;bar.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));b.scrollIntoView({block:'nearest',inline:'nearest',behavior:'smooth'})};
 bar.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{pick(b);apply()}));
 emp.querySelector('button').addEventListener('click',()=>{if(ms)ms.value='-1';pick(bar.querySelector('button'));apply()});
 if(ms)ms.addEventListener('change',apply);apply()});

/* forms: contact and job applications go to the same Notion endpoint as before */
$$('form.form').forEach(cf=>cf.addEventListener('submit',async e=>{e.preventDefault();const m=cf.querySelector('.msg'),ep=cf.dataset.endpoint,b=cf.querySelector('button[type=submit]');
 if(b.getAttribute('aria-disabled')==='true')return;
 const ph=cf.querySelector('input[name=phone]');
 if(ph){const v=ph.value.trim(),dg=v.replace(/\D/g,'');if(!/^[+\d\s()-]+$/.test(v)||dg.length<10||dg.length>15){m.textContent='Please enter a valid phone number with at least 10 digits, for example 98161 52788.';ph.setAttribute('aria-invalid','true');ph.focus();return}ph.removeAttribute('aria-invalid')}
 if(!ep){m.textContent='Sample only: nothing was sent.';return}
 const d=Object.fromEntries(new FormData(cf));b.setAttribute('aria-disabled','true');m.textContent='Sending…';
 try{const r=await fetch(ep,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:(d.name||'').trim(),phone:(d.phone||'').trim(),message:(d.message||'').trim(),website:d.website||''})});if(!r.ok)throw new Error('Server error');
  m.textContent=cf.dataset.ok||'Thank you. We will be in touch soon.';cf.reset();if(window.yoloTrack)window.yoloTrack(cf.dataset.event||'contact_form_submit',{form_id:cf.id})}
 catch(err){console.error(err);m.textContent='Something went wrong. Please try again, or message us on WhatsApp.'}finally{b.removeAttribute('aria-disabled')}}));

/* job cards fill in the application message */
$$('[data-job]').forEach(a=>a.addEventListener('click',()=>{const t=$('#applyForm textarea');if(t)t.value=`Applying for: ${a.dataset.job}\n\n`}));

/* journal: open a story in a reader without leaving the page */
const PJ=$('#posts');if(PJ){const P=JSON.parse(PJ.textContent),esc=s=>String(s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));let rd=null,back=null;
 const shut=()=>{if(!rd)return;rd.parentNode.removeChild(rd);rd=null;B.style.overflow='';if(location.hash.startsWith('#story-'))history.pushState({},'',location.pathname);if(back)back.focus()};
 const show=id=>{const p=P.find(x=>String(x.id)===String(id));if(!p)return;shut();back=document.activeElement;
  rd=document.createElement('div');rd.className='reader';rd.setAttribute('role','dialog');rd.setAttribute('aria-modal','true');rd.setAttribute('aria-label',p.title);
  rd.innerHTML=`<button class="rx" aria-label="Close story">×</button><article><div class="rim"><img src="${esc(p.img)}" alt="${esc(p.alt)}"></div><div class="rbd"><p class="eyebrow">${esc(p.category)}</p><h1>${esc(p.title)}</h1><p class="rm">${esc(p.date)} · ${esc(p.readTime)}</p>${(p.body||[]).map(x=>`<p>${esc(x)}</p>`).join('')}<div class="acts"><a class="btn" href="index.html#book">Book a stay</a><a class="btn ghost" href="https://wa.me/919816152788" target="_blank" rel="noopener">Ask us on WhatsApp</a></div></div></article>`;
  B.appendChild(rd);B.style.overflow='hidden';rd.querySelector('.rx').addEventListener('click',shut);rd.querySelector('.rx').focus();
  /* stories open in place, so report them to GA4 as their own page views */
  if(window.gtag)gtag('event','page_view',{page_title:p.title,page_location:location.origin+location.pathname+'?story='+p.id});if(window.yoloTrack)yoloTrack('blog_story_open',{story_id:String(p.id),story_title:p.title})};
 $$('#bl a[data-id]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();history.pushState({},'',`#story-${a.dataset.id}`);show(a.dataset.id)}));
 addEventListener('keydown',e=>{if(e.key==='Escape')shut()});addEventListener('popstate',()=>{const m=location.hash.match(/^#story-(.+)/);m?show(m[1]):shut()});
 const m0=location.hash.match(/^#story-(.+)/);if(m0)show(m0[1])}
})();

/* photo viewer for galleries: tap to open, arrows or swipe to move, Esc or × to close */
(function(){var gs=document.querySelectorAll('[data-gal]');if(!gs.length)return;
var lb=document.createElement('div');lb.className='lb';lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');lb.setAttribute('aria-label','Photo viewer');
lb.innerHTML='<p></p><button type="button" class="lx" aria-label="Close">\u00d7</button><button type="button" class="lp" aria-label="Previous photo">\u2039</button><button type="button" class="ln2" aria-label="Next photo">\u203a</button>';
document.body.appendChild(lb);var im=document.createElement('img'),cap=lb.querySelector('p'),list=[],i=0,back=null;
function show(n){i=(n+list.length)%list.length;if(!im.parentNode)lb.insertBefore(im,cap);var f=list[i],s=f.querySelector('img');im.src=s.currentSrc||s.src;im.alt=s.alt;cap.textContent=f.querySelector('figcaption').textContent}
function open(g,n,t){list=[].slice.call(g.querySelectorAll('figure'));back=t||document.activeElement;show(n);lb.classList.add('open');document.documentElement.style.overflow='hidden';lb.querySelector('.lx').focus()}
function close(){lb.classList.remove('open');document.documentElement.style.overflow='';back&&back.focus&&back.focus({preventScroll:true})}
gs.forEach(function(g){g.querySelectorAll('.gz').forEach(function(b,n){b.addEventListener('click',function(){open(g,n,b)})})});
lb.querySelector('.lx').addEventListener('click',close);lb.querySelector('.lp').addEventListener('click',function(){show(i-1)});lb.querySelector('.ln2').addEventListener('click',function(){show(i+1)});
lb.addEventListener('click',function(e){if(e.target===lb)close()});
document.addEventListener('keydown',function(e){if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1)});
var x0=null;lb.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});lb.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)>50)show(i+(dx<0?1:-1))});
})();

/* room photo galleries: the card photo opens every photo of that dome; #photos-<dome> in the link opens it straight away (for WhatsApp) */
(function(){var bs=[].slice.call(document.querySelectorAll('[data-rg]'));if(!bs.length)return;
var WA='https://wa.me/919816152788?text=';
var sh=document.createElement('div');sh.className='rg';sh.setAttribute('role','dialog');sh.setAttribute('aria-modal','true');sh.setAttribute('aria-labelledby','rg-t');
sh.innerHTML='<div class="rg-h"><div><h2 id="rg-t"></h2><span></span></div><button type="button" class="rg-s">Share</button><button type="button" class="rg-x" aria-label="Close photos">×</button></div><div class="rg-g"></div><div class="rg-f"><span class="rp"></span><span class="acts2"><a class="btn ghost" target="_blank" rel="noopener">WhatsApp us</a><a class="btn">Check dates</a></span></div>';
document.body.appendChild(sh);
var lb=document.createElement('div');lb.className='lb rgv';lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');lb.setAttribute('aria-label','Photo viewer');
lb.innerHTML='<p></p><button type="button" class="lx" aria-label="Close">×</button><button type="button" class="lp" aria-label="Previous photo">‹</button><button type="button" class="ln2" aria-label="Next photo">›</button>';
document.body.appendChild(lb);
var g=sh.querySelector('.rg-g'),t=sh.querySelector('h2'),ct=sh.querySelector('.rg-h span'),rp=sh.querySelector('.rp'),wa=sh.querySelector('.btn.ghost'),bk=sh.querySelector('.rg-f .btn:not(.ghost)'),sb=sh.querySelector('.rg-s');
var im=document.createElement('img'),cap=lb.querySelector('p'),cur=null,i=0,back=null,pushed=false;
function src(n,s){return cur.dataset.base+cur.dataset.rg+'/'+(n<9?'0':'')+(n+1)+(s?'-s':'')+'.webp'}
function fill(b){cur=b;var c=+b.dataset.rc,h='';t.textContent=b.dataset.rt;ct.textContent=c+' photos';
 for(var n=0;n<c;n++)h+='<button type="button" aria-label="Open photo '+(n+1)+' of '+c+'"><img src="'+src(n,n>0)+'" alt="'+b.dataset.rt.replace(/"/g,'&quot;')+', photo '+(n+1)+' of '+c+'" loading="'+(n<5?'eager':'lazy')+'" decoding="async"></button>';
 g.innerHTML='<div class="rg-in">'+h+'</div>';g.scrollTop=0;
 rp.innerHTML=b.dataset.rp?'From <b>₹'+b.dataset.rp+'</b><small>a night + taxes</small>':'<b>'+b.dataset.rt+'</b>';
 wa.href=WA+encodeURIComponent('Hi YOLO, I saw the '+b.dataset.rt+(b.dataset.pl?' ('+b.dataset.pl+')':'')+' photos. Is it free on my dates?');bk.href=b.dataset.bk||'#book';
 [].forEach.call(g.querySelectorAll('button'),function(x,n){x.addEventListener('click',function(){view(n)})})}
function open(b,push){back=document.activeElement;fill(b);if(!push){sh.style.transition='none';sh.offsetWidth}sh.classList.add('open');if(!push){sh.offsetWidth;sh.style.transition=''}document.documentElement.style.overflow='hidden';
 var hs='#photos-'+b.dataset.rg;if(location.hash!==hs){if(push){history.pushState({rg:1},'',hs);pushed=true}else history.replaceState(null,'',hs)}
 sh.querySelector('.rg-x').focus({preventScroll:true});window.yoloTrack&&yoloTrack('room_gallery_open',{room:b.dataset.rg})}
function hide(){vclose();sh.classList.remove('open');document.documentElement.style.overflow='';back&&back.focus&&back.focus({preventScroll:true})}
function close(){if(pushed){pushed=false;history.back();}else{history.replaceState(null,'',location.pathname+location.search);hide()}}
window.addEventListener('popstate',function(){if(sh.classList.contains('open')&&!/^#photos-/.test(location.hash)){pushed=false;hide()}});
function show(n){var c=+cur.dataset.rc;i=(n+c)%c;if(!im.parentNode)lb.insertBefore(im,cap);im.src=src(i);im.alt=cur.dataset.rt+', photo '+(i+1)+' of '+c;cap.textContent=(i+1)+' / '+c;
 var nx=new Image();nx.src=src((i+1)%c)}
function view(n){show(n);lb.classList.add('open');lb.querySelector('.lx').focus({preventScroll:true})}
function vclose(){lb.classList.remove('open')}
bs.forEach(function(b){b.addEventListener('click',function(){open(b,true)})});
sh.querySelector('.rg-x').addEventListener('click',close);
bk.addEventListener('click',function(){pushed=false;history.replaceState(null,'',location.pathname+location.search);hide()});
sb.addEventListener('click',function(){var u=location.origin+location.pathname+'#photos-'+cur.dataset.rg,tt=cur.dataset.rt+' at '+(cur.dataset.pl||'YOLO Outdoors, Jispa');
 if(navigator.share){navigator.share({title:tt,url:u}).catch(function(){})}else if(navigator.clipboard){navigator.clipboard.writeText(u).then(function(){sb.textContent='Link copied';setTimeout(function(){sb.textContent='Share'},2000)})}});
lb.querySelector('.lx').addEventListener('click',vclose);lb.querySelector('.lp').addEventListener('click',function(){show(i-1)});lb.querySelector('.ln2').addEventListener('click',function(){show(i+1)});
lb.addEventListener('click',function(e){if(e.target===lb)vclose()});
document.addEventListener('keydown',function(e){if(lb.classList.contains('open')){if(e.key==='Escape')vclose();if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1);return}
 if(sh.classList.contains('open')&&e.key==='Escape')close()});
var x0=null;lb.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});lb.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)>50)show(i+(dx<0?1:-1))});
function fromHash(){var m=/^#photos-([a-z]+)$/.exec(location.hash);if(!m)return;var b=bs.filter(function(x){return x.dataset.rg===m[1]})[0];if(b&&!sh.classList.contains('open'))open(b,false)}
fromHash();window.addEventListener('hashchange',fromHash);
})();
