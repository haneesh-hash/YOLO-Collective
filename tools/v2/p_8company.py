# ---------------- FRANCHISE ----------------
b=hero('j_campus_sun','YOLO Outdoors domes in fresh snow with the sun over the valley, Jispa','Franchise','Your property. Our blueprint.',
 'Partner with The YOLO Collective and open a stay built on a proven mountain hospitality model.',
 facts(('Properties','10+'),('Years of expertise','7'),('Guests hosted','70,000+'),('Brands','3'))+'<div class="acts">'+btn('Start the conversation','mailto:partnerships@theyolocollective.com')+btn('WhatsApp us',WA+'?text=Hi%20YOLO%2C%20I%27d%20like%20to%20talk%20about%20a%20franchise.',True,True)+'</div>',crumb=crumb(('Home','index.html'),('Franchise',None)))
b+=sec('<div class="split"><div class="rv"><p class="eyebrow">Partnership</p><h2><span class="gt">A proven concept</span></h2><p class="big" style="margin-top:22px">Not a hotel chain. A curated movement of stays that are social, intimate and rooted in extraordinary places.</p><p>Joining the network gives you a brand, a design language, systems and a community of guests that already know and trust YOLO.</p></div><div class="im rv">'+img('j_campus','Domes and cottages at YOLO Outdoors after snowfall')+'</div></div>')
b+=sec(sh('What you get')+cards([('Branding','Brand identity','The YOLO Collective name, visual identity and a marketing playbook from a team that has lived the mountains since day one.'),('Systems','Design and technology','Architectural blueprints, interior moodboards and an integrated property management system.'),('Scale','Growth strategy','We scout locations together, plan revenue together and grow together. A partnership, not a licence.'),('Community','The YOLO community','Access to 70,000+ guests, partner properties and a network of hosts across the Himalayas.')],'c4'),cls='tight')
b+=sec(sh('How it works','Four steps from the first conversation to your first guest.')+cards([('01','Let’s connect','Send us a message. An honest conversation about whether we are the right fit, no pitch decks.'),('02','Scout and design','We visit the site together, evaluate it and start shaping your property’s identity.'),('03','Build','Our design and operations team guide you through every stage of the build.'),('04','Launch and grow','We run the marketing launch. You welcome your first guests.')],'c4'),cls='tight')
b+=cta('Ready to build?','Let’s build something the Himalayas will remember.',btn('Email partnerships','mailto:partnerships@theyolocollective.com')+btn('WhatsApp us',WA,True,True),False)
page('franchise.html','Franchise with The YOLO Collective','Partner with The YOLO Collective to open a mountain stay.','franchise',b)

# ---------------- WORK WITH US ----------------
ws=mainfile('work-with-us.html');JOBS=[]
for code,title,loc in re.findall(r'(?s)slab-top-left">(.*?)</div>\s*<h2 class="slab-title">(.*?)</h2>\s*<div class="slab-bottom">(.*?)</div>',ws):
    m=re.search(r"(?s)'"+re.escape(code)+r"':\s*\{\s*summary:\s*'((?:[^'\\]|\\.)*)',\s*requirements:\s*\[(.*?)\]",ws)
    summ=req=None
    if m:
        dec=lambda x:re.sub(r'\\u([0-9a-fA-F]{4})',lambda q:chr(int(q.group(1),16)),x.replace("\\'","'").replace('\\"','"'))
        summ=dec(m.group(1));req=[dec(x) for x in re.findall(r"'((?:[^'\\]|\\.)*)'",m.group(2))]
    JOBS.append((code,tx(title.replace('<br>',' ')),loc.strip().title(),summ,req or []))
jb='<div class="jobs rv">'+''.join(f'<details><summary><span class="code">{E(c)}</span><h3>{E(t)}</h3><span class="loc">{E(l)}</span></summary><div class="jd"><p>{E(s or "")}</p><ul>'+''.join(f'<li>{E(x)}</li>' for x in r)+f'</ul><a class="btn" href="#apply" data-job="{E(t)} ({E(c)})">Apply for this role</a></div></details>' for c,t,l,s,r in JOBS)+'</div>'
b=hero('ladakh','A wide valley and snow peaks in Ladakh','Work with us','Live and work in the mountains',
 'Join a small team building something that matters, in some of the most beautiful places in India.','<div class="acts">'+btn('See open roles','#roles')+'</div>',True,crumb(('Home','index.html'),('Work with us',None)))
