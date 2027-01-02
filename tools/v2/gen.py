from urllib.parse import quote
import os,re,json,shutil,html
from PIL import Image
S=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(S));A=R+'/assets/images'
PROD=os.environ.get('PROD')=='1';VER='17'
if PROD:O=os.environ.get('OUT',R);IMGREL='assets/images/v2';FONTREL='assets/fonts';CSS='v2.css?v='+VER;JS='v2.js?v='+VER;TRK='v2-track.js?v='+VER;ACSS='v2-app.css?v='+VER;AJS='v2-app.js?v='+VER
else:O=R+'/.claude/v2-sample/site';IMGREL='img';FONTREL='fonts';CSS='site.css';JS='site.js';TRK='';ACSS='app.css';AJS='app.js'
os.makedirs(O+'/'+IMGREL,exist_ok=True)
if not PROD:os.makedirs(O+'/fonts',exist_ok=True)
import subprocess
def mainfile(fn):
    # Head tags and some content come from a snapshot of the pre-redesign pages (src/main-pages), so rebuilds after the merge stay stable
    p=S+'/src/main-pages/'+fn
    if not os.path.exists(p):return ''
    s=open(p).read()
    for a,b in FIXES:s=s.replace(a,b)
    return s
E=html.escape
exec(open(S+'/facts.py').read())  # the one facts sheet

# ---------- images ----------
IM={'jispa_hero':('JispaHero.JPG',2200),'dusk':('IMG_9978 2.JPG',2200),'night':('darksky.jpg',2200),'exp_hero':('heroexperience.JPG',2000),
 'social_hero':('manalisocialhero.JPG',2200),'oldmanali':('oldmanali.jpg',1400),'social_wall':('yolowall2.jpeg',1400),'social_hood':('threepane_homes.JPG',1400),
 'homes_nook':('manali/manali1.JPG',2200),'homes_balcony':('manali12.JPG',1600),'homes_chairs':('manali/manali11.JPG',1400),'homes_valley':('manali/IMG_1720-1771927294398.jpg',1600),
 'kasol':('kasol/kasol-1771671362722.jpg',1400),'blog_hero':('blogheronew.JPG',2200),'winter':('winterlahaul.JPG',1200),'malana':('malana.jpg',1200),'tech':('technologyblog.jpg',1200),
 'valley':('IMG_3692.webp',1600),'interior':('IMG_3690.webp',1200),'landscape':('IMG_3229.webp',1400),'deck':('IMG_3686.webp',1400),'camp':('jispa/IMG_3691.webp',1200),
 'warm1':('jispa/IMG_6621.JPG',1400),'warm2':('jispa/IMG_6655.jpg',1200),'domecover':('domecover.JPG',1024),'lake':('IMG_3238.webp',1200),'ridge':('IMG_3230.webp',1400),'wall9':('yolowall9.jpeg',1400),
 'nubra':('nubra.webp',1200),'zanskar':('zanskar.JPG',1200),'yolo2':('yolo--2.jpg',1200),'shinku':('IMG_3241.webp',1200),'rohtang':('IMG_3684.webp',1200),'rafting':('raftingblog.jpg',1200),
 'solang':('IMG_3221.webp',1200),'hampta':('hampta.webp',1200),'bhrigu':('IMG_3682.webp',1200),
 'kasol_river':(S+'/src/pv/kasol_big.jpg',1800),'winter_domes':('franshisehero.JPG',2000),'hadimba':('manalihero.jpg',1800),'ladakh':('workwithushero.JPG',2000),'ladakh2':('wwuhero.jpg',1600),'common':('IMG_3237.webp',1200),'atal':(S+'/src/pv/atal_tunnel.jpg',2000),'rohtang_top':(S+'/src/pv/rohtang_top.jpg',2000)}
# real photos of YOLO Outdoors, Jispa (sent by Haneesh)
for _k in ['snowriver','loft','window','autumn','snowfall','deck','deckview','campus','campus_sun','swing','cottage','terrace','riverdomes']:IM['j_'+_k]=(S+'/src/pv/jispa/j_'+_k+'.jpg',2000)
# YOLO Social room photos, self-hosted (they were hotlinked from Booking.com)
for _k in ['standard','superior','deluxe','rooftop','shared']:IM['rm_'+_k]=(S+'/src/pv/social/rm_'+_k+'.jpg',1024)
for k,(f,w) in IM.items():
    o=f'{O}/{IMGREL}/{k}.jpg'
    if os.path.exists(o):continue
    im=Image.open(f if f.startswith('/') else f'{A}/{f}').convert('RGB');im.thumbnail((w,w*2));im.save(o,quality=78,optimize=True,progressive=True)
for k in ['d_couples','d_vista','d_loft','d_family','d_cottage']:shutil.copy(f'{S}/src/hp/i2/{k}.jpg',f'{O}/{IMGREL}/{k}.jpg')
for k in ['hero','outdoors','social','homes','night']:shutil.copy(f'{S}/src/hp/i4/{k}.jpg',f'{O}/{IMGREL}/home_{k}.jpg')
# per-dome photo galleries (made by room_photos.py); opened from the room cards on outdoors.html
RG={}
for _k in sorted(os.listdir(S+'/src/rooms')) if os.path.isdir(S+'/src/rooms') else []:
    _d=f'{O}/{IMGREL}/rooms/{_k}';os.makedirs(_d,exist_ok=True);_fs=sorted(f for f in os.listdir(f'{S}/src/rooms/{_k}') if f.endswith('.webp'))
    for _f in _fs:
        if not os.path.exists(f'{_d}/{_f}') or os.path.getmtime(f'{_d}/{_f}')<os.path.getmtime(f'{S}/src/rooms/{_k}/{_f}'):shutil.copy2(f'{S}/src/rooms/{_k}/{_f}',f'{_d}/{_f}')
    RG[_k]=len([f for f in _fs if not f.endswith('-s.webp')])
css=open(S+'/site.css').read().replace('url(fonts/','url('+FONTREL+'/')
if PROD:
    open(O+'/v2.css','w').write(css+'\n'+open(S+'/app.css').read())  # one stylesheet: no second render-blocking request
    open(O+'/v2.js','w').write(open(S+'/site.js').read().replace('href="index.html#','href="/#'));shutil.copy(S+'/track.js',O+'/v2-track.js');shutil.copy(S+'/app.css',O+'/v2-app.css');shutil.copy(S+'/app.js',O+'/v2-app.js')
else:
    for n in ['inter-400-latin','sora-latin']:shutil.copy(f'{R}/assets/fonts/{n}.woff2',f'{O}/fonts/')
    open(O+'/site.css','w').write(css);shutil.copy(S+'/site.js',O+'/site.js');shutil.copy(S+'/app.css',O+'/app.css');shutil.copy(S+'/app.js',O+'/app.js')
LOGO=re.sub(r'<!--.*?-->','',open(R+'/logo.svg').read(),flags=re.S).replace('#FFFFFF','currentColor').replace('<svg ','<svg class="logo" aria-hidden="true" ',1).replace('viewBox="0 0 600 300"','viewBox="70 60 480 250"')
LOGO=re.sub(r'<\?xml.*?\?>','',LOGO).strip()

