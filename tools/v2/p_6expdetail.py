# ---------------- the 12 experience detail pages, converted from the live markup ----------------
def tx(x):return html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',x or ''))).strip().replace(' ,',',').replace(' .','.')
def one(pat,s):
    m=re.search(pat,s,re.S);return tx(m.group(1)) if m else ''
EXBY={e['link']:e for e in EXD}
SC={'The Lake Above the Clouds': 'The lake above the clouds', 'Route Breakdown': 'Route breakdown', 'Why This Hike': 'Why this hike', 'Packing Checklist': 'Packing checklist', 'Book Your Bhrigu Lake Hike': 'Book your Bhrigu Lake hike', 'The Mountain the Valley Kept Secret': 'The mountain the valley kept secret', 'Gonbo Rangjon — What You Need to Know': 'Gonbo Rangjon: what you need to know', 'Your Day with the Sacred Peak': 'Your day with the sacred peak', 'What Makes Gumbok Rangan Unmissable': 'What makes Gumbok Rangan unmissable', 'Important Notes': 'Important notes', 'Stand at the Foot of Gonbo Rangjon': 'Stand at the foot of Gonbo Rangjon', 'The Crossing': 'The crossing', 'Trek Facts': 'Trek facts', 'What You Will See': 'What you will see', 'Plan Your Hampta Pass Trek': 'Plan your Hampta Pass trek', 'The Route': 'The route', 'Plan Your Ladakh Circuit': 'Plan your Ladakh circuit', 'Plan Your Ladakh Expedition': 'Plan your Ladakh expedition', 'The Drive': 'The drive', 'Route Guide': 'Route guide', 'Plan Your Drive': 'Plan your drive', 'Feel the Rush': 'Feel the rush', 'Your Rafting Day': 'Your rafting day', 'Why This Experience': 'Why this experience', 'What to Bring': 'What to bring', 'Book Your Rafting Adventure': 'Book your rafting adventure', 'Where Two Worlds Meet': 'Where two worlds meet', 'What Makes It Special': 'What makes it special', 'Plan Your Rohtang Trip': 'Plan your Rohtang trip', 'The Gateway to Zanskar': 'The gateway to Zanskar', 'Plan Your Shinku La Trip': 'Plan your Shinku La trip', 'The Adventure Hub': 'The adventure hub', 'Activity Menu': 'Activity menu', 'Plan Your Solang Valley Day': 'Plan your Solang Valley day', 'Two Lakes, One Day': 'Two lakes, one day', 'Plan Your Twin Lakes Trip': 'Plan your Twin Lakes trip', 'Plan Your Zanskar Expedition': 'Plan your Zanskar expedition', 'Shooting the Milky Way': 'Shooting the Milky Way'}
def sc(h):return SC.get(h.strip(),h)
def bestcards(bt):
    # one "best time" note is a short paragraph, not a card in a 3-column grid (that left two empty grey columns)
    if len(bt)==1:return '<p class="lede rv" style="max-width:860px">'+E(bt[0][1])+'</p>'
    return cards([('When to go',E(a),E(b)) for a,b in bt])
# Quick answer, byline and distances shown under the hero (plan item F2)
UPD={'experience-gompa.html':('2026-12-16','16 December 2026')}
def _tb(head,rows):return '<div class="tbl rv"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
TOPCSS='<style>.qa{max-width:860px;margin:0 auto}.qa .by{font:400 13px/1.5 Inter,"Inter fb",sans-serif;color:var(--faint);margin-top:14px}.qa .tbl{overflow-x:auto;margin-top:26px;box-shadow:0 0 0 1px var(--line2)}.qa table{width:100%;border-collapse:collapse;font:400 14px/1.5 Inter,"Inter fb",sans-serif}.qa th,.qa td{padding:11px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}.qa th{color:#fff;font-weight:500;background:var(--glass)}.qa td{color:var(--dim)}</style>'
TOP={'experience-gompa.html':TOPCSS+'<div class="qa"><p class="lede">Gonbo Rangjon (Gumbok Rangan) is a sacred '+GUMBOK_M+' peak in the Lungnak valley of Zanskar, Ladakh, about 18 km beyond Shinku La, '+GUMBOK_FROM_JISPA_KM+' from Jispa and 155 km from Manali. Visit from June to October as a full-day trip from Jispa. Indian citizens need no Inner Line Permit.</p>'
  +'<p class="by">By The YOLO Collective team, Jispa and Manali · Updated '+UPD['experience-gompa.html'][1]+'</p>'
  +_tb(['To Gonbo Rangjon from','Distance','Driving time'],[['Jispa, via Darcha and Shinku La',GUMBOK_FROM_JISPA_KM,'about 3½ hours'],['Shinku La ('+SHINKU_LA_M.replace(' ','&nbsp;')+')','about 18 km','about 1 hour'],['Manali, via the Atal Tunnel and Jispa','about 155 km','6 to 7 hours']])+'</div>'}
