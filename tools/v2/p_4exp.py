EXD=json.load(open(R+'/data/experiences.json'));EXD=EXD if isinstance(EXD,list) else list(EXD.values())[0]
for _e in EXD:
    for _k,_v in list(_e.items()):
        if isinstance(_v,str):
            for _a,_b in FIXES:_v=_v.replace(_a,_b)
            _e[_k]=_v
EXIMG={'nubra.webp':'nubra','zanskar.JPG':'zanskar','yolo--2.jpg':'yolo2','domecover.JPG':'domecover','IMG_3238.webp':'blog_hero','IMG_3241.webp':'winter','IMG_3684.webp':'winter','raftingblog.jpg':'rafting','IMG_3221.webp':'homes_valley','hampta.webp':'hampta','IMG_3682.webp':'homes_valley','IMG_3230.webp':'exp_hero','IMG_3229.webp':'night','j_snowriver.jpg':'j_snowriver','wall9.jpg':'wall9'}
EXOG={e['link']:ogimg(EXIMG.get(os.path.basename(e['image']),'exp_hero')) if PROD else '' for e in EXD}
CAT={'winter':'Winter','expedition':'Expeditions','daytrip':'Drives and day trips','trek':'Treks','adventure':'Adventure','culture':'Culture'}
def exlink(l):return l if PROD or 'stargazing' in l else 'https://theyolocollective.com/'+l
items=''
for e in EXD:
    k=EXIMG.get(os.path.basename(e['image']),'valley');t=e['title'].replace(' — ',': ')
    items+=f'''<a href="{exlink(e['link'])}" data-cat="{e['filterTag']}" data-season="{E(e['season'])}"><div class="im">{img(k,t,sizes=CARD)}<span class="chip">{CAT.get(e['filterTag'],'')}</span></div><div class="bd"><span class="m"><span>{E(e['duration'])}</span><span>{E(e['difficulty'])}</span><span>{E(e['season'])}</span><span>{E(e.get('altitude',''))}</span></span><span class="pr" style="display:block;margin:6px 0 2px;font-weight:600">{E(e.get('price',''))}</span><h3>{E(t)}</h3><p>{E(e['excerpt'])}</p><span class="go2">See the experience →</span></div></a>'''
fb='<div class="fbar rv" data-filter="exl" data-count="excnt" data-one="experience" data-many="experiences"><div class="chips"><button aria-pressed="true" data-c="all">All</button>'+''.join(f'<button aria-pressed="false" data-c="{k}">{v}</button>' for k,v in CAT.items())+'</div><span class="sp"></span><label><span class="vh">Month</span><select><option value="-1">Any month</option>'+''.join(f'<option value="{i}">{m}</option>' for i,m in enumerate(['January','February','March','April','May','June','July','August','September','October','November','December']))+'</select></label></div>'
b=hero('exp_hero','A lit camp below a sharp peak at night','Experiences','Go deeper into the mountains',
 'From an afternoon on the Beas to ten days across Ladakh. Every trip starts and ends at a YOLO stay, with local guides.',
 facts(('Experiences',str(len(EXD))),('Highest point','5,359 m'),('Longest','10 days'),('Included','Stargazing at Jispa')),crumb=crumb(('Home','index.html'),('Experiences',None)),wx=('50%','70%'))
b+=sec(sh('Find your experience','Filter by type, or pick the month you are travelling.')+fb+'<p class="cnt" id="excnt" aria-live="polite"></p><div class="lc" id="exl">'+items+'</div><p class="note">Only the stargazing page is part of this sample; the other cards link to the live site. On the live site, Twin Lakes, Shinku La, Rohtang, Solang, Bhrigu Lake, the gompa and stargazing all use photos of dome interiors, so this sample swaps in general mountain shots. Real photos of each place are needed.</p>')
b+=sec(sh('Private and group trips','Travelling with friends, a team or someone special? Tell us the dates and we plan around you.')+cards([('Groups of 8 or more','Private departures','Any trip on this page can run as a private departure for your group, with your own vehicles and dates.'),('For two','Made for couples','The domes are built for two: a king bed, a glass ceiling and a river outside. Add a dome night to any trip.'),('Teams','Offsites in the mountains','Plan a team retreat at YOLO Outdoors in Jispa or in Manali, with drives and activities from this list.')]),cls='tight')
PL=[('jispa.html','jispa_hero','Jispa','Guide · Lahaul'),('manali.html','hadimba','Manali','Guide · Kullu valley'),('kasol.html','kasol_river','Kasol','Guide · Parvati valley'),('blog.html','blog_hero','Journal','Stories and road notes')]
b+=sec(sh('Places and stories','Guides to the valleys we know best, and notes from the road.')+'<div class="pl rv">'+''.join(f'<a href="{u}">{img(k,"",sizes="(min-width:900px) 25vw, 50vw")}<span><b>{n}</b><small>{d}</small></span></a>' for u,k,n,d in PL)+'</div>',cls='tight')
b+=cta('Tell us what calls to you','Share your dates and what excites you. We handle guides, transport and the plan.',btn('Plan on WhatsApp',WA+'?text=Hi%20YOLO%2C%20I%27d%20like%20help%20planning%20an%20experience.',False,True)+btn('Where to stay','index.html#stays',True))
EXTRA_LD['experience.html']=[{'@context':'https://schema.org','@type':'ItemList','name':'YOLO Experiences','itemListElement':[{'@type':'ListItem','position':i+1,'name':e['title'],'url':'https://theyolocollective.com/'+e['link']} for i,e in enumerate(EXD)]},{'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':'https://theyolocollective.com/'},{'@type':'ListItem','position':2,'name':'Experiences','item':'https://theyolocollective.com/experience.html'}]}]
page('experience.html','Experiences: treks, passes and expeditions from Manali and Jispa','Day trips, treks, rafting and Ladakh expeditions, led by local guides.','experience',b,plan=wtext("Hi YOLO, I'd like help planning an experience."))

