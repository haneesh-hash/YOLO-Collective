# ---------------- the 12 experience detail pages, converted from the live markup ----------------
def tx(x):return html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',x or ''))).strip().replace(' ,',',').replace(' .','.')
def one(pat,s):
    m=re.search(pat,s,re.S);return tx(m.group(1)) if m else ''
EXBY={e['link']:e for e in EXD}
SC={'The Lake Above the Clouds': 'The lake above the clouds', 'Route Breakdown': 'Route breakdown', 'Why This Hike': 'Why this hike', 'Packing Checklist': 'Packing checklist', 'Book Your Bhrigu Lake Hike': 'Book your Bhrigu Lake hike', 'The Mountain the Valley Kept Secret': 'The mountain the valley kept secret', 'Gonbo Rangjon — What You Need to Know': 'Gonbo Rangjon: what you need to know', 'Your Day with the Sacred Peak': 'Your day with the sacred peak', 'What Makes Gumbok Rangan Unmissable': 'What makes Gumbok Rangan unmissable', 'Important Notes': 'Important notes', 'Stand at the Foot of Gonbo Rangjon': 'Stand at the foot of Gonbo Rangjon', 'The Crossing': 'The crossing', 'Trek Facts': 'Trek facts', 'What You Will See': 'What you will see', 'Plan Your Hampta Pass Trek': 'Plan your Hampta Pass trek', 'The Route': 'The route', 'Plan Your Ladakh Circuit': 'Plan your Ladakh circuit', 'Plan Your Ladakh Expedition': 'Plan your Ladakh expedition', 'The Drive': 'The drive', 'Route Guide': 'Route guide', 'Plan Your Drive': 'Plan your drive', 'Feel the Rush': 'Feel the rush', 'Your Rafting Day': 'Your rafting day', 'Why This Experience': 'Why this experience', 'What to Bring': 'What to bring', 'Book Your Rafting Adventure': 'Book your rafting adventure', 'Where Two Worlds Meet': 'Where two worlds meet', 'What Makes It Special': 'What makes it special', 'Plan Your Rohtang Trip': 'Plan your Rohtang trip', 'The Gateway to Zanskar': 'The gateway to Zanskar', 'Plan Your Shinku La Trip': 'Plan your Shinku La trip', 'The Adventure Hub': 'The adventure hub', 'Activity Menu': 'Activity menu', 'Plan Your Solang Valley Day': 'Plan your Solang Valley day', 'Two Lakes, One Day': 'Two lakes, one day', 'Plan Your Twin Lakes Trip': 'Plan your Twin Lakes trip', 'Plan Your Zanskar Expedition': 'Plan your Zanskar expedition', 'Shooting the Milky Way': 'Shooting the Milky Way'}
def sc(h):return SC.get(h.strip(),h)
def exp_detail(fn):
    s=mainfile(fn)
    if not s:return False
    e=EXBY.get(fn,{});k=EXIMG.get(os.path.basename(e.get('image','')),'exp_hero')
    title=one(r'exp-detail-hero__title">(.*?)</h1>',s);eb=one(r'exp-detail-hero__eyebrow">(.*?)</p>',s);sub=one(r'exp-detail-hero__subtitle">(.*?)</p>',s)
    F=[(tx(a),tx(b)) for a,b in re.findall(r'exp-fact__label">(.*?)</span>\s*<span class="exp-fact__value">(.*?)</span>',s,re.S)]
    dest=re.search(r'experience-destination-link.*?<a href="([a-z-]+\.html)"[^>]*>(.*?)</a>',s,re.S)
    dest_u,dest_n=(dest.group(1),tx(dest.group(2))) if dest else ('experience.html','Experiences')
    out=hero(k,title,eb+(' · '+dest_n if dest_n and dest_n!='Experiences' else ''),title,sub,facts(*F[:4]) if F else '',crumb=crumb(('Home','index.html'),('Experiences','experience.html'),(title.split(' — ')[0],None)),wx=('60%','60%'))
    secs=re.findall(r'(?s)<section class="mj-section[^"]*">(.*?)(?=<section|<!-- FOOTER|<footer)',s)
    for sx in secs:
        if 'mj-final-cta' in sx[:200]:continue
        se=one(r'mj-eyebrow">(.*?)</p>',sx);sh2=one(r'mj-heading">(.*?)</h2>',sx);sh2=sc(tx(sh2)) if sh2 else sh2
        paras=[tx(p) for p in re.findall(r'(?s)<p class="mj-body"[^>]*>(.*?)</p>',sx) if tx(p)]
        hl=[tx(x) for x in re.findall(r'(?s)exp-highlight__text">(.*?)</span>',sx)]
        days=[(tx(a),tx(b),tx(c)) for a,b,c in re.findall(r'(?s)exp-day__num">(.*?)</span>\s*<span class="exp-day__name">(.*?)</span>.*?exp-day__body">(.*?)</div>',sx)]
        groups=[]
        for g in re.split(r'<div class="exp-packing__group">',sx)[1:]:
            gt=one(r'exp-packing__group-title">(.*?)</h3>',g);it=[tx(x) for x in re.findall(r'(?s)exp-pack-item">(.*?)</div>',g)]
            if it:groups.append((gt,it))
        bt=[(tx(a),tx(b)) for a,b in re.findall(r'(?s)exp-best-time__label">(.*?)</span>\s*<p class="exp-best-time__text">(.*?)</p>',sx)]
        inner=''
        if paras and not (hl or days or groups):
            inner='<div class="split" style="align-items:start"><div class="rv">'+(f'<p class="eyebrow">{E(se)}</p>' if se else '')+f'<h2><span class="gt">{E(sh2)}</span></h2></div><div class="rv">'+''.join(f'<p style="color:var(--dim)'+(';margin-top:16px' if i else '')+f'">{E(p)}</p>' for i,p in enumerate(paras))+'</div></div>'
        else:
            inner=sh(E(sh2),' '.join(E(p) for p in paras),eb=E(se))
            if hl:inner+='<ul class="ticks rv" style="max-width:860px">'+''.join(f'<li>{E(x)}</li>' for x in hl)+'</ul>'
            if days:inner+='<div class="faq rv">'+''.join(f'<details{" open" if i==0 else ""}><summary><span class="dn">{E(a)}</span><span class="t2">{E(b)}</span></summary><div class="a"><p>{E(c)}</p></div></details>' for i,(a,b,c) in enumerate(days))+'</div>'
            if groups:inner+=amen([(E(a),[E(x) for x in b]) for a,b in groups])
            if bt:inner+=cards([('When to go',E(a),E(b)) for a,b in bt])
        if not se and not sh2 and bt and not paras:inner=sh('Best time to go')+cards([('When to go',E(a),E(b)) for a,b in bt])
        out+=sec(inner,cls='tight' if out.count('<section')>1 else '')
    if fn in GUIDES:u,t,d=GUIDES[fn];out+=sec(f'<p class="lede">{d} {tl(t+" →",u)}</p>',cls='tight')
    if fn in EXFAQ:out+=sec(sh('Questions people ask',eb='FAQ')+faq(EXFAQ[fn]),cls='tight')
    ctah=one(r'(?s)mj-final-cta.*?mj-heading">(.*?)</h2>',s) or 'Plan it with us';ctah=sc(tx(ctah))
    wa=WA+'?text='+re.sub(r'\s','%20',E(f"Hi YOLO, I'd like to plan: {title}").replace('&#x27;','%27'))
    out+=cta(E(ctah),'Tell us your dates and group size. We arrange the guide, the transport and the plan, and reply on WhatsApp within the day.',btn('Plan on WhatsApp',wa,False,True)+btn('Where to stay',dest_u if dest_u!='experience.html' else 'index.html#stays',True))
    desc=re.search(r'<meta\s+name="description"\s+content="([^"]*)"',s)
    page(fn,title,desc.group(1) if desc else sub,'experience',out,'index.html#book',plan=wa)
    return True