def exp_detail(fn):
    s=mainfile(fn)
    if not s:return False
    e=EXBY.get(fn,{});k=EXIMG.get(os.path.basename(e.get('image','')),'exp_hero')
    title=one(r'exp-detail-hero__title">(.*?)</h1>',s);eb=one(r'exp-detail-hero__eyebrow">(.*?)</p>',s);sub=one(r'exp-detail-hero__subtitle">(.*?)</p>',s)
    F=[(tx(a),tx(b)) for a,b in re.findall(r'exp-fact__label">(.*?)</span>\s*<span class="exp-fact__value">(.*?)</span>',s,re.S)]
    dest=re.search(r'experience-destination-link.*?<a href="([a-z-]+\.html)"[^>]*>(.*?)</a>',s,re.S)
    dest_u,dest_n=(dest.group(1),tx(dest.group(2))) if dest else ('experience.html','Experiences')
    PURL='https://theyolocollective.com/'+fn
    XWA=WA+'?text='+quote(f'Hi YOLO, I\'m interested in "{title}" ({PURL}). Could you share dates, availability and the price for my group?',safe='')
    XACT=f'<div class="xact"><button class="btn" type="button" data-xbook>Book this trip</button><a class="btn ghost" href="{XWA}" target="_blank" rel="noopener" data-xwa>WhatsApp us</a><button class="btn ghost" type="button" data-xshare>Share</button></div>'
    out=hero(k,title,eb+(' · '+dest_n if dest_n and dest_n!='Experiences' else ''),title,sub,(facts(*F[:4]) if F else '')+XACT,crumb=crumb(('Home','index.html'),('Experiences','experience.html'),(title.split(' — ')[0],None)),wx=('60%','60%'))
    if fn in TOP:out+=sec(TOP[fn],cls='tight')
    ITIN=[]
    secs=re.findall(r'(?s)<section class="mj-section[^"]*">(.*?)(?=<section|<!-- FOOTER|<footer)',s)
    for sx in secs:
        if 'mj-final-cta' in sx[:200]:continue
        se=one(r'mj-eyebrow">(.*?)</p>',sx);sh2=one(r'mj-heading">(.*?)</h2>',sx);sh2=sc(tx(sh2)) if sh2 else sh2
        paras=[tx(p) for p in re.findall(r'(?s)<p class="mj-body"[^>]*>(.*?)</p>',sx) if tx(p)]
        hl=[(tx(a),tx(b)) for a,b in re.findall(r'(?s)exp-highlight__text">\s*(?:<strong>(.*?)</strong>)?(.*?)</(?:div|span)>',sx)]
        days=[(tx(a),tx(b),tx(c)) for a,b,c in re.findall(r'(?s)exp-day__num">(.*?)</span>\s*<span class="exp-day__name">(.*?)</span>.*?exp-day__body">(.*?)</div>',sx)]
        ITIN+=days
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
            if hl:inner+='<ul class="ticks rv" style="max-width:860px">'+''.join('<li><span>'+(f'<strong>{E(a)}.</strong> ' if a else '')+f'{E(b)}</span></li>' for a,b in hl)+'</ul>'
            if days:inner+='<div class="faq rv">'+''.join(f'<details{" open" if i==0 else ""}><summary><span class="dn">{E(a)}</span><span class="t2">{E(b)}</span></summary><div class="a"><p>{E(c)}</p></div></details>' for i,(a,b,c) in enumerate(days))+'</div>'
            if groups:inner+=amen([(E(a),[E(x) for x in b]) for a,b in groups])
            if bt:inner+=bestcards(bt)
        if not se and not sh2 and bt and not paras:inner=sh('Best time to go')+bestcards(bt)
        out+=sec(inner,cls='tight' if out.count('<section')>1 else '')
    if fn in GUIDES:u,t,d=GUIDES[fn];out+=sec(f'<p class="lede">{d} {tl(t+" →",u)}</p>',cls='tight')
    if fn in ('experience-shinku-la.html','experience-zanskar.html'):out+=sec('<p class="lede">Beyond the pass stands a lone 5,520 m peak. '+tl('See the Gonbo Rangjon day trip from Jispa →','experience-gompa.html')+'</p>',cls='tight')
    if fn in EXFAQ:out+=sec(sh('Questions people ask',eb='FAQ')+faq(EXFAQ[fn]),cls='tight')
    ctah=one(r'(?s)mj-final-cta.*?mj-heading">(.*?)</h2>',s) or 'Plan it with us';ctah=sc(tx(ctah))
    wa=XWA
    out+=cta(E(ctah),'Tell us your dates and group size. We arrange the guide, the transport and the plan, and reply on WhatsApp within the day.','<button class="btn" type="button" data-xbook>Book this trip</button>'+btn('Plan on WhatsApp',wa,True,True)+btn('Where to stay',dest_u if dest_u!='experience.html' else 'index.html#stays',True))
    EP=' data-endpoint="https://yolowebsite26.vercel.app/api/contact"' if PROD else ''
    PR=E(e.get('price','')); MT=' · '.join(x for x in [e.get('duration',''),e.get('season','')] if x)
    IMGSRC=EXOG[fn].replace('https://theyolocollective.com/','') if fn in EXOG else e.get('image','assets/images/v2/dusk.jpg')
    out+=f'''<div class="xs" id="xbook" role="dialog" aria-modal="true" aria-labelledby="xbt" hidden data-title="{E(title)}" data-url="{PURL}" data-price="{PR}" data-wa="{XWA}"{EP}><div class="xp"><button class="xx" type="button" data-xclose aria-label="Close">&times;</button>
<div class="xf"><p class="eyebrow">Book this trip</p><h2 id="xbt">{E(title)}</h2><p class="xm">{E(MT)}{' · '+PR if PR else ''}</p>
<form class="xform" novalidate><label>Your name<input name="name" autocomplete="name" maxlength="100" required></label><label>Phone number<input name="phone" type="tel" inputmode="tel" autocomplete="tel" maxlength="30" required></label><div class="xr"><label>Travel dates<input name="dates" maxlength="60" placeholder="e.g. 20 to 23 Dec"></label><label>Guests<input name="guests" type="number" min="1" max="40" inputmode="numeric" placeholder="2"></label></div><label>Anything we should know? (optional)<textarea name="notes" maxlength="800"></textarea></label><label class="hp" aria-hidden="true">Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label>
<button class="btn" type="submit">Send my enquiry</button><p class="xmsg" role="status"></p></form>
<div class="xok" hidden><h3>Got it, thank you.</h3><p>We will reply on your number within the day. Want a faster answer?</p><a class="btn" href="{XWA}" target="_blank" rel="noopener" data-xwa>Chat on WhatsApp</a></div>
<p class="xalt">Or <a href="{XWA}" target="_blank" rel="noopener" data-xwa>message us on WhatsApp</a> with this trip already filled in, or <a href="{SF}28012" target="_blank" rel="noopener" data-xdome>check dome dates</a> to book the stay yourself.</p></div></div></div>
<div class="xs" id="xshare" role="dialog" aria-modal="true" aria-label="Share this trip" hidden data-title="{E(title)}" data-url="{PURL}" data-price="{PR}"><div class="xp xsm"><button class="xx" type="button" data-xclose aria-label="Close">&times;</button>
<div class="xcard"><img src="{E(IMGSRC)}" alt="" loading="lazy"><div class="xc"><span class="xchip">YOLO Experiences</span><h3>{E(title)}</h3><p>{E(MT)}</p>{'<b>'+PR+'</b>' if PR else ''}<small>theyolocollective.com</small></div></div>
<div class="xbtns"><button class="btn" type="button" data-xnative>Share</button><a class="btn ghost" data-xsw data-notrack target="_blank" rel="noopener">WhatsApp</a><button class="btn ghost" type="button" data-xcopy>Copy link</button></div><p class="xmsg" role="status" data-xcm></p></div></div>'''
    # structured data: TouristTrip (with price and itinerary), breadcrumb, FAQ
    mp=re.search(r'([\d,]{4,})',e.get('price',''));desc0=re.search(r'<meta\s+name="description"\s+content="([^"]*)"',s);D0=html.unescape(desc0.group(1)) if desc0 else sub
    trip={'@context':'https://schema.org','@type':'TouristTrip','name':title,'description':D0,'url':PURL,'image':EXOG.get(fn,'https://theyolocollective.com/assets/images/v2/dusk.jpg'),
      'touristType':'Adventure and nature travellers','provider':{'@type':'Organization','name':'The YOLO Collective','url':'https://theyolocollective.com/'}}
    if ITIN:trip['itinerary']={'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'name':(a+': '+b),'description':c} for i,(a,b,c) in enumerate(ITIN)]}
    if mp and 'Included' not in e.get('price',''):
        pv=int(mp.group(1).replace(',',''))
        trip['offers']={'@type':'Offer','url':PURL,'priceCurrency':'INR','availability':'https://schema.org/InStock','priceSpecification':{'@type':'PriceSpecification','minPrice':pv,'priceCurrency':'INR','valueAddedTaxIncluded':False}}
    bc={'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':'https://theyolocollective.com/'},{'@type':'ListItem','position':2,'name':'Experiences','item':'https://theyolocollective.com/experience.html'},{'@type':'ListItem','position':3,'name':title.split(' — ')[0].split(': ')[0],'item':PURL}]}
    if fn in UPD:bc=[bc,{'@context':'https://schema.org','@type':'WebPage','url':PURL,'name':title,'dateModified':UPD[fn][0],'author':{'@type':'Organization','name':'The YOLO Collective','url':'https://theyolocollective.com/'}}]
    else:bc=[bc]
    prev=EXTRA_LD.get(fn);EXTRA_LD[fn]=[trip]+bc+([prev] if isinstance(prev,dict) else (prev or []))
    desc=re.search(r'<meta\s+name="description"\s+content="([^"]*)"',s)
    page(fn,title,desc.group(1) if desc else sub,'experience',out,'index.html#book',plan=wa)
    return True