WA='https://wa.me/'+WA_NUMBER;SF='https://bookingengine.stayflexi.com/?hotel_id='
_SS={}
# bump when a photo is replaced under the same name: images are cached for 7 days
IMGV={'d_couples':'2','j_loft':'2','j_riverdomes':'2','rm_standard':'2','rm_superior':'2','rm_deluxe':'2'}
def vq(k):return f'?v={IMGV[k]}' if k in IMGV else ''
_DIM={}
THUMB={'dusk','social_hero','homes_chairs'}  # shown at 88px in the stay picker sheet: add a 176w (2x) copy
def srcset(k):
    """WebP copies of IMGREL/k.jpg at 480/800/1200/1600 px and a master capped at 2000 px; returns the srcset string.
    Quality drops with size (70 up to 800 px, 64 above). The .jpg stays as src for any browser without srcset/WebP support."""
    if k in _SS:return _SS[k]
    src=f'{O}/{IMGREL}/{k}.jpg';im=Image.open(src).convert('RGB');W0,H0=im.size
    if W0>2000:im=im.resize((2000,round(H0*2000/W0)),Image.LANCZOS)
    W,H=im.size;_DIM[k]=(W,H);out=[]
    ws=([176] if k in THUMB else [])+[w for w in (480,800,1200,1600) if w<W*.9]+[W]
    for w in ws:
        name=f'{k}.webp' if w==W else f'{k}-{w}.webp';p=f'{O}/{IMGREL}/{name}'
        if not os.path.exists(p) or os.path.getmtime(p)<os.path.getmtime(src):
            (im if w==W else im.resize((w,round(H*w/W)),Image.LANCZOS)).save(p,'WEBP',quality=70 if w<=800 else 64,method=6)
        out.append(f'{IMGREL}/{name}{vq(k)} {w}w')
    _SS[k]=', '.join(out);return _SS[k]
def gallery(items):
    out='<div class="gal rv" data-gal>'
    for k,alt,cap,sz in items:
        out+=f'<figure class="{sz}"><button type="button" class="gz" aria-label="View larger: {E(cap)}">'+img(k,alt,sizes='(max-width:759px) 84vw, '+('(min-width:1320px) 635px, 48vw' if sz=='w' else '25vw'))+f'</button><figcaption>{E(cap)}</figcaption></figure>'
    return out+'</div>'
FULL='100vw'
# the page is 1280 px wide at most, so say so: without the first entry a large screen asks for photos far bigger than their box
# phones with 3x screens get the 800 px copy instead of 1200 px: no visible difference at card size, far less data
PH3='(max-width:699px) and (min-resolution:2.5dppx) 62vw, '
CARD=PH3+'(min-width:1320px) 400px, (min-width:1050px) 32vw, (min-width:700px) 48vw, 100vw'  # sizes for card grids
FEATC=PH3+'(min-width:1320px) 747px, (min-width:1050px) 56vw, 100vw'  # the wide first card in a grid
ROOMC='(min-width:480px) 400px, 84vw'  # room cards in a rail
def img(k,alt,eager=False,sizes=None):
    # hero images fill the screen; other photos sit in half-width columns or card grids, so do not ask for a 100vw master
    if sizes is None:sizes='100vw' if eager else '(min-width:1000px) 45vw, 100vw'
    lz=' fetchpriority="high"' if eager else ' loading="lazy"'
    ss=srcset(k);w,h=_DIM[k]
    return f'<img src="{IMGREL}/{k}.jpg{vq(k)}" srcset="{ss}" sizes="{sizes}" width="{w}" height="{h}" alt="{E(alt)}"{lz} decoding="async">'

# ---------- layout ----------
NAV=[('stays','Stays',[('outdoors.html','YOLO Outdoors','Glass domes on the river, Jispa'),('social.html','YOLO Social','Social stay, Old Manali'),('homes-hub.html','YOLO Homes','Private homes, Manali')]),
     ('experience.html','Experiences',None),('blog.html','Journal',None),('about.html','About',None),('contact.html','Contact',None)]
def header(active,book):
    items=''
    for h,t,sub in NAV:
        if sub:items+=f'<div class="dd{" on" if active in ("outdoors","social","homes") else ""}"><button aria-haspopup="true">{t}</button><div class="pop">'+''.join(f'<a href="{u}">{n}<small>{d}</small></a>' for u,n,d in sub)+'</div></div>'
        else:
            on=' class="on"' if h.startswith(active) else ''
            items+=f'<a href="{h}"{on}>{t}</a>'
    # the phone menu only opens below 1000px, where the bottom tab bar already has Home, Stays, Book, Explore and Chat,
    # so it carries only what the tab bar does not
    MORE=[('blog','blog.html','Journal','Stories and road notes'),('about','about.html','About','Who we are, since 2017'),('contact','contact.html','Contact','Call, WhatsApp or email us'),
          ('franchise','franchise.html','Franchise','Open a mountain stay with us'),('work','work-with-us.html','Work with us','Open roles in Jispa and Manali')]
    cur=' aria-current="page"'
    sheet=''.join(f'<a href="{u}"{cur if k==active else ""}>{n}<small>{d}</small></a>' for k,u,n,d in MORE)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="top" id="top"><div class="row"><a href="index.html" aria-label="The YOLO Collective, home">{LOGO}</a><nav aria-label="Main">{items}</nav><a class="btn" href="{book}">Book a stay</a><button class="menu" id="menuBtn" aria-expanded="false" aria-controls="sheet"><i></i>Menu</button></div></header>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-label="Menu"><div class="hd">{LOGO}<button class="x" id="closeBtn" aria-label="Close menu">×</button></div><nav>{sheet}</nav><div class="foot"><a class="btn ghost" href="tel:+919816152788">Call us</a><a class="btn ghost" href="mailto:hello@theyolocollective.com">Email us</a></div></div>'''

def _biglogo():
    s=re.sub(r'<\?xml.*?\?>|<!--.*?-->','',open(R+'/logo.svg').read(),flags=re.S)
    s=s.replace('viewBox="0 0 600 300"','viewBox="70 60 480 250" preserveAspectRatio="xMidYMax meet"')
    s=re.sub(r'<rect[^>]*/>','',s,1)
    s=s.replace('fill="#74ACDF"','fill="url(#bgs)" class="l"')
    s=re.sub(r'fill="#[0-9A-Fa-f]{3,6}"','fill="url(#bgf)"',s)
    s=re.sub(r'\sopacity="[^"]*"','',s)
    s=s.replace('stroke="#FFFFFF" stroke-width="2"','stroke="rgba(255,255,255,.2)" stroke-width="2"')
    d='<defs><linearGradient id="bgf" gradientUnits="userSpaceOnUse" x1="0" y1="70" x2="0" y2="300"><stop offset="0" stop-color="rgba(255,255,255,.2)"/><stop offset="1" stop-color="rgba(255,255,255,.04)"/></linearGradient><linearGradient id="bgs" gradientUnits="userSpaceOnUse" x1="0" y1="70" x2="0" y2="300"><stop offset="0" stop-color="rgba(116,172,223,.75)"/><stop offset="1" stop-color="rgba(116,172,223,.22)"/></linearGradient></defs>'
    s=re.sub(r'<svg ([^>]*)>',lambda m:'<svg class="biglogo" aria-hidden="true" focusable="false" '+m.group(1)+'>'+d,s,1)
    return s.strip()
BIGLOGO=_biglogo()
FOOT=f'''<footer><div class="wrap">
 <div>{LOGO}<p style="margin-top:18px;max-width:22em">Stays and experiences in Himachal Pradesh.</p><p class="coords">Jispa, Lahaul · 32.64° N, 77.18° E · 3,200 m</p></div>
 <div class="cols">
  <div><b>Stays</b><a href="outdoors.html">Outdoors, Jispa</a><a href="social.html">Social, Old Manali</a><a href="homes-hub.html">Homes</a><a href="homes-manali.html">Homes, Manali</a></div>
  <div><b>Explore</b><a href="experience.html">Experiences</a><a href="experience-stargazing.html">Stargazing</a><a href="jispa.html">Jispa guide</a><a href="atal-tunnel-road-status.html">Atal Tunnel status</a><a href="blog.html">Journal</a></div>
  <div><b>Company</b><a href="about.html">About us</a><a href="franchise.html">Franchise</a><a href="work-with-us.html">Work with us</a></div>
  <div><b>Talk to us</b><a href="tel:+919816152788">+91 98161 52788</a><a href="mailto:hello@theyolocollective.com">hello@theyolocollective.com</a><a href="https://www.instagram.com/the.yolo.collective">Instagram</a><a href="https://www.instagram.com/yolo.outdoors/">Instagram, Outdoors</a></div>
  <div><b>Reviews on Google</b><a href="https://maps.google.com/?cid=3920631386342378305" target="_blank" rel="noopener">YOLO Outdoors, Jispa</a><a href="https://maps.google.com/?cid=14817072646108475311" target="_blank" rel="noopener">YOLO Social, Old Manali</a></div>
 </div>
 <div class="big" aria-hidden="true">{BIGLOGO}</div>