# Extra FAQs answering the questions Search Console shows people typing (growth log: docs/growth-log.md). Facts only from the page itself.
# Journal road guides (p_95posts.py) linked from the matching experience pages
GUIDES={'experience-shinku-la.html':('blog-manali-to-shinku-la.html','Read the Manali to Shinku La road guide','Driving yourself? Distances, opening months, permits and altitude tips are in our full guide.'),
 'experience-gompa.html':('blog-manali-to-shinku-la.html','Read the Manali to Shinku La road guide','Gonbo Rangjon is about 18 km beyond Shinku La. The route, distances and road conditions are in our full guide.'),
 'experience-solang.html':('blog-manali-snow-guide.html','Where to see snow near Manali','Coming in winter?')}
EXFAQ={'experience-gompa.html':[
 ('Where is Gumbok Rangan?',['Gumbok Rangan (also spelt Gonbo Rangjon) stands in the Lungnak Valley of Ladakh, part of the greater Zanskar Range. It is reached from Jispa in Lahaul by driving north along the Manali–Leh Highway past Darcha and then turning into the Lungnak Valley.']),
 ('How high is Gumbok Rangan?',['The summit is 5,520 m (18,110 ft); the valley floor at its base is about 4,500 m. It stands alone as a single spire above the flat valley floor, which is why it looks so dramatic: there is no connected ridge around it.']),
 ('How far is Gumbok Rangan from Jispa?',['About 63 km by road. The drive takes about three and a half hours each way (we leave at 6:00 AM and reach the first viewpoint around 9:30 AM), because parts of the Lungnak Valley road are an unpaved jeep track.']),
 ('How do you get to Gumbok Rangan from Jispa?',['It is a full-day trip. We leave Jispa at 6:00 AM, drive past Darcha into the Lungnak Valley, see the peak by about 9:30 AM, walk the 3–4 km base circuit, have lunch by the river and are back at the domes by about 5:00 PM.']),
 ('Can you climb Gumbok Rangan?',['No. The mountain is sacred to the Buddhist communities of the Lungnak and Zanskar valleys. Visitors walk the flat base circuit clockwise past mani walls and prayer flags; climbing is disrespectful and dangerous.']),
 ('When is the best time to visit Gumbok Rangan?',['June to October, once the snowmelt is complete and the Lungnak Valley road is open. July and August have the most reliable roads; September has the clearest air.']),
 ('Do you need a permit to see Gumbok Rangan?',['No Inner Line Permit is needed for this section of the Lungnak Valley. Check current road conditions with us before you go.']),
 ('Where should you stay to visit Gumbok Rangan?',['Stay at least two nights at YOLO Outdoors in Jispa (3,200m) first to acclimatise, then do the trip as a day out from your dome.']),
]}
EXTRA_LD.update({fn:{'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':' '.join(a)}} for q,a in F]} for fn,F in EXFAQ.items()})
EXDONE=[]
for e in EXD:
    fn=e['link']
    if 'stargazing' in fn:continue
    if PROD or True:
        if exp_detail(fn):EXDONE.append(fn)