# Extra FAQs answering the questions Search Console shows people typing (growth log: docs/growth-log.md). Facts only from the page itself.
# Journal road guides (p_95posts.py) linked from the matching experience pages
GUIDES={'experience-shinku-la.html':('blog-manali-to-shinku-la.html','Read the Manali to Shinku La road guide','Driving yourself? Distances, opening months, permits and altitude tips are in our full guide.'),
 'experience-manali-jispa.html':('blog-atal-tunnel-guide.html','Read the Atal Tunnel guide','Your first stop in Lahaul is <a href="blog-sissu-travel-guide.html">Sissu</a>. For the tunnel itself: timings, rules and what to see on each side.'),
 'experience-gompa.html':('blog-lungnak-valley.html','Read the Lungnak Valley guide','The valley around Gonbo Rangjon: villages, the road from Jispa, Phugtal and when to go.'),
 'experience-zanskar.html':('blog-lungnak-valley.html','Read the Lungnak Valley guide','Days two and three cross this valley: Gonbo Rangjon, Purne and Phugtal.'),
 'experience-lahaul-winter.html':('atal-tunnel-road-status.html','Check the live road status board','Planning a stop at Sissu? Read our <a href="blog-sissu-travel-guide.html">Sissu guide</a>. Pass and tunnel status changes daily in winter; we update it from our team in Manali and Jispa.'),
 'experience-winter-spiti.html':('blog-manali-snow-guide.html','Where to see snow near Manali','Not ready for winter Spiti? Start with the snow near Manali and Lahaul.'),
 'experience-rohtang.html':('blog-rohtang-pass-permit.html','Read the Rohtang permit guide','How to book the permit online, the fee, the daily quota and when the pass opens.'),
 'experience-ladakh.html':('blog-manali-leh-road-status.html','Read the Manali to Leh road status','When the highway opens, when it closes, and what the last five years looked like.'),
 'experience-twin-lakes.html':('blog-manali-leh-road-status.html','Check the Manali to Leh road status','Both lakes are on the Leh highway past Darcha, so this trip runs only when that road is open.'),
 'experience-solang.html':('blog-manali-snow-guide.html','Where to see snow near Manali','Coming in winter?')}
