/* app-style mobile layer: stay picker sheet and hide-on-scroll header */
(function(){
  var mq=matchMedia('(max-width:999px)');
  var sheet=document.getElementById('ssheet'),btn=document.getElementById('staysBtn'),panel=sheet&&sheet.querySelector('.panel'),last=null;
  /* lock the page behind the sheet; overflow:hidden alone does not stop iOS Safari from scrolling it */
  var sy=0,bs=document.body.style;
  function lock(){sy=scrollY;document.documentElement.style.overflow='hidden';bs.position='fixed';bs.top=-sy+'px';bs.left='0';bs.right='0'}
  function unlock(){document.documentElement.style.overflow='';bs.position=bs.top=bs.left=bs.right='';scrollTo({top:sy,behavior:'instant'})}
  function open(){if(!sheet)return;last=document.activeElement;sheet.classList.add('open');sheet.setAttribute('aria-hidden','false');btn&&btn.setAttribute('aria-expanded','true');lock();var f=sheet.querySelector('a');f&&f.focus({preventScroll:true})}
  function close(){if(!sheet||!sheet.classList.contains('open'))return;sheet.classList.remove('open');sheet.setAttribute('aria-hidden','true');btn&&btn.setAttribute('aria-expanded','false');unlock();if(panel)panel.style.transform='';last&&last.focus&&last.focus({preventScroll:true})}
  if(btn)btn.addEventListener('click',open);
  /* Back from a stay page restores this page from the back/forward cache with the sheet still open and the page locked */
  addEventListener('pageshow',function(e){if(e.persisted)close()});
  if(sheet)sheet.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(a&&!/^#/.test(a.getAttribute('href')))close()});
  /* hide the tab bar while the on-screen keyboard is up, so it does not ride up and cover the field being typed in */
  var kbT=/^(text|email|tel|number|search|url|password|date|datetime-local|month|time|week)$/;
  function isField(el){return el&&(el.tagName==='TEXTAREA'||el.tagName==='SELECT'||el.isContentEditable||(el.tagName==='INPUT'&&kbT.test(el.type||'text')))}
  document.addEventListener('focusin',function(e){if(mq.matches&&isField(e.target))document.documentElement.classList.add('kb')});
  document.addEventListener('focusout',function(){setTimeout(function(){if(!isField(document.activeElement))document.documentElement.classList.remove('kb')},120)});
  /* widening past the mobile layout hides the sheet, so close it and unlock scrolling */
  mq.addEventListener&&mq.addEventListener('change',function(){if(!mq.matches)close()});
  if(sheet){
    sheet.querySelector('.scrim').addEventListener('click',close);
    document.addEventListener('keydown',function(e){
      if(e.key==='Escape')close();
      /* keep Tab inside the open sheet */
      else if(e.key==='Tab'&&sheet.classList.contains('open')){var f=sheet.querySelectorAll('a[href]'),a=f[0],z=f[f.length-1];
        if(!sheet.contains(document.activeElement)){e.preventDefault();a.focus()}
        else if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}
        else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}
    });
    /* drag the sheet down to close it */
    var y0=null,dy=0;
    panel.addEventListener('touchstart',function(e){if(panel.scrollTop>0)return;y0=e.touches[0].clientY;dy=0;panel.style.transition='none'},{passive:true});
    panel.addEventListener('touchmove',function(e){if(y0===null)return;dy=Math.max(0,e.touches[0].clientY-y0);panel.style.transform='translateY('+dy+'px)'},{passive:true});
    panel.addEventListener('touchend',function(){if(y0===null)return;panel.style.transition='';y0=null;if(dy>90)close();else panel.style.transform=''});
  }
  /* header slides away when scrolling down, comes back when scrolling up */
  var top=document.getElementById('top'),py=scrollY,tick=0;
  function onScroll(){tick=0;var y=scrollY;if(!top||bs.position==='fixed')return;  /* ignore the jump while the sheet locks the page */
    
    var menuOpen=document.querySelector('.sheet.open,.ssheet.open');
    if(!mq.matches||menuOpen||y<120||y<py-6)top.classList.remove('away');
    else if(y>py+6)top.classList.add('away');
    if(Math.abs(y-py)>6)py=y}
  addEventListener('scroll',function(){if(!tick){tick=1;requestAnimationFrame(onScroll)}},{passive:true});
  /* in-page links (e.g. Book → #book) should not land under the header */
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#"]');if(a&&top)top.classList.remove('away')});
})();

