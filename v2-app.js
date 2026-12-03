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