</div></footer>'''

ICO=dict(home='<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9v11h14V9"/><path d="M10 20v-6h4v6"/>',
 stays='<path d="M3 18V7"/><path d="M3 14h18v4"/><path d="M21 14v-3a3 3 0 0 0-3-3h-7v6"/><circle cx="7" cy="11" r="2"/>',
 book='<rect x="4" y="5" width="16" height="15"/><path d="M4 10h16M9 3v4M15 3v4"/>',
 explore='<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
 chat='<path d="M20 12a8 8 0 0 1-11.6 7.1L4 20l1-4.1A8 8 0 1 1 20 12z"/>',
 call='<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>')
def _ic(k):return '<svg viewBox="0 0 24 24" aria-hidden="true">'+ICO[k]+'</svg>'
STAYS=[('outdoors.html','dusk','YOLO Outdoors','Glass domes · Jispa','₹10,000'),('social.html','social_hero','YOLO Social','Social stay · Old Manali','₹799'),
 ('homes-manali.html','homes_chairs','YOLO Homes Manali','Orchard rooms · Manali','₹3,500')]
CHATAB=dict(outdoors='YOLO Outdoors in Jispa',social='YOLO Social in Old Manali',homes='YOLO Homes',jispa='a trip to Jispa',manali='a trip to Manali',kasol='a trip to Kasol',experience='an experience')
def wtext(t):return WA+'?text='+quote(t,safe='')
def tabbar(active,book,home='index.html',plan=None):
    t=lambda on:' class="on" aria-current="page"' if on else ''
    st=active in ('outdoors','social','homes')
    ex=active in ('experience','jispa','kasol','manali','blog')  # guides and the journal live under Explore
    exa=t(True) if active=='experience' else (' class="on"' if ex else '')  # aria-current only on the Experiences page itself
    bar=(f'<nav class="tabbar" aria-label="Quick menu"><a href="{home}"{t(active=="index")}>{_ic("home")}<span>Home</span></a>'
     f'<button type="button" id="staysBtn" aria-haspopup="dialog" aria-expanded="false" aria-controls="ssheet"'+(' class="on"' if st else '')+f'>{_ic("stays")}<span>Stays</span></button>'
     +(f'<a class="bk2" href="{plan}" target="_blank" rel="noopener"><i>{_ic("chat")}</i><span>Plan</span></a>' if plan else f'<a class="bk2" href="{book}"><i>{_ic("book")}</i><span>Book</span></a>')
     +f'<a href="experience.html"{exa}>{_ic("explore")}<span>Explore</span></a>'
     # with Plan already on WhatsApp, the last tab becomes a phone call
     +(f'<a href="tel:+919816152788">{_ic("call")}<span>Call</span></a></nav>' if plan else
       f'<a href="{wtext("Hi YOLO, I have a question about "+CHATAB[active]+"." if active in CHATAB else "Hi YOLO, I have a question.")}" target="_blank" rel="noopener">{_ic("chat")}<span>Chat</span></a></nav>'))
    sh=('<div class="ssheet" id="ssheet" role="dialog" aria-modal="true" aria-label="Choose a stay" aria-hidden="true"><div class="scrim"></div><div class="panel"><span class="grab" aria-hidden="true"></span><h2>Where would you like to stay?</h2>'
     +''.join(f'<a class="st" href="{u}"><img src="{IMGREL}/{k}.jpg" srcset="{srcset(k)}" sizes="88px" alt="" loading="lazy" width="88" height="66"><span><b>{n}</b><small>{d}</small></span><em>from {p}</em></a>' for u,k,n,d,p in STAYS)
     +f'<div class="row2"><a class="g" href="homes-hub.html">All homes</a><a href="{book}">Book a stay</a></div></div></div>')
    return bar+sh
APPHEAD='<link rel="manifest" href="manifest.json"><link rel="apple-touch-icon" href="assets/images/v2/icon-180.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="YOLO">'
FBFACES=r'''@font-face{font-family:"Sora fb";font-weight:100 900;src:local(Arial),local(Helvetica);size-adjust:112.5%;ascent-override:86.2%;descent-override:25.8%;line-gap-override:0%}@font-face{font-family:"Inter fb";font-weight:100 900;src:local(Arial),local(Helvetica);size-adjust:106.5%;ascent-override:91%;descent-override:22.5%;line-gap-override:0%}'''
# GA4: the dataLayer stub and config run at once (early events are queued); the 185 KB gtag.js itself loads after the page has finished loading and the browser is idle
GA="""<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-6RE836G3BX');addEventListener('load',function(){(window.requestIdleCallback||function(f){setTimeout(f,200)})(function(){var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id=G-6RE836G3BX';document.head.appendChild(s)},{timeout:4000})});</script>"""
LODGING={'LodgingBusiness','Campground','Hostel'}
# One structured-data entry per property, on its own page only (plan item F6). The guides and the homepage described the same
# stays again, and Kasol described one that is off the site (F4).
STAY_LD={'outdoors.html':{'@type':['LodgingBusiness','Campground'],'geo':{'@type':'GeoCoordinates','latitude':JISPA_GEO[0],'longitude':JISPA_GEO[1]},'checkinTime':'13:00'},
 'social.html':{'@type':'Hostel','name':'YOLO Social Old Manali','priceRange':'$','checkinTime':'13:00'},  # 1 PM, as the page's own FAQ says
 'homes-manali.html':{'@type':'LodgingBusiness'}}
NO_STAY_LD={'index.html','jispa.html','manali.html','kasol.html'}
LD_RE=re.compile(r'(?s)<script type="application/ld\+json">(.*?)</script>')
def _nodes(d):return d['@graph'] if isinstance(d,dict) and '@graph' in d else d if isinstance(d,list) else [d]
def one_stay(fn,x):
    """Take the old stay entries out of a head tag; returns '' when nothing else is left in it."""
    m=LD_RE.fullmatch(x)
    if not m or fn not in NO_STAY_LD|set(STAY_LD):return x
    d=json.loads(m.group(1));keep=[o for o in _nodes(d) if o.get('@type') not in LODGING]
    if len(keep)==len(_nodes(d)):return x
    if not keep:return ''
    d={**d,'@graph':keep} if isinstance(d,dict) else keep
    return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+'</script>'
def stay_ld(fn,s):
    """The page's two old entries merged into one, with the corrections in STAY_LD and LD_PATCH."""
    o={}
    for m in LD_RE.finditer(s):
        for n in _nodes(json.loads(m.group(1))):
            if n.get('@type') in LODGING:o.update({k:v for k,v in n.items() if k!='aggregateRating' or k not in o})
    o['telephone']='+'+WA_NUMBER
    for p in list(LD_PATCH.get(fn,{}).values())[:1]:o.update({k:({**o.get(k,{}),**v} if isinstance(v,dict) else v) for k,v in p.items()})
    o.update(STAY_LD[fn]);o['@id']='https://theyolocollective.com/'+fn+'#lodging';o['parentOrganization']={'@id':'https://theyolocollective.com/#organization','@type':'Organization','name':'The YOLO Collective','url':'https://theyolocollective.com/'}
    return o
def oldhead(fn,title,desc):
    """Keep the live page's SEO: title, description, social tags, canonical, structured data."""
    s=mainfile(fn)
    if not s:return f'<title>{E(title)}</title><meta name="description" content="{E(desc)}">'
    hd=s[:s.find('</head>')] if '</head>' in s else s
    out=[]
    m=re.search(r'(?s)<title>.*?</title>',hd);out.append(m.group(0).strip() if m else f'<title>{E(title)}</title>')
    for m in re.finditer(r'(?s)<meta\s+[^>]*?(?:name|property)="(?:description|og:[^"]+|twitter:[^"]+|keywords|author)"[^>]*>',hd):out.append(re.sub(r'\s+',' ',m.group(0)))
    for m in re.finditer(r'<link[^>]+rel="(?:canonical|icon|apple-touch-icon)"[^>]*>',hd):out.append(m.group(0))
    for m in re.finditer(r'(?s)<script type="application/ld\+json">.*?</script>',s):out.append(m.group(0).strip())
    if not any('name="description"' in x for x in out):out.append(f'<meta name="description" content="{E(desc)}">')
    if not any('og:image' in x for x in out):out.append('<meta property="og:image" content="https://theyolocollective.com/assets/images/v2/dusk.jpg" />')
    og=globals().get('EXOG',{}).get(fn)
    if og:out=[re.sub(r'content="[^"]*"',lambda _:f'content="{og}"',x) if re.search(r'(?:og|twitter):image"',x) else x for x in out]
    # 98161 52788 is the primary number; 70185 91758 stays only as a second call button on contact.html
    out=[x.replace('+91-7018591758','+919816152788') for x in out]
    # Search snippet rewrites aimed at the queries Search Console shows for each page (growth log: docs/growth-log.md)
    # Text fixes inside the old head (structured data) while YOLO Homes Kasol is closed (Dec 2026)
    for a,b in HEADFIX.get(fn,[]):out=[x.replace(a,b) for x in out]
    if fn in SEO:
        t,d=SEO[fn];te,de=E(t),E(d)
        out=[f'<title>{te}</title>' if x.startswith('<title') else
             re.sub(r'content="[^"]*"',lambda _:f'content="{te}"',x) if re.search(r'(?:og|twitter):title"',x) else
             re.sub(r'content="[^"]*"',lambda _:f'content="{de}"',x) if re.search(r'(?:name="description"|(?:og|twitter):description")',x) else x for x in out]
    if fn in LD_PATCH:
        def patch(x):
            m=re.match(r'(?s)(<script type="application/ld\+json">)(.*)(</script>)$',x)
            if not m:return x
            try:d=json.loads(m.group(2))
            except ValueError:return x
            for o in (d if isinstance(d,list) else [d]):
                if isinstance(o,dict) and o.get('@type') in LD_PATCH[fn]:
                    for k,v in LD_PATCH[fn][o['@type']].items():
                        if isinstance(v,dict):  # e.g. aggregateRating: update the fields, only where the page already has one
                            if k in o:o[k]={**o[k],**v}
                            continue
                        old=o.get(k);old=old if isinstance(old,list) else [old] if old else []
                        o[k]=old+[i for i in v if i not in old]
            return m.group(1)+json.dumps(d,ensure_ascii=False)+m.group(3)
        out=[patch(x) for x in out]
    out=[y for y in (one_stay(fn,x) for x in out) if y]
    if fn in STAY_LD:out.append('<script type="application/ld+json">'+json.dumps(stay_ld(fn,s),ensure_ascii=False)+'</script>')
    if fn in EXTRA_LD:out+=['<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in (EXTRA_LD[fn] if isinstance(EXTRA_LD[fn],list) else [EXTRA_LD[fn]])]
    out=[x.replace('property="twitter:','name="twitter:') for x in out]  # X/Twitter reads name=, some old pages used property=
    if not any('twitter:card' in x for x in out):
        def _og(k):
            for x in out:
                m=re.search(r'property="og:'+k+r'"[^>]*content="([^"]*)"',x) or re.search(r'content="([^"]*)"[^>]*property="og:'+k+'"',x)
                if m:return m.group(1)
            return ''
        out.append('<meta name="twitter:card" content="summary_large_image">')
        for k in ('title','description','image'):
            if _og(k):out.append(f'<meta name="twitter:{k}" content="{_og(k)}">')
    return '\n'.join(dict.fromkeys(out))  # old pages repeated some tags (e.g. two canonicals on about/blog)
SEO={
 'experience-gompa.html':('Gumbok Rangan (Gonbo Rangjon): Height, Location & Day Trip from Jispa | YOLO',
  "Gumbok Rangan (Gonbo Rangjon) is a lone sacred peak of 5,520 m in Zanskar's Lungnak Valley, about 63 km from Jispa. Where it is, how to get there, best season (Jun–Oct) and our guided full-day trip."),
 'experience-stargazing.html':('Stargazing in Jispa: Milky Way Night Sky from a Dome at 3,200m | YOLO Outdoors',
  'See the Milky Way from your dome in Jispa, Lahaul: dark skies at 3,200m, no light pollution, by the Bhaga river. Included with every stay: best months, what you will see and tips for photographing it.'),
 # YOLO Homes Kasol is off the site for now (Dec 2026): the Kasol guide no longer sells a stay there
 'kasol.html':('Kasol Travel Guide: Parvati Valley, Kheerganga Trek & Best Time to Visit | YOLO',
  'A local guide to Kasol and the Parvati Valley: how to get there, the best months, and day trips to Chalal, Malana and the Kheerganga trek.'),
 'homes-hub.html':('YOLO Homes Manali | Quiet Orchard Stays above Old Manali',
  'YOLO Homes Manali: private, warm rooms in the apple orchards above Old Manali for couples and families. From ₹3,500 a night.'),
}
SEO['social.html']=('YOLO Social Old Manali (formerly YOLO Backpackers) | Hostel, Café & Co-working',
  'YOLO Social, formerly YOLO Backpackers Manali, is a social stay in Old Manali: balcony rooms, a café, a rooftop and a co-working room, two minutes from the old market. From ₹799 a night.')
SEO.update({
 'index.html':('The YOLO Collective | Curated Stays and Experiences','Glass domes in Jispa, a social stay in Old Manali and quiet homes in Manali, plus Himalayan drives, treks and winter trips led by local guides.'),
 'manali.html':('Manali Hostels & Homestays: Old Manali and Orchards | YOLO','Discover Manali with The YOLO Collective. Choose YOLO Social for backpacker vibes in Old Manali or YOLO Homes for a quiet orchard stay.'),
 'experience.html':('Manali, Lahaul & Spiti Experiences: Drives, Treks, Winter | YOLO','15 trips from Manali and Jispa: the Atal Tunnel drive, Lahaul in winter, Spiti, Zanskar, Ladakh and Hampta. Prices shown, small groups, local guides.'),
 'experience-bhrigu.html':('Bhrigu Lake Hike from Manali: Sacred Lake at 4,300m | YOLO','Day hike to Bhrigu Lake at 4,300m from Manali. Wildflower meadows, sweeping Himalayan panoramas and a sacred alpine lake named after sage Bhrigu.'),
 'experience-hampta.html':('Hampta Pass Trek from Manali: 5 Days, Two Valleys | YOLO','5-day Hampta Pass trek (4,300m) from Manali: Kullu forests to the Lahaul desert, with an optional Chandratal extension. From ₹9,999.'),
 'experience-rafting.html':('Beas River Rafting in Manali: Grade II to IV | YOLO','Grade II to IV rapids on the Beas through the Kullu Valley. Pine forests, Himalayan peaks and the clean cold of glacier-fed water. From ₹1,000.'),
 'experience-solang.html':('Solang Valley Activities: Paragliding, Snow Scooters, Skiing | YOLO','Solang Valley near Manali: paragliding, zorbing, snow scooters, skiing, cable car and horse riding against snow peaks. Activity prices from ₹500.'),
 'blog-manali-to-shinku-la.html':('Manali to Shinku La: Distance, Route & Road Guide (2027)','Manali to Shinku La is about 137 km via the Atal Tunnel, Jispa and Darcha. Road conditions, opening months, permits and the drive on to Gonbo Rangjon.'),
 'blog-offbeat-places-near-manali.html':('Offbeat Places Near Manali: Villages, Waterfalls & Lahaul (2027)','Sethan, Jogini falls, Hamta, Gulaba, Naggar and Lahaul through the Atal Tunnel: offbeat places near Manali, how to reach them and when to go.'),
 'blog-atal-tunnel-guide.html':('Atal Tunnel Guide: Timings, Length, Permit and What to See (2027)','Atal Tunnel timings, permit, length and distance from Manali, the rules inside, winter closures, how it was built and what to see at each end.'),
 'blog-sissu-travel-guide.html':('Sissu Travel Guide: Lake, Waterfall, Snow & Closure (2027)','Sissu, Lahaul: distance from Manali, the lake and waterfall, snow, the best months, a day plan and the winter closure to tourists, from a team based nearby.'),
 'blog-manali-leh-road-status.html':('Manali to Leh Road Status 2027: Opening Date, Is It Open?','Is the Manali to Leh road open? Closed for winter since 8 December 2026. Opening and closing dates for the last five years, and when to plan for in 2027.'),
 'blog-jispa-in-winter.html':('Is Jispa Open in Winter? December and January Guide','Is Jispa open in winter? What is open in December and January, how the road is reported, and when the Jispa glass domes and glamping close and reopen.'),
 'blog-rohtang-pass-permit.html':('Rohtang Pass Permit 2027: How to Apply Online, Fees, Tuesday Rule','How to get a Rohtang Pass permit online: the official site, ₹500 + ₹50 fee, daily quota and release times, the Tuesday rule, when Rohtang opens and Rohtang vs Atal Tunnel.'),
 'blog-lungnak-valley.html':('Lungnak Valley, Zanskar: Gonbo Rangjon, Villages & Phugtal (2027)','A guide to the Lungnak (Lungnag) valley in Zanskar: how to reach it from Jispa over Shinku La, Gonbo Rangjon, Kargyak, Purne, Phugtal and when to go.'),
 'blog-manali-in-january.html':('Manali in January 2027: Snow, Weather, What\'s Open','Does it snow in Manali in January? Typical temperatures, what is open and closed, what to pack and where to stay, from our team in Old Manali.'),
 'blog-manali-snow-guide.html':('Where to See Snow Near Manali This Winter (2026–27 Guide)','Where to find snow near Manali in December, January and February: Solang, Sethan, Gulaba, the Atal Tunnel and Sissu, with what is closed and road tips.'),
 'franchise.html':('Franchise Opportunities | Partner with The YOLO Collective','Join The YOLO Collective. We are looking for partners to expand our experience-led hospitality network. Proven model, strong brand.'),
 'experience-manali-jispa.html':('Beyond the Tunnel: Manali to Jispa Drive, Any Season | YOLO','The Manali to Jispa drive through the Atal Tunnel, with a night beside the Bhaga river and a glass dome upgrade. 2, 3 or 4 days, any season.'),
})
SEO['experience-gompa.html']=(SEO['experience-gompa.html'][0],"Gumbok Rangan (Gonbo Rangjon) is a sacred 5,520 m peak in Zanskar's Lungnak Valley, 63 km from Jispa. Location, height, best season and our day trip.")
SEO['experience-stargazing.html']=('Stargazing in Jispa: Milky Way from a Dome at 3,200m | YOLO Outdoors','See the Milky Way from your dome in Jispa, Lahaul: dark skies at 3,200m by the Bhaga river. Included with every stay. Best months and photo tips.')
SEO['social.html']=('YOLO Social Old Manali (formerly YOLO Backpackers) | Hostel & Café','YOLO Social, formerly YOLO Backpackers Manali: a social stay in Old Manali with a café, rooftop and co-working room. From ₹799 a night.')
SEO['kasol.html']=('Kasol Travel Guide: Parvati Valley, Kheerganga & Best Time | YOLO',SEO['kasol.html'][1])
SEO.update({
 'experience-gompa.html':('Gumbok Rangan (Gonbo Rangjon): Height & Day Trip | YOLO',SEO['experience-gompa.html'][1]),
 'experience-stargazing.html':('Stargazing in Jispa: Milky Way from a Dome | YOLO Outdoors',SEO['experience-stargazing.html'][1]),
 'experience-solang.html':('Solang Valley: Paragliding, Snow Scooters, Skiing | YOLO',SEO['experience-solang.html'][1]),
 'kasol.html':('Kasol Travel Guide: Parvati Valley & Kheerganga | YOLO',SEO['kasol.html'][1]),
 'social.html':('YOLO Social Old Manali, formerly YOLO Backpackers | Hostel',SEO['social.html'][1]),
 'experience.html':('Manali, Lahaul & Spiti Trips: Drives, Treks, Winter | YOLO',SEO['experience.html'][1]),
 'blog-offbeat-places-near-manali.html':('Offbeat Places Near Manali: Villages & Waterfalls (2027)',SEO['blog-offbeat-places-near-manali.html'][1]),
 'outdoors.html':('YOLO Outdoors Jispa: Heated Glass Dome Glamping, Lahaul','Six heated glass-front domes on the Bhaga river in Jispa, Lahaul, at 3,200 m. From ₹10,000 a night. Last night before the winter break: 15 January.'),  # drop the last sentence after 15 Jan 2027
})
EXTRA_LD={}
ORG={'@type':'Organization','name':'The YOLO Collective','url':'https://theyolocollective.com/'}
EXTRA_LD.update({
 'about.html':{'@context':'https://schema.org','@type':'AboutPage','name':'About The YOLO Collective','url':'https://theyolocollective.com/about.html','about':ORG},
 'contact.html':{'@context':'https://schema.org','@type':'ContactPage','name':'Contact The YOLO Collective','url':'https://theyolocollective.com/contact.html','about':dict(ORG,telephone='+919816152788',email='hello@theyolocollective.com')},
 'franchise.html':{'@context':'https://schema.org','@type':'WebPage','name':'Franchise with The YOLO Collective','url':'https://theyolocollective.com/franchise.html','publisher':ORG},
 'work-with-us.html':{'@context':'https://schema.org','@type':'WebPage','name':'Work with The YOLO Collective','url':'https://theyolocollective.com/work-with-us.html','publisher':ORG},
 'blog.html':{'@context':'https://schema.org','@type':'Blog','name':'YOLO Journal: stories and road notes from the Himalayas','url':'https://theyolocollective.com/blog.html','publisher':ORG},
})
HEADFIX={'experience-stargazing.html':[('"latitude": "32.645"',f'"latitude": "{JISPA_GEO[0]}"'),('"longitude": "77.157"',f'"longitude": "{JISPA_GEO[1]}"')],
 'outdoors.html':[('"checkinTime": "14:00"','"checkinTime": "13:00"'),('"checkinTime": "12:00"','"checkinTime": "13:00"')],  # check-in is 1 PM (owner, 6 Dec 2026)
 'homes-hub.html':[('YOLO Homes Kasol &amp; Manali','YOLO Homes Manali'),('YOLO Homes Kasol & Manali','YOLO Homes Manali')]}
# Google Maps listings (Google Business Profiles) found on 2026-12-04. Neither YOLO Homes had a listing then.
GMAPS={'outdoors':'https://maps.google.com/?cid=3920631386342378305','social':'https://maps.google.com/?cid=14817072646108475311'}
IG_OUT=IG_OUTDOORS
# Structured data additions, merged into the page's existing JSON-LD blocks by @type (list values are appended)
# Google Maps rating and review count, shown on the pages and in their schema. Update these when Google's numbers move.
GRATE={'outdoors':('4.1','270'),'social':('4.3','367')}  # checked 2026-12-04
def _agg(k):return {'aggregateRating':{'@type':'AggregateRating','ratingValue':GRATE[k][0],'bestRating':'5','ratingCount':GRATE[k][1]}}
LD_PATCH={
 'outdoors.html':{t:{'sameAs':[GMAPS['outdoors'],IG_OUT,'https://www.makemytrip.com/hotels/hotel-details/?hotelId=202311071854121167&city=CTLAH&country=IN','https://www.goibibo.com/hotels/hotel-details/?giHotelId=6324103922925468419&mmtId=202311071854121167&cityCode=CTLAH&cc=IN','https://in.hotels.com/ho4058719648','https://www.expedia.com/Lahul-Hotels-YOLO-Outdoors.h126803739.Hotel-Information'],'areaServed':['Jispa','Keylong','Lahaul','Lahaul and Spiti district'],**_agg('outdoors')} for t in ('LodgingBusiness','Campground')},  # OTA listings (MMT 3.9/137, Goibibo 3.5/19 checked 10 Dec 2026)
 'social.html':{t:{'sameAs':[GMAPS['social']],'alternateName':['YOLO Backpackers Manali','YOLO Backpackers'],**_agg('social')} for t in ('LodgingBusiness','Hostel')},
}
def grate(k):return f'<i>★</i> {GRATE[k][0]} · {GRATE[k][1]} Google reviews'
def gmaps(k,label='Read our reviews on Google'):
    return f'<p style="margin-top:18px"><a class="tl" href="{GMAPS[k]}" target="_blank" rel="noopener" data-gmaps="{k}">{label}</a></p>'
# Instagram reels in a rail. Instagram's embed.js loads only when the rail scrolls near view; until then each card is a plain link.
REEL_POSTERS=['j_snowriver','j_riverdomes','j_autumn','j_snowfall']  # site photos behind the play button (the reel itself loads on tap)
def reels(i,ids,handle):
    """Instagram reels as tap-to-play posters. Instagram's embed script and iframes (several MB) load only when someone taps one.
    Without JavaScript each poster is a plain link to the reel."""
    c=''
    for n,r in enumerate(ids):
        k=REEL_POSTERS[n%len(REEL_POSTERS)]
        c+=(f'<div class="reel"><a class="rf" href="https://www.instagram.com/reel/{r}/" target="_blank" rel="noopener" data-r="{r}" aria-label="Play reel {n+1} from @yolo.outdoors on Instagram">'
            +img(k,'',sizes='340px')+f'<span class="rp" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></span><span class="rl">Reel {n+1} &middot; Tap to play</span></a></div>')
    js=("<script>(function(){var r=document.getElementById('%s');if(!r)return;var first=true;"
        "function load(cb){if(window.instgrm){cb();return}var s=document.createElement('script');s.async=true;s.src='https://www.instagram.com/embed.js';s.onload=cb;document.body.appendChild(s)}"
        "r.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a.rf');if(!a)return;e.preventDefault();"
        "if(first){first=false;if(window.yoloTrack)window.yoloTrack('reels_view',{list:'%s'})}"
        "var u='https://www.instagram.com/reel/'+a.dataset.r+'/',q=document.createElement('blockquote');q.className='instagram-media';q.setAttribute('data-instgrm-permalink',u);q.setAttribute('data-instgrm-version','14');"
        "var l=document.createElement('a');l.href=u;l.target='_blank';l.rel='noopener';l.textContent='Watch this reel on Instagram';q.appendChild(l);a.parentNode.replaceChild(q,a);"
        "load(function(){if(window.instgrm&&window.instgrm.Embeds)window.instgrm.Embeds.process()})})})();</script>")%(i,handle)
    return f'<div class="rail reels" id="{i}">{c}</div>{js}'
def page(fn,title,desc,active,body,book='index.html#book',cls='',plan=None):
    if PROD:
        body=re.sub(r'(?s)<p class="note">.*?</p>','',body)
        head=GA+'\n<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#000000">\n<link rel="preload" href="'+FONTREL+'/sora-latin.woff2" as="font" type="font/woff2" crossorigin>\n'+oldhead(fn,title,desc)
        scripts=f'<script src="{TRK}" defer></script><script src="{JS}" defer></script>'
    else:
        head=f'<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex"><meta name="theme-color" content="#000000"><title>{E(title)}</title><meta name="description" content="{E(desc)}">'
        scripts=f'<script src="{JS}" defer></script>'
    h=f'''<!doctype html><html lang="en"><head>{head}