EXFAQ={'experience-gompa.html':[
 ('Where is Gumbok Rangan?',['Gumbok Rangan, also spelt Gonbo Rangjon or Gombo Rangjon, stands in the Lungnak valley of Zanskar, Ladakh. From Jispa you drive to Darcha, cross Shinku La and go about 18 km down the Zanskar side.']),
 ('How high is Gonbo Rangjon peak?',['The summit is 5,520 m (18,110 ft) and the valley floor at its base is about 4,500 m. It stands alone as a single spire, with no ridge connected to it.']),
 ('How far is Gumbok Rangan from Jispa?',['About 63 km by road, or about three and a half hours each way, because you cross a 5,091 m pass and parts of the road are unpaved.']),
 ('How far is Gonbo Rangjon from Manali?',['About 155 km, through the Atal Tunnel, Keylong, Jispa, Darcha and Shinku La. It is too far and too high for a same-day return from Manali, so sleep in Lahaul first.']),
 ('Is Gonbo Rangjon the same place as Shinku La?',['No. Shinku La is the 5,091 m pass between Lahaul and Zanskar. Gonbo Rangjon is a peak about 18 km beyond it, on the Zanskar side. A Shinku La day trip turns back at the pass; this trip carries on to the peak.']),
 ('How do you get to Gumbok Rangan from Jispa?',['It is a full-day trip. We leave Jispa at 6:00 AM, drive through Darcha and over Shinku La, reach the first view of the peak by about 9:30 AM, walk the 3–4 km base circuit, have lunch by the river and are back by about 5:00 PM.']),
 ('Can you climb Gumbok Rangan?',['No. The mountain is sacred to the Buddhist communities of the Lungnak and Zanskar valleys. Visitors walk the flat base circuit clockwise past mani walls and prayer flags.']),
 ('When is the best time to visit Gumbok Rangan?',['June to October, when Shinku La is open. July and August have the most reliable roads; September has the clearest air.']),
 ('Do you need a permit to see Gumbok Rangan?',['Indian citizens need no Inner Line Permit on this route. Carry original photo ID for the checkpoint at Darcha. Foreign nationals should check the current rules before travelling.']),
 ('Where should you stay to visit Gumbok Rangan?',['Stay at least two nights at YOLO Outdoors in Jispa (3,200m) to acclimatise, then do the trip as a day out from your dome.']),
]}
EXFAQ.update({
 'experience-manali-jispa.html':[
  ('How far is Manali from Jispa?',['About '+MANALI_JISPA_KM+' by road, '+MANALI_JISPA_TIME+' of driving through the Atal Tunnel, Sissu, Tandi and Keylong, plus stops.']),
  ('Can I do Beyond the Tunnel in winter?',['Yes. The Atal Tunnel keeps the road open on most days, though snow can close it for a day or two. We check the road board every morning, and Jispa is closed from mid-January to the end of February. See our Lahaul in Winter trip for the 3 and 4 day winter version.']),
  ('Do I need a 4x4?',['In summer any car makes it to Jispa. In winter regular cars need snow chains, and only 4x4 vehicles are allowed on the Shinku La road.']),
  ('What is included in the price?',['A dome night with breakfast and dinner, a guide, and either our 4x4 or our lead vehicle for your own car. Prices are per person, twin sharing, plus taxes.']),
 ],
 'experience-lahaul-winter.html':[
  ('Is Lahaul open in winter?',['Lahaul stays reachable through the Atal Tunnel on most days, but heavy snow can close the tunnel or the Keylong to Darcha stretch, usually for a day or two. Police often advise crossing the tunnel early. We check the live road board each morning.']),
  ('Is Shinku La open in winter?',['Normally it is snowbound from late October to April. In low-snow spells it can open to 4x4 vehicles with snow chains. That is why the trip has a spare day, and why we never promise a date for the pass.']),
  ('When is YOLO Outdoors open in winter?',['Until about 12 January. The domes close from mid-January to the end of February and reopen in March.']),
  ('Can I bring my own car?',['Yes, a 4x4 with good tread. Regular 2WD cars with chains can reach Jispa but are not allowed on the Shinku La road.']),
 ],
 'experience-winter-spiti.html':[
  ('How do you reach Spiti in winter?',['From Shimla, up the Sutlej valley through Kinnaur. The road over Kunzum La from Manali is closed by snow until spring.']),
  ('Is winter Spiti safe for first-timers?',['It is a serious trip: night temperatures of -15 to -30 degrees C, snow and altitude. We recommend it for guests who have been above 3,500 m before, and suggest Lahaul in Winter as a first winter trip.']),
  ('Can I see snow leopards?',['Kibber and the surrounding area are the usual base, with February and March the best months. Those are dedicated 8 to 10 day expeditions; ask us for a quote.']),
 ],
 'experience-spiti-circuit.html':[
  ('When can I do the Spiti circuit?',['Mid-May to October, once Kunzum La is open. In winter we run Winter Spiti on 4x4 from Shimla.']),
  ('Where does the circuit end?',['In Shimla. We can arrange a transfer back to Manali on request.']),
  ('Is there a permit for Spiti?',['Indian citizens need no inner line permit for the Spiti circuit. Carry photo ID, and expect a small entry fee at Chandratal.']),
 ],
 'experience-zanskar.html':[
  ('When can I go to Zanskar?',['From mid-June, once Shinku La is open to everyone, until September. In winter the road to Padum is closed.']),
  ('Why do you stay at Jispa on both ends?',['Jispa at 3,200 m is the natural place to acclimatise before the pass, and to rest after it.']),
 ],
})
EXTRA_LD.update({fn:{'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':' '.join(a)}} for q,a in F]} for fn,F in EXFAQ.items()})
EXDONE=[]
for e in EXD:
    fn=e['link']
    if 'stargazing' in fn:continue
    if PROD or True:
        if exp_detail(fn):EXDONE.append(fn)