/* experience pages: enquiry sheet (posts to the same Notion endpoint as the contact form), shareable card, WhatsApp tracking */
(function(){
  var bk=document.getElementById('xbook'),sh=document.getElementById('xshare');if(!bk||!sh)return;
  var T=bk.dataset.title,U=bk.dataset.url,P=bk.dataset.price||'',EP=bk.dataset.endpoint||'',last;
  function trk(n,p){try{window.yoloTrack&&window.yoloTrack(n,p||{})}catch(e){}}
  function open(el){last=document.activeElement;el.hidden=false;document.documentElement.style.overflow='hidden';requestAnimationFrame(function(){el.classList.add('on')});var f=el.querySelector('input:not(.hp input),button.btn');f&&f.focus({preventScroll:true})}
  function close(el){el.classList.remove('on');setTimeout(function(){el.hidden=true},200);document.documentElement.style.overflow='';last&&last.focus&&last.focus({preventScroll:true})}
  document.querySelectorAll('[data-xbook]').forEach(function(b){b.addEventListener('click',function(){trk('experience_book_open',{link_text:T});open(bk)})});
  document.querySelectorAll('[data-xshare]').forEach(function(b){b.addEventListener('click',function(){open(sh)})});
  [bk,sh].forEach(function(el){el.addEventListener('click',function(e){if(e.target===el||e.target.closest('[data-xclose]'))close(el)})});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){[bk,sh].forEach(function(el){if(!el.hidden)close(el)})}});
  /* share card */
  var txt=T+' with YOLO'+(P?' ('+P+')':'')+'. Have a look:',wa=sh.querySelector('[data-xsw]'),cm=sh.querySelector('[data-xcm]'),nb=sh.querySelector('[data-xnative]');
  wa.href='https://wa.me/?text='+encodeURIComponent(txt+' '+U);
  wa.addEventListener('click',function(){trk('experience_share',{cta_location:'whatsapp',link_url:U})});
  if(!navigator.share)nb.hidden=true;
  nb.addEventListener('click',function(){navigator.share({title:T,text:txt,url:U}).then(function(){trk('experience_share',{cta_location:'native',link_url:U})}).catch(function(){})});
  sh.querySelector('[data-xcopy]').addEventListener('click',function(){
    function ok(){cm.textContent='Link copied';trk('experience_share',{cta_location:'copy',link_url:U})}
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(U).then(ok,function(){cm.textContent=U});else cm.textContent=U});
  /* enquiry form */
  var f=bk.querySelector('.xform'),m=bk.querySelector('.xmsg'),ok=bk.querySelector('.xok');
  f.addEventListener('submit',function(e){e.preventDefault();var b=f.querySelector('button[type=submit]');if(b.getAttribute('aria-disabled')==='true')return;
    var d=Object.fromEntries(new FormData(f)),name=(d.name||'').trim(),phone=(d.phone||'').trim();
    if(!name||(phone.match(/\d/g)||[]).length<6){m.textContent='Please add your name and a phone number we can reach.';return}
    if(!EP){m.textContent='Sample only: nothing was sent.';return}
    var msg='Trip enquiry: '+T+'\nPage: '+U+'\nPrice shown: '+(P||'-')+'\nTravel dates: '+((d.dates||'').trim()||'not given')+'\nGuests: '+((d.guests||'').trim()||'not given')+'\nNotes: '+((d.notes||'').trim()||'-');
    b.setAttribute('aria-disabled','true');m.textContent='Sending…';
    fetch(EP,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:name,phone:phone,message:msg,website:d.website||''})})
     .then(function(r){if(!r.ok)throw new Error('Server error');f.hidden=true;ok.hidden=false;trk('generate_lead',{form_id:'experience_enquiry',link_text:T})})
     .catch(function(){m.textContent='Something went wrong. Please try again, or message us on WhatsApp.'})
     .then(function(){b.removeAttribute('aria-disabled')})});
})();