b+=f'<section id="roles"><div class="wrap">'+sh('Open roles',f'{len(JOBS)} roles across Jispa and Manali. Open one to read more.')+jb+'</div></section>'
EP=' data-endpoint="https://yolowebsite26.vercel.app/api/contact" data-event="job_application_submit" data-ok="Application sent. We will be in touch."' if PROD else ''
b+=sec('<div class="split" id="apply"><div class="rv"><p class="eyebrow">Apply</p><h2><span class="gt">Tell us about you</span></h2><p class="lede">Your name, a number we can reach you on, and a few lines about why the mountains. Add a link to your CV or portfolio if you have one.</p></div><div class="rv"><form class="form" id="applyForm"'+EP+'><label>Full name<input name="name" autocomplete="name" maxlength="100" required></label><label>Phone number<input name="phone" type="tel" inputmode="tel" autocomplete="tel" maxlength="30" required></label><label>Message<textarea name="message" maxlength="2000" required></textarea><label class="hp" aria-hidden="true">Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label></label><button class="btn" type="submit">Send application</button><p class="msg" role="status"></p></form></div></div>',cls='tight')
page('work-with-us.html','Work with The YOLO Collective','Open roles at The YOLO Collective in Jispa and Manali.','work',b)

# ---------------- JISPA MENU ----------------
ms=mainfile('jispamenu.html');body=ms[ms.find('<body'):]
TOK=re.compile(r'(?s)class="pg-head-title">(.*?)</div>|class="pg-head-sub">(.*?)</div>|<div class="hero">(.*?)</div>\s*</div>|class="combo-title">(.*?)</div>\s*<div class="combo-price">(.*?)</div>\s*<div class="combo-desc">(.*?)</div>|class="sec-title">(.*?)</div>|class="sec-sub">(.*?)</div>|<div class="it">(.*?)</div>|class="it-d">(.*?)</div>')
chap=[];sig=[]
for m in TOK.finditer(body):
    g=m.groups()
    if g[0]:chap.append({'t':tx(g[0]),'s':'','secs':[]})
    elif g[1] and chap:chap[-1]['s']=tx(g[1])
    elif g[2]:sig.append(('Signature · '+one(r'hero-badge">(.*?)</span>',g[2]),one(r'hero-title">(.*?)</div>',g[2]),one(r'hero-price">(.*?)</div>',g[2]),one(r'hero-desc">(.*?)$',g[2])))
    elif g[3]:sig.append(('Combo',tx(re.sub(r'<span.*?</span>','',g[3])),tx(g[4]),tx(g[5])))
    elif g[6] and chap:chap[-1]['secs'].append({'t':tx(g[6]),'s':'','it':[]})
    elif g[7] and chap and chap[-1]['secs']:chap[-1]['secs'][-1]['s']=tx(g[7]).lstrip('· ')
    elif g[8] and chap and chap[-1]['secs']:
        raw=g[8];i0=raw.find('it-n">');i1=raw.find('<span class="it-p')
        n=re.sub(r'<span class="t[^"]*">.*?</span>','',raw[i0+6 if i0>=0 else 0:i1 if i1>=0 else len(raw)])
        tags=[tx(x) for x in re.findall(r'<span class="t [^"]*">(.*?)</span>',g[8])]
        pr=one(r'(?s)it-p">(.*)$',g[8])
        chap[-1]['secs'][-1]['it'].append([tx(n),tags,pr,''])
    elif g[9] and chap and chap[-1]['secs'] and chap[-1]['secs'][-1]['it']:chap[-1]['secs'][-1]['it'][-1][3]=tx(g[9])
mh=''
if sig:mh+='<div class="sig rv">'+''.join(f'<div><span class="k">{E(k)}</span><h3>{E(t)}</h3><span class="pr">{E(p)}</span><p>{E(d)}</p></div>' for k,t,p,d in sig)+'</div>'
for c in chap:
    secs=[s for s in c['secs'] if s['it']]
    if not secs:continue
    mh+=f'<div class="rv" style="margin:12px 0 30px"><p class="eyebrow">{E(c["s"])}</p><h2><span class="gt">{E(c["t"])}</span></h2></div><div class="mcols">'
    for s in secs:
        mh+=f'<div class="menu-sec rv"><h3>{E(s["t"])}<small>{E(s["s"])}</small></h3>'+''.join(f'<div class="mi"><b>{E(n)}'+''.join(f'<span class="tg">{E(t)}</span>' for t in tg)+f'</b><span class="pr">{E(p)}</span>'+(f'<p>{E(d)}</p>' if d else '')+'</div>' for n,tg,p,d in s['it'])+'</div>'
    mh+='</div>'
NITEMS=sum(len(s['it']) for c in chap for s in c['secs'])
b=hero('warm1','Inside a dome at night with warm light','YOLO Outdoors · Jispa','The kitchen at 3,200 m',
 'Himachali thalis, mountain breakfasts, valley trout and sea-buckthorn tea, cooked fresh in camp. Prices in rupees. All dishes are shareable.','<div class="acts">'+btn('Book a dome','outdoors.html#book')+btn('Back to Outdoors','outdoors.html',True)+'</div>',True,crumb(('Home','index.html'),('Outdoors','outdoors.html'),('Menu',None)))
b+=sec(mh)
page('jispamenu.html','Menu · YOLO Outdoors, Jispa','The food menu at YOLO Outdoors, Jispa.','outdoors',b,'outdoors.html#book')
print('menu items',NITEMS,'signature',len(sig),'jobs',len(JOBS))