<link rel="stylesheet" href="{CSS}">{"" if PROD else ("<link rel=stylesheet href="+ACSS+">")}{APPHEAD if PROD else ""}<noscript><style>.rv,.pre .ph .in>*{{opacity:1!important;transform:none!important}}</style></noscript></head>
<body class="pre {cls}">{header(active,book)}<main id="main">{body}</main>{FOOT}
{tabbar(active,book,plan=plan)}
{scripts}<script src="{AJS}" defer></script></body></html>'''
    open(f'{O}/{fn}','w').write(h)

# ---------- components ----------
def hero(k,alt,eyebrow,h1,sub,extra='',short=False,crumb='',wx=None):
    st=f' style="--wx:{wx[0]};--wy:{wx[1]}"' if wx else ''
    stay=" stay" if 'class="bk' in extra else ""  # kept out of the f-string: Python 3.9 on the office Mac cannot nest quotes there
    return f'<section class="ph{" short" if short else ""}{stay}"{st} aria-labelledby="h1"><div class="bg" data-par>{img(k,alt,True)}</div><div class="in">{crumb}<p class="eyebrow">{eyebrow}</p><h1 id="h1"><span class="gt">{h1}</span></h1><p class="sub">{sub}</p>{extra}</div></section>'
def crumb(*p):return '<p class="crumb">'+' / '.join(f'<a href="{u}">{t}</a>' if u else t for t,u in p)+'</p>'
def facts(*f):return '<div class="facts">'+''.join(f'<div><span>{a}</span><b>{b}</b></div>' for a,b in f)+'</div>'
def bk(hotel=None):
    sel='' if hotel else '<label>Where<select><option value="28012">YOLO Outdoors, Jispa</option><option value="28180">YOLO Social, Old Manali</option><option value="homes">YOLO Homes, Manali</option></select></label>'
    w3='' if hotel else ' w3';dh=(' data-hotel="%s"'%hotel) if hotel else ''
    return f'<form class="bk{w3}" id="book" aria-label="Check availability"{dh}>{sel}<div class="dates"><label>Check in<input type="date" name="ci" required></label><label><span>Check out<em></em></span><input type="date" name="co" required></label></div><a class="btn" href="#">See rooms and prices</a></form><p class="msg" role="status"></p>'
def sh(h,lede='',right='',eb=''):
    e=('<p class="eyebrow">%s</p>'%eb) if eb else '';l=('<p class="lede">%s</p>'%lede) if lede else ''
    return f'<div class="sh rv"><div>{e}<h2><span class="gt">{h}</span></h2>{l}</div>{right}</div>'
def rnav(i):return f'<div class="rnav" data-rail="{i}"><button data-d="0" aria-label="Previous">←</button><button data-d="1" aria-label="Next">→</button></div>'
# Room-card alt text by photo name; cards not listed keep "<room name> room".
ROOMALT={'homes_chairs':'Wooden balcony with two chairs over Old Manali and snow peaks, YOLO Homes',
 'rm_shared':'Queen bed with a fur-print blanket in a green wood-panelled room, YOLO Homes Manali',
 'd_couples':'Glass domes and a white deck above the Bhaga River, Jispa',
 'd_vista':'Armchair and floor-to-ceiling dome glass facing the river at dusk',
 'j_loft':'Loft lounge with sofa, chairs and stairs up to the sleeping level'}
def rooms(i,R,book,label='Check dates',gal=None,place=''):
    c=''
    for j,r in enumerate(R):
        n,d,g,u,k,ch=r[:6];pr=r[6] if len(r)>6 else ''
        gk=gal[j] if gal and j<len(gal) else None
        chip=('<span class="chip">%s</span>'%ch) if ch else ''
        tag=f'<span class="rp">From <b>₹{pr}</b><small>a night + taxes</small></span>' if pr else f'<span style="color:var(--faint);font-size:14px">{ROOMTAG}</span>'
        pic=f'{img(k,ROOMALT.get(k,n+" room"),sizes=ROOMC)}{chip}'
        if gk and RG.get(gk):pic=f'<button type="button" class="rgo" data-rg="{gk}" data-rc="{RG[gk]}" data-rt="{E(n)}" data-rp="{pr}" data-pl="{E(place)}" data-bk="{book}" data-base="{IMGREL}/rooms/" aria-label="See all {RG[gk]} photos of {E(n)}">{pic}<span class="rgn"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>{RG[gk]} photos</span></button>'
        aid=f' id="dome-{gk}"' if gk else ''
        c+=f'<article class="room"{aid}><div class="im">{pic}</div><div class="bd"><h3>{n}</h3><p>{d}</p><div class="meta"><span>{g}</span><span>{u}</span></div><div class="ft">{tag}<a class="btn" href="{book}">{label}</a></div></div></article>'
    return f'<div class="rail" id="{i}">{c}</div>'
ROOMTAG='Heated'

def days(i,D,c1='var(--warm)',c2='var(--sky)'):
    return f'<div class="rail" id="{i}">'+''.join(f'<div class="day" style="--h1:{c1};--h2:{c2}"><span class="t num">{t}</span><h3>{h}</h3><p>{p}</p></div>' for t,h,p in D)+'</div>'
def amen(G):return '<div class="am rv">'+''.join(f'<div><h3>{g}</h3><ul>'+''.join(f'<li>{x}</li>' for x in xs)+'</ul></div>' for g,xs in G)+'</div>'
def quotes(i,Q):return f'<div class="rail" id="{i}">'+''.join(f'<figure class="q"><span class="s" aria-label="5 stars">★★★★★</span><p>{q}</p></figure>' for q in Q)+'</div>'
def gh(G):return '<div class="gh rv">'+''.join(f'<div><span>{a}</span><b>{b}</b></div>' for a,b in G)+'</div>'
def faq(F):return '<div class="faq rv">'+''.join(f'<details><summary>{q}</summary><div class="a">'+''.join(f'<p>{p}</p>' for p in a)+'</div></details>' for q,a in F)+'</div>'
def cards(C,cls='c3'):return f'<div class="cards {cls} rv">'+''.join(f'<div><span class="k">{k}</span><h3>{h}</h3><p>{p}</p></div>' for k,h,p in C)+'</div>'
def band(k,alt,h,p,acts):return f'<section class="band" aria-label="{E(h)}"><div class="bg" data-par>{img(k,alt,sizes=FULL)}</div><div class="wrap" style="padding:0 var(--g)"><div class="rv" style="max-width:640px"><h2><span class="gt">{h}</span></h2><p class="lede">{p}</p><div class="acts">{acts}</div></div></div></section>'
def cta(h,p,acts,alt=True):return f'<section class="cta"><div class="wrap rv"><h2><span class="gt">{h}</span></h2><p class="lede">{p}</p><div class="acts">{acts}</div>'+('<p class="alt">or call <a href="tel:+919816152788">+91 98161 52788</a>, or email <a href="mailto:hello@theyolocollective.com">hello@theyolocollective.com</a></p>' if alt else '')+'</div></section>'
def sec(inner,cls='',style=''):
    st=(' style="%s"'%style) if style else ''
    return f'<section class="{cls}"{st}><div class="wrap">{inner}</div></section>'
def btn(t,u,g=False,blank=False):
    gg=' ghost' if g else '';bl=' target="_blank" rel="noopener"' if blank else ''
    return f'<a class="btn{gg}" href="{u}"{bl}>{t}</a>'
RDLINK='<p class="lede" style="font-size:16px;margin-top:22px">Driving up in winter? Check <a href="atal-tunnel-road-status.html" style="color:var(--sky)">today\'s Atal Tunnel road status</a> and live weather before you leave.</p>'
RDJAN='<p class="lede" style="font-size:16px;margin-top:12px">Coming in January? Read <a href="blog-manali-in-january.html" style="color:var(--sky)">what to expect in Manali in January</a>.</p>'
def tl(t,u):return f'<a class="tl" href="{u}">{t}</a>'
QNOTE='<p class="note">These lines are copied from the current site and have no names or source. Swap in real Google or Booking.com reviews before launch.</p>'


# ---------- share images: every page's og:image / twitter:image is its own hero photo (1200x630), so a shared link shows what the visitor sees first ----------
def ogimg(key):
    """Creates assets/images/og/<key>.jpg (1200x630 crop of the hero photo) and returns its absolute URL."""
    d=f'{O}/assets/images/og';os.makedirs(d,exist_ok=True);out=f'{d}/{key}.jpg';src=f'{O}/{IMGREL}/{key}.jpg'
    if (not os.path.exists(out) or os.path.getmtime(out)<os.path.getmtime(src)) and os.path.exists(src):
        from PIL import ImageOps
        im=ImageOps.fit(Image.open(src).convert('RGB'),(1200,630),method=Image.LANCZOS,centering=(0.5,0.45));q=82
        im.save(out,'JPEG',quality=q,optimize=True,progressive=True)
        while os.path.getsize(out)>200*1024 and q>55:q-=6;im.save(out,'JPEG',quality=q,optimize=True,progressive=True)
    return 'https://theyolocollective.com/assets/images/og/'+key+'.jpg'
HERO_RE=[re.compile(r'<section class="ph[^"]*"[^>]*>\s*<div class="bg" data-par><img src="[^"]*/([A-Za-z0-9_\-]+)\.jpg'),re.compile(r'<img src="[^"]*/([A-Za-z0-9_\-]+)\.jpg[^>]*data-i="hero"')]
def og_pass():
    n=0
    for u in re.findall(r'<loc>https://theyolocollective.com/([^<]*)</loc>',open(R+'/sitemap.xml').read()):
        f=u or 'index.html';p=f'{O}/{f}'
        if not os.path.exists(p):continue
        s=open(p).read();m=next((x.search(s) for x in HERO_RE if x.search(s)),None)
        if not m:continue
        url=ogimg(m.group(1))
        t=re.sub(r'(<meta\s+(?:property|name)="(?:og|twitter):image"\s+content=")[^"]*','\\g<1>'+url,s)
        if 'name="twitter:image"' not in t and 'property="twitter:image"' not in t:t=re.sub(r'(<meta\s+property="og:image"[^>]*>)',r'\1<meta name="twitter:image" content="'+url+'">',t,1)
        if 'og:image:width' not in t:t=re.sub(r'(<meta\s+property="og:image"[^>]*>)',r'\1<meta property="og:image:width" content="1200" /><meta property="og:image:height" content="630" />',t,1)
        if t!=s:open(p,'w').write(t);n+=1
    print('share images set on',n,'pages')
import glob
for f in sorted(glob.glob(S+'/p_*.py')):exec(open(f).read())
# One homepage address and one Organization (plan S5, S6): links go to /, and every page points to the homepage's full entry by @id
ORGID='https://theyolocollective.com/#organization'
ORGREF={'@type':'Organization','@id':ORGID,'name':'The YOLO Collective','url':'https://theyolocollective.com/'}
def _org(n,full):
    if isinstance(n,list):return [_org(x,full) for x in n]
    if not isinstance(n,dict):return n
    if n.get('@type')=='Organization' and n.get('name')=='The YOLO Collective' and not (full and n.get('@id')==ORGID):return dict(ORGREF)
    n={k:_org(v,full) for k,v in n.items()}
    if n.get('url')=='https://theyolocollective.com':n['url']+='/'
    return n
def home_pass():
    for p in glob.glob(O+'/*.html'):
        s=open(p).read()
        if TRK not in s:continue  # old logo and poster sheets are not part of the site
        full=os.path.basename(p)=='index.html'
        t=LD_RE.sub(lambda m:'<script type="application/ld+json">'+json.dumps(_org(json.loads(m.group(1)),full),ensure_ascii=False)+'</script>',s)
        t=t.replace('href="index.html#','href="/#').replace('href="index.html"','href="/"')
        if t!=s:open(p,'w').write(t)
# sitemap.xml is written here (plan S7). A page gets a new date only when the words on it change: tools/v2/sitemap-dates.json keeps a fingerprint per page.
def sitemap_pass():
    import hashlib,datetime
    PRIO={'index.html':'1.0','manali.html':'0.9','kasol.html':'0.9','jispa.html':'0.9','franchise.html':'0.6','work-with-us.html':'0.6',
     **dict.fromkeys(['atal-tunnel-road-status.html','about.html','social.html','homes-manali.html','homes-hub.html','outdoors.html','experience.html','experience-lahaul-winter.html','experience-winter-spiti.html','experience-spiti-circuit.html'],'0.8')}
    today=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5,minutes=30))).strftime('%Y-%m-%d')
    f=S+'/sitemap-dates.json';old=json.load(open(f)) if os.path.exists(f) else {};new={}
    for p in sorted(glob.glob(O+'/*.html')):
        n=os.path.basename(p);s=open(p).read()
        if TRK not in s or n=='404.html' or re.search(r'<meta[^>]*name="robots"[^>]*noindex',s):continue
        t=re.search(r'<title>(.*?)</title>',s,re.S).group(1)+(re.search(r'<meta\s+name="description"\s+content="([^"]*)"',s) or [0,''])[1]
        m=re.sub(r'<(script|style)\b.*?</\1>','',s[s.index('<main'):s.index('</main>')],flags=re.S)
        h=hashlib.sha256(re.sub(r'\s+',' ',t+re.sub(r'<[^>]+>',' ',m)).encode()).hexdigest()[:12]
        o=old.get(n);new[n]={'hash':h,'date':o['date'] if o and o['hash'] in (h,'') else today}
        if n==RS_FN:new[n]['date']=max(new[n]['date'],RS['updated'][:10])  # the road board updates itself
    json.dump(new,open(f,'w'),indent=1);open(f,'a').write('\n')
    order=sorted(new,key=lambda n:(-float(PRIO.get(n,'0.7')),n))
    x='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for n in order:
        x+=f"    <url>\n        <loc>https://theyolocollective.com/{'' if n=='index.html' else n}</loc>\n        <lastmod>{new[n]['date']}</lastmod>\n"+('        <changefreq>daily</changefreq>\n' if n==RS_FN else '')+f"        <priority>{PRIO.get(n,'0.7')}</priority>\n    </url>\n"
    open(O+'/sitemap.xml','w').write(x+'</urlset>\n')
    print('sitemap:',len(new),'pages; new date:',[n for n in new if new[n]['date']!=(old.get(n) or {}).get('date')])
if PROD:sitemap_pass();og_pass();home_pass()
print('built',sorted(os.listdir(O)))