# ---------------- STARGAZING ----------------
b=hero('night','The Milky Way over a mountain ridge','Experience · Jispa','Under the Bhaga sky',
 'At 3,200 metres there are no streetlights between you and the Milky Way. Stargazing is part of every dome stay.',
 facts(('When','Every evening'),('Effort','None'),('Season','May to November'),('Price','Included')),crumb=crumb(('Home','index.html'),('Experiences','experience.html'),('Stargazing',None)),wx=('50%','40%'))
b+=sec('<div class="split"><div class="rv"><p class="eyebrow">Overview</p><h2><span class="gt">How dark dark really is</span></h2><p class="big" style="margin-top:22px">Thin, dry air. No light pollution. A sky that is clear most nights.</p><p>This isn’t a tour. After dinner, step outside your dome, look up, and let the sky do the rest. We bring the tea, the quilts and the map.</p></div><div class="rv"><h3 style="margin-bottom:18px">What’s included</h3><ul class="ticks"><li>Time set aside every evening, guided or on your own</li><li>A sky tour: Scorpius, Sagittarius, Cassiopeia and the core of the Milky Way</li><li>A printed sky map for Jispa’s latitude and season</li><li>Tips for night photos on a phone or a camera</li><li>Hot kahwa or ginger tea brought to your dome</li><li>Quilts, camp chairs and seats by the river</li><li>Alerts for the Perseid (Aug 11–13) and Geminid (Dec 13–14) meteor showers</li></ul></div></div>')
b+=sec(sh('When to come')+cards([('May to September','Milky Way season','The bright core of the Milky Way is up. Nights are 8–12°C, warm enough to stay out for hours.'),('October and November','The clearest skies','The core fades, the air is cleaner and the winter stars rise. Nights near 0°C.'),('Any month','New moon nights','Without the moon you can see thousands of stars. Plan your stay around a new moon.')]),cls='tight')
b+=sec('<div class="split"><div class="rv"><p class="eyebrow">For photographers</p><h2><span class="gt">Shooting the Milky Way</span></h2><p class="lede">The riverbank gives wide, clear horizons to the south and east, where the Milky Way rises from June. A tripod is essential.</p></div><div class="code rv"><div><span>Mode</span>Manual</div><div><span>Aperture</span>f/1.8 to f/2.8</div><div><span>Shutter</span>20–25 s (500 ÷ focal length)</div><div><span>ISO</span>1600–3200</div><div><span>Focus</span>Manual, infinity, check on a bright star</div><div><span>Phone</span>Night mode with RAW</div></div></div>',cls='tight')
b+=sec(sh('Before you step outside')+cards([('Your eyes','Screens off by 9 PM','Phone screens ruin night vision. Your eyes need 30–40 minutes to adjust. Use a red torch.'),('Altitude','Arrive a day early','Spend a night in Manali first, and keep your first evening at Jispa gentle.'),('Signal','You can still share it','Airtel and Jio work here, and there is satellite internet on site.')]),cls='tight')
EXTRA_LD['experience-stargazing.html']=[{'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':'https://theyolocollective.com/'},{'@type':'ListItem','position':2,'name':'Experiences','item':'https://theyolocollective.com/experience.html'},{'@type':'ListItem','position':3,'name':'Stargazing at Jispa','item':'https://theyolocollective.com/experience-stargazing.html'}]}]
b+=sec('<p class="lede">Want to sleep under it? '+tl('Which glass dome to pick →','blog-glass-domes-near-manali.html')+'</p>',cls='tight')
b+=cta('Book your night under the stars','Stargazing comes with every dome stay. Pick dates near a new moon for the darkest sky.',btn('Book a dome','outdoors.html#book')+btn('About Jispa','jispa.html',True))
page('experience-stargazing.html','Stargazing at Jispa: the Milky Way from YOLO Outdoors','Stargazing is included with every dome stay at 3,200 m in Jispa.','experience',b,'outdoors.html#book')

