# ---------------- production homepage from the approved hospitality template ----------------
DOMEFIX='''<style>/* heading in the closing call-to-action: keep the gradient clipped to the letters */
.cta h2 .gt{-webkit-background-clip:text;background-clip:text}
/* dome carousel: fit heading, photo and caption inside one screen at any height */
.hs .pin{padding:76px 0 24px;gap:clamp(16px,3svh,40px)}
.dc .im{aspect-ratio:auto;height:min(calc(min(72vw,380px)*1.25),max(170px,calc(100svh - 500px)))}
@media(max-width:999px){.hs .pin{padding:72px 0 calc(80px + env(safe-area-inset-bottom))}.dc .im{height:min(calc(min(72vw,380px)*1.25),max(150px,calc(100svh - 560px - env(safe-area-inset-bottom))))}}
@media(max-width:999px) and (max-height:760px){.hs .hd2 .lede{display:none}.dc .im{height:max(150px,calc(100svh - 470px - env(safe-area-inset-bottom)))}}
/* phone on its side: photo beside the caption so the whole card fits the short screen */
@media(max-width:999px) and (max-height:500px){.hs .pin{padding:58px 0 calc(54px + env(safe-area-inset-bottom));gap:12px}.hs .hd2 .tl{display:none}.hs h2{font-size:28px}.dc{flex-basis:min(62vw,460px);display:grid;grid-template-columns:auto minmax(0,1fr);gap:16px;align-items:end}.dc .im{height:calc(100svh - 190px - env(safe-area-inset-bottom));width:auto;aspect-ratio:4/5}.dc b{margin-top:0}}
</style>'''
if PROD:
    h=open(S+'/src/hp/t7.html').read()
    fonts=f"@font-face{{font-family:Inter;font-weight:300 800;font-display:swap;src:url({FONTREL}/inter-400-latin.woff2) format('woff2')}}@font-face{{font-family:Outfit;font-weight:100 900;font-display:swap;src:url({FONTREL}/outfit-300-latin.woff2) format('woff2')}}"+FBFACES
    imgs={k:f'{IMGREL}/home_{k}.jpg' for k in ['hero','outdoors','social','homes','night']}
    for k in ['d_couples','d_vista','d_loft','d_family','d_cottage']:srcset(k);imgs[k]=f'{IMGREL}/{k}.webp'+vq(k)
    srcset('j_loft');imgs['d_loft']=f'{IMGREL}/j_loft.webp'+vq('j_loft')
    HIMG={'outdoors':'j_autumn'}  # card photo overrides (real photos)
    for k,v in HIMG.items():imgs[k]=f'{IMGREL}/{v}.jpg'
    dd=json.load(open(R+'/data/experiences.json'));dd=dd if isinstance(dd,list) else list(dd.values())[0]
    ex=[[e['title'],e['duration'],e['difficulty'],e['season'],e['link']] for e in dd]
    lg=LOGO
    SSMAP={k:srcset(k) for k in ['d_couples','d_vista','d_family','d_cottage']};SSMAP['d_loft']=srcset('j_loft')
    for k,v in dict(fonts=fonts,logo=lg,imgs=json.dumps(imgs),ss=json.dumps(SSMAP),exp=json.dumps(ex,ensure_ascii=False)).items():h=h.replace('{{%s}}'%k,v)
    a=h.index('<meta charset="utf-8">');b=h.index('<style>')
    h=h[:a]+GA+'\n<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#000000">\n'+oldhead('index.html','The YOLO Collective','Stays and experiences in Himachal Pradesh.')+'\n'+h[b:]
    h=re.sub(r'https://theyolocollective\.com/([a-z-]+\.html)',r'\1',h)
    # same top bar and phone menu as every other page, so nothing shifts when moving between pages
    a=h.index('<header class="top"');z=h.index('<main id="main">',a)
    h=h[:a]+header('index','#book')+'\n\n'+h[z:]
    css=open(S+'/site.css').read();keep=[];pos=0
    import re as _re
    def _want(sel):return _re.search(r'(^|[\s,>])\.(top|dd|sheet|menu|skip)\b',sel)
    while True:
        m=_re.compile(r'\s*([^{}]+)\{').match(css,pos)
        if not m:break
        sel=m.group(1).strip();depth=1;i=m.end()
        while depth:
            depth+={'{':1,'}':-1}.get(css[i],0);i+=1
        body=css[m.end():i-1]
        if sel.startswith('@media'):
            inner=''.join(r.group(0) for r in _re.finditer(r'([^{}]+)\{[^{}]*\}',body) if _want(r.group(1)))
            if inner:keep.append(sel+'{'+inner+'}')
        elif _want(sel):keep.append(sel+'{'+body+'}')
        pos=i
    shared='.top nav a:after{content:none;transform:none;transition:none}\n'+'\n'.join(keep)+'\n.top nav{color:rgba(255,255,255,.66)}'
    h=h.replace('</style>','\n/* shared top bar (same as inner pages) */\n'+shared+'\n</style>',1)
    h=re.sub(r'<div class="mbar" id="mbar">.*?</div>\n?','',h,1)
    h=re.sub(r"new IntersectionObserver\(\(\[e\]\)=>\$\('#mbar'\).*?observe\(\$\('#book'\)\);\n?",'',h,1)
    assert 'mbar' not in h.split('<body',1)[1].split('<script',1)[0] and "$('#mbar')" not in h
    assert '<div class="big" aria-hidden="true">YOLO</div>' in h
    h=h.replace('<div class="big" aria-hidden="true">YOLO</div>','<div class="big" aria-hidden="true" >'+BIGLOGO+'</div>')
    h,nq=re.subn(r'<section aria-labelledby="gh"[^>]*>.*?</section>\n*','',h,count=1,flags=re.S)
    assert nq==1 and 'Sample only' not in h
    h=h.replace('</head>','<style>'+open(S+'/app.css').read()+'</style>'+APPHEAD+DOMEFIX+'<noscript><style>.pre .hero .sub,.pre .bk,.pre .wc,.pre .proof,.pre .eyebrow,.pre .hcard,.pre .hero h1 .ln>span,.rv{opacity:1!important;transform:none!important}.pre .hero .copy{visibility:visible!important}</style></noscript></head>',1)
    # log dates guests wanted while the domes are closed (runs after the page's own change handlers)
    DATESEEN="""<script>(()=>{const seen=new Set();['w','ci','co'].forEach(i=>{const x=document.getElementById(i);x&&x.addEventListener('change',()=>setTimeout(()=>{const m=document.getElementById('msg'),w=document.getElementById('w'),c=document.getElementById('ci').value;if(window.yoloTrack&&m&&w&&w.value==='28012'&&/close/.test(m.textContent)&&!seen.has(c)){seen.add(c);yoloTrack('dates_unavailable',{stay:'Outdoors Jispa',checkin:c,checkout:document.getElementById('co').value})}}))})})()</script>"""
    assert 'id="msg"' in h and 'id="w"' in h
    h=h.replace('</body>',tabbar('index','#book','#top')+f'\n<script src="{TRK}" defer></script><script src="{AJS}" defer></script>\n{DATESEEN}\n</body>',1)
    # real src/srcset in the HTML so the browser starts the hero download before any script runs
    WIDE=PH3+'(min-width:1320px) 634px, (min-width:900px) 45vw, 100vw';HALF=PH3+'(min-width:1320px) 311px, (min-width:900px) 22vw, 100vw'  # the four-column card grid
    for k in ['hero','outdoors','social','homes','night']:
        t=f'<img data-i="{k}"';assert h.count(t)==1,k
        n=HIMG.get(k,'home_'+k);sz={'outdoors':WIDE,'social':HALF,'homes':WIDE}.get(k,'100vw');h=h.replace(t,f'<img src="{IMGREL}/{n}.jpg" srcset="{srcset(n)}" sizes="{sz}"'+('' if k=='hero' else ' loading="lazy"')+f' decoding="async" data-i="{k}"')
    t='<img src="${IMG[d[2]]}"';assert h.count(t)==1;h=h.replace(t,'<img loading="lazy" decoding="async" src="${IMG[d[2]]}" srcset="${SS[d[2]]||\'\'}" sizes="(min-width:528px) 380px, 72vw"')
    # ---- WINTERYOLO coupon card above the booking form (display only; the code itself lives in Stayflexi).
    # Removes itself from 1 Mar 2027 IST before first paint, so it never flashes or shifts the layout.
    # Wording avoids implying Jispa dome stays during the mid-Jan to end-Feb closure.
    COUPON_CSS='''<style>
.wc{display:flex;align-items:center;flex-wrap:wrap;gap:8px 14px;width:fit-content;max-width:100%;margin-top:26px;padding:8px 8px 8px 16px;background:rgba(10,10,10,.45);box-shadow:inset 0 0 0 1px rgba(255,255,255,.16),0 24px 60px -30px rgba(244,168,94,.5);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);font:500 14px/1.3 Inter,"Inter fb",sans-serif;color:#fff}
.wc .k{font:600 12px Inter,"Inter fb",sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--warm-l)}
.wc .l{color:rgba(255,255,255,.92)}.wc .l2{display:none}
.wc .s{color:rgba(255,255,255,.62);font-size:12px}
.wc button{display:inline-grid;grid-template-columns:auto auto;align-items:center;gap:8px;min-height:38px;padding:0 12px;border:1px dashed rgba(255,215,168,.75);background:rgba(244,168,94,.12);color:#fff;font:600 13px/1 Inter,"Inter fb",sans-serif;letter-spacing:.12em;cursor:pointer;transition:background .2s,border-color .2s}
.wc button:hover{background:rgba(244,168,94,.24);border-color:var(--warm-l)}
.wc button .c,.wc button .d{grid-area:1/1;text-align:center}.wc button .d{visibility:hidden;letter-spacing:.04em;color:var(--sky-l)}
.wc button.ok{border-style:solid;border-color:var(--sky);background:rgba(116,172,223,.16)}.wc button.ok .c{visibility:hidden}.wc button.ok .d{visibility:visible}
.wc button svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2;grid-area:1/2}
.wc+.bk{margin-top:14px}
.pre .wc{opacity:0;transform:translateY(16px)}
/* the block grows upwards while the page is still arriving; everything in it is invisible until .pre goes, so keep it out of layout-shift too */
.pre .hero .copy{visibility:hidden}
/* quicker entrance: the booking form is usable in under a second instead of ~1.5s */
.go .hero .sub,.go .bk,.go .proof,.go .eyebrow,.go .hcard,.go .wc{transition-duration:.7s;transition-delay:.15s}.go .wc{transition-property:opacity,transform;transition-timing-function:var(--ease)}
@media(max-width:999px){.wc{width:100%;flex-wrap:nowrap;justify-content:space-between;gap:10px;margin-top:16px;padding:5px 5px 5px 14px;font-size:14px;white-space:nowrap}.wc .s,.wc .l1,.wc .k{display:none}.wc .l2{display:inline}.wc .l2 b{color:var(--warm-l);font-weight:600}.wc button{min-height:36px;padding:0 10px;font-size:12px;letter-spacing:.08em}.wc+.bk{margin-top:10px}}
/* phones: size the photo from the screen height so the whole booking form, button included, sits above the tab bar.
   The text block overlaps the photo by 150px; 503px / 400px = text stack (with / without the subtitle) + tab bar. */
@media(max-width:899px){.hbg{height:max(220px,calc(100svh - 503px - env(safe-area-inset-bottom)));min-height:0}}
@media(max-width:899px) and (max-height:899px){.hero .sub{display:none}.hbg{height:max(220px,calc(100svh - 400px - env(safe-area-inset-bottom)))}}
/* tap size: the coupon copy button is a real control */
@media(max-width:999px){.wc{padding:3px 3px 3px 14px}.wc button{min-height:44px}}
/* 320px phones: coupon and date fields fit inside the screen */
@media(max-width:359px){.wc{gap:6px;padding-left:10px;font-size:13px}.wc button{padding:0 8px;gap:6px;letter-spacing:.03em;font-size:11px}.bk label{padding-left:12px;padding-right:6px}.bk input[type=date]::-webkit-calendar-picker-indicator{margin:0 0 0 2px;padding:0;width:16px}}
/* short phones (SE class, about 570px tall): tighter text stack so the booking button clears the tab bar */
@media(max-width:899px) and (max-height:640px){.hero .eyebrow{display:none}.hero h1{font-size:clamp(34px,11vw,44px);line-height:.95}.hbg{height:max(150px,calc(100svh - 340px - env(safe-area-inset-bottom)))}.wc{margin-top:10px}.wc+.bk{margin-top:8px}}
/* phone on its side: eyebrow and coupon step aside, the form lays out in one row */
@media(max-width:999px) and (max-height:500px) and (min-width:560px){.hero .eyebrow,.hero .wc{display:none}.hero h1{font-size:clamp(26px,4.4vw,34px)}.hero h1 .ln{display:inline-block}.hero .copy{margin-top:-60px}.hbg{height:200px}.bk{grid-template-columns:1fr 1.7fr auto}.bk .btn{min-height:44px;padding:0 20px}}
</style>'''
    COUPON=('<div class="wc" id="wc"><span class="k">Winter offer</span>'
     '<span class="l"><span class="l1">10% off when you book direct</span><span class="l2"><b>Winter</b> · 10% off direct</span></span>'
     '<button type="button" id="wcBtn" aria-label="Copy coupon code WINTERYOLO"><span class="c">WINTERYOLO</span><span class="d" aria-hidden="true">Copied</span>'
     '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="12" height="12" rx="1"/><path d="M5 15V4a1 1 0 0 1 1-1h11"/></svg></button>'
     '<span class="s">Enter at checkout · Until 28 Feb 2027</span><span class="sr" id="wcLive" aria-live="polite" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)"></span></div>'
     '''<script>(()=>{const c=document.getElementById('wc');if(Date.now()>=Date.parse('2027-03-01T00:00:00+05:30')){c.remove();return}
const b=document.getElementById('wcBtn'),live=document.getElementById('wcLive'),CODE='WINTERYOLO';let t;
const done=msg=>{b.classList.add('ok');live.textContent=msg;clearTimeout(t);t=setTimeout(()=>{b.classList.remove('ok');live.textContent=''},1800);if(window.yoloTrack)yoloTrack('coupon_copy',{code:CODE})};
const select=()=>{const r=document.createRange();r.selectNodeContents(b.querySelector('.c'));const s=getSelection();s.removeAllRanges();s.addRange(r);let ok=false;try{ok=document.execCommand('copy')}catch(e){}
 if(ok)done('Code WINTERYOLO copied. Enter it at checkout.');else live.textContent='Code WINTERYOLO selected. Copy it, then enter it at checkout.'};
b.addEventListener('click',()=>{if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(CODE).then(()=>done('Code WINTERYOLO copied. Enter it at checkout.'),select);else select()})})()</script>''')
    t='<form class="bk" id="book"';assert h.count(t)==1;h=h.replace(t,COUPON+'\n  '+t)
    h=h.replace('</head>',COUPON_CSS+'</head>',1)
    # headline reads "Live your adventure" to screen readers and search engines, not "Live youradventure"
    t='<span>Live your</span></span><span class="ln">';assert h.count(t)==1;h=h.replace(t,'<span>Live your</span></span> <span class="ln">')
    # trust line under the booking bar (plan item F7). No figures: the owner has not settled which Outdoors rating to quote.
    t='<b>₹10,000</b> a night</span>';assert h.count(t)==1
    h=h.replace(t,t+'<span class="pr">Google reviews: <a href="'+GMAPS['outdoors']+'" target="_blank" rel="noopener" data-gmaps="outdoors">Outdoors</a> · <a href="'+GMAPS['social']+'" target="_blank" rel="noopener" data-gmaps="social">Social</a></span>')
    # the same footer as every other page (phone, email, Google reviews)
    h,nf=re.subn(r'(?s)<footer>.*?</footer>',lambda _:FOOT,h);assert nf==1
    h=h.replace('</head>','<style>.proof a{color:#fff}@media(min-width:900px){footer .cols{grid-template-columns:repeat(4,1fr)}}</style></head>',1)
    assert '{{' not in h and 'noindex' not in h
    open(O+'/index.html','w').write(h)