# ---------------- JOURNAL ----------------
BL=json.load(open(R+'/data/blogs.json'));BL=BL if isinstance(BL,list) else list(BL.values())[0]
BIMG={'winterlahaul.JPG':'winter','malana.jpg':'malana','nubra.jpg':'nubra','IMG_3238.webp':'dusk'}
BIMG.update({'v2/blog_hero.jpg':'blog_hero','v2/winter.jpg':'winter','v2/hampta.jpg':'hampta','v2/ladakh.jpg':'ladakh','v2/j_riverdomes.jpg':'j_riverdomes','v2/oldmanali.jpg':'oldmanali','v2/atal.jpg':'atal','v2/zanskar.jpg':'zanskar','v2/rohtang_top.jpg':'rohtang_top'})  # posts with their own page
FALL=['oldmanali','deck','night','kasol','homes_valley','exp_hero','dusk','nubra','social_wall','zanskar','hampta','tech','yolo2','rafting']
cats=[];bi='';PJ=[]
for i,p in enumerate(BL):
    k=BIMG.get('/'.join(p['image'].split('/')[-2:])) or BIMG.get(os.path.basename(p['image']))or FALL[i%len(FALL)];c=p['category']
    if c not in cats:cats.append(c)
    feat=' class="feat"' if i==0 else ''
    body=p.get('body') or []
    if isinstance(body,str):
        try:body=json.loads(body)
        except Exception:body=[body]
    if p.get('page'):  # standalone post page (p_95posts.py): link to it, keep it out of the in-page reader
        bi+=f'''<a href="{E(p['page'])}"{feat} data-cat="{E(c)}"><div class="im">{img(k,p.get('imageAlt') or p['title'],sizes=FEATC if i==0 else CARD)}<span class="chip">{E(c)}</span></div><div class="bd"><span class="m"><span>{E(p['date'])}</span><span>{E(p['readTime'])}</span></span><h3>{E(p['title'])}</h3><p>{E(p['excerpt'][:170])}…</p><span class="go2">Read →</span></div></a>'''
        continue
    PJ.append({'id':p['id'],'title':p['title'],'category':c,'date':p['date'],'readTime':p['readTime'],'img':(srcset(k),f'{IMGREL}/{k}.webp')[1],'alt':p.get('imageAlt') or p['title'],'body':body})
    bi+=f'''<a href="#story-{E(str(p['id']))}" data-id="{E(str(p['id']))}"{feat} data-cat="{E(c)}"><div class="im">{img(k,p.get('imageAlt') or p['title'],sizes=FEATC if i==0 else CARD)}<span class="chip">{E(c)}</span></div><div class="bd"><span class="m"><span>{E(p['date'])}</span><span>{E(p['readTime'])}</span></span><h3>{E(p['title'])}</h3><p>{E(p['excerpt'][:170])}…</p><span class="go2">Read →</span></div></a>'''
fb='<div class="fbar rv" data-filter="bl" data-count="blcnt" data-one="story" data-many="stories"><button aria-pressed="true" data-c="all">All</button>'+''.join(f'<button aria-pressed="false" data-c="{E(c)}">{E(c)}</button>' for c in cats)+'</div>'
b=hero('blog_hero','A jeep on a high mountain road under bare peaks','Journal','Stories from the mountains',
 'Guides, field notes and honest advice from the people who live and work in these valleys.','',True,crumb(('Home','index.html'),('Journal',None)),('70%','60%'))
b+=sec(fb+'<h2 style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">All stories</h2><p class="cnt" id="blcnt" aria-live="polite"></p><div class="lc" id="bl">'+bi+'</div><script type="application/json" id="posts">'+json.dumps(PJ,ensure_ascii=False).replace('</','<\\/')+'</script><p class="note">Most stock photos on the live blog come from Pexels, so this sample uses your own photos instead. In the live blog data, 10 posts link to the booking page instead of an article, and 5 have no link at all.</p>')
b+=cta('Read it, then go','Every guide here starts at one of our stays.',btn('Book a stay','index.html#book')+btn('Experiences','experience.html',True))
page('blog.html','Journal: stories and guides from the Himalayas','Guides and stories about Jispa, Manali, Kasol and the high passes.','blog',b)
