# ---------------- JOURNAL POSTS (standalone, indexable pages) ----------------
# Each post is its own URL so Google can rank it. The journal listing (p_4exp.py) links to any blogs.json entry
# that has a "page" field instead of opening it in the in-page reader. Research notes: docs/growth-log.md (2026-12-04).
POSTCSS='''<style>
.post{max-width:740px;margin:0 auto}
.post>p,.post li{font-size:19px;line-height:1.75;color:rgba(255,255,255,.8)}
.post>p+p{margin-top:20px}
.post h2{font-size:clamp(28px,3.2vw,42px);line-height:1.08;margin:72px 0 20px;scroll-margin-top:90px}
.post h3{margin:40px 0 12px}
.post ul,.post ol{margin:18px 0 0 22px;padding:0}.post li+li{margin-top:10px}
.post a{color:var(--sky)}.post strong{color:#fff;font-weight:600}
.post figure{margin:44px 0}.post figure img{height:auto;aspect-ratio:3/2}
.post figcaption{font:400 13px/1.5 Inter,"Inter fb",sans-serif;color:var(--faint);margin-top:10px}
.post .tbl{overflow-x:auto;margin:26px 0;box-shadow:0 0 0 1px var(--line2)}
.post table{width:100%;border-collapse:collapse;font:400 15px/1.5 Inter,"Inter fb",sans-serif;min-width:520px}
.post th,.post td{padding:12px 14px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.post th{color:#fff;font-weight:500;background:var(--glass)}.post td{color:var(--dim)}
.post .tip{margin:30px 0;padding:20px 24px;background:var(--glass);box-shadow:inset 3px 0 0 var(--warm);font-size:17px;line-height:1.65;color:rgba(255,255,255,.85)}
.post .tip b{color:var(--warm-l);font-weight:600}
.post .by{font:400 13px/1.5 Inter,"Inter fb",sans-serif;color:var(--faint);margin-bottom:34px}
.post .toc{margin:34px 0;padding:22px 24px;box-shadow:0 0 0 1px var(--line2)}
.post .toc b{display:block;font:500 12.5px Inter,"Inter fb",sans-serif;letter-spacing:.09em;text-transform:uppercase;color:var(--warm-l);margin-bottom:10px}
.post .toc ol{margin:0 0 0 20px}.post .toc li{font-size:16px;line-height:1.5}.post .toc li+li{margin-top:6px}
.post .faq{margin-top:20px}
.rel{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));margin-top:26px}
.rel a{display:block;text-decoration:none;box-shadow:0 0 0 1px var(--line2)}.rel a .im{aspect-ratio:3/2;overflow:hidden}
.rel a span{display:block;padding:16px 18px}.rel a b{display:block;font-size:20px;line-height:1.2}.rel a small{display:block;color:var(--faint);font-size:14px;margin-top:6px}
</style>'''
SITE='https://theyolocollective.com/'
def fig(k,alt,cap):return f'<figure>{img(k,alt,sizes=PH3+"(min-width:800px) 740px, 100vw")}<figcaption>{cap}</figcaption></figure>'
def tbl(head,rows):return '<div class="tbl"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def tip(t,b):return f'<div class="tip"><b>{t}</b> {b}</div>'
def toc(items):return '<nav class="toc" aria-label="In this guide"><b>In this guide</b><ol>'+''.join(f'<li><a href="#{a}">{t}</a></li>' for a,t in items)+'</ol></nav>'
def h2(a,t):return f'<h2 id="{a}">{t}</h2>'
POSTS={}  # fn -> (card title, image key, short line) for related links
def post(fn,seo_title,desc,k,alt,eyebrow,h1,sub,fx,read,article,F,related,ctah,ctap,acts,date='2026-12-04',datestr='4 December 2026'):
    strip=lambda s:re.sub(r'<[^>]+>','',s)
    b=POSTCSS+hero(k,alt,eyebrow,h1,sub,facts(*fx),True,crumb(('Home','index.html'),('Journal','blog.html'),(E(h1) if len(h1)<40 else eyebrow.split(' · ')[-1],None)))
    body=f'<article class="post"><p class="by">By The YOLO Collective team, Jispa and Manali · Updated {datestr} · {read}</p>{article}'
    body+=h2('faq','Questions people ask')+faq(F)+'</article>'
    b+=sec(body)
    rl=''.join(f'<a href="{u}"><div class="im">{img(POSTS[u][1],"",sizes=PH3+"(min-width:1320px) 310px, (min-width:900px) 30vw, (min-width:700px) 48vw, 100vw")}</div><span><b>{POSTS[u][0]}</b><small>{POSTS[u][2]}</small></span></a>' for u in related if u in POSTS)
    rl+=''.join(f'<a href="{u}"><div class="im">{img(kk,"",sizes=PH3+"(min-width:1320px) 310px, (min-width:900px) 30vw, (min-width:700px) 48vw, 100vw")}</div><span><b>{t}</b><small>{s}</small></span></a>' for u,kk,t,s in [r for r in related if isinstance(r,tuple)])
    b+=sec(sh('Keep reading',eb='Journal')+f'<div class="rel">{rl}</div>',cls='tight')
    b+=cta(ctah,ctap,acts)
    EXTRA_LD[fn]=[
     {'@context':'https://schema.org','@type':'BlogPosting','headline':strip(h1),'description':desc,'image':f'{SITE}assets/images/v2/{k}.jpg',
      'datePublished':date,'dateModified':date,'inLanguage':'en-IN','mainEntityOfPage':SITE+fn,
      'author':{'@type':'Organization','name':'The YOLO Collective','url':SITE},
      'publisher':{'@type':'Organization','name':'The YOLO Collective','url':SITE,'logo':{'@type':'ImageObject','url':SITE+'assets/images/v2/icon-180.png'}}},
     {'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':strip(' '.join(a))}} for q,a in F]},
     {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':SITE},{'@type':'ListItem','position':2,'name':'Journal','item':SITE+'blog.html'},{'@type':'ListItem','position':3,'name':strip(h1),'item':SITE+fn}]}]
    page(fn,seo_title,desc,'blog',b,plan=None)
    # New pages have no snapshot head in src/main-pages, so add canonical and social tags here
    p=f'{O}/{fn}';s=open(p).read();te,de=E(seo_title),E(desc)
    extra=(f'<link rel="canonical" href="{SITE}{fn}"><meta property="og:type" content="article"><meta property="og:title" content="{te}"><meta property="og:description" content="{de}">'
           f'<meta property="og:url" content="{SITE}{fn}"><meta property="og:image" content="{SITE}assets/images/v2/{k}.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{te}"><meta name="twitter:description" content="{de}"><meta name="twitter:image" content="{SITE}assets/images/v2/{k}.jpg">')
    if PROD and 'rel="canonical"' not in s:s=s.replace(f'<meta name="description" content="{de}">',f'<meta name="description" content="{de}">'+extra,1)
    if PROD and fn in EXTRA_LD and '"BlogPosting"' not in s:s=s.replace('</head>',''.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in EXTRA_LD[fn])+'</head>',1)
    open(p,'w').write(s)

SHK='blog-manali-to-shinku-la.html';SNOW='blog-manali-snow-guide.html';OFF='blog-offbeat-places-near-manali.html';JAN='blog-manali-in-january.html';ATAL='blog-atal-tunnel-guide.html';LUNG='blog-lungnak-valley.html'
POSTS[SHK]=('Manali to Shinku La: the road guide','blog_hero','Route, distances, permits and Gonbo Rangjon')
POSTS[SNOW]=('Where to see snow near Manali this winter','winter','Solang, Sethan, Sissu and what is open')
POSTS[OFF]=('Offbeat places near Manali','hampta','Quiet villages, waterfalls and the other side of the tunnel')
POSTS[JAN]=('Manali in January: weather, snow and what is open','oldmanali','What to expect, what to pack and where to stay')
POSTS[ATAL]=('Atal Tunnel guide: timings, rules and what to see','atal','History, rules and both portals')
POSTS[LUNG]=('Lungnak Valley: Zanskar beyond Shinku La','zanskar','Gonbo Rangjon, the villages and Phugtal')
WAQ=lambda t:WA+'?text='+quote(t)

# ======================= 1. MANALI TO SHINKU LA =======================
A=f'''<p>Five years ago almost nobody drove to Shinku La. Today it is one of the most searched road trips out of Manali, and every summer more cars turn left at Darcha instead of carrying on to Leh. The reason is simple: the Atal Tunnel put Lahaul two hours from Manali, and the new road over Shinku La opened up Zanskar, the most remote valley in Ladakh, by the shortest route there has ever been.</p>
<p>We run <a href="outdoors.html">YOLO Outdoors in Jispa</a>, the last village with proper stays before the turn to Shinku La, so we see this road every day of the season. This is the guide we give our own guests: the honest distances, when the pass is actually open, what the road is like, and the stops most people drive straight past.</p>
{toc([('glance','Shinku La at a glance'),('route','The route, stop by stop'),('distances','Distance and driving time'),('when','When the pass is open'),('permits','Permits, checkposts and rules'),('road','Road conditions and which car to take'),('altitude','Altitude: the part people get wrong'),('gonbo','Beyond the pass: Gonbo Rangjon and Lungnak'),('itinerary','Three ways to plan it'),('tunnel','The Shinku La tunnel'),('faq','Questions people ask')])}
{h2('glance','Shinku La at a glance')}
<p>Shinku La (also written Shingo La or Shinkula) is a high pass on the border of Himachal Pradesh and Ladakh. It links the Lahaul valley on the south side with the Zanskar valley on the north. The pass stands at <strong>5,091 m (16,703 ft)</strong> by the usual survey figure, though the signboard on top gives a slightly lower number. Until a few years ago it was a trekking pass. Now a road built by the Border Roads Organisation (BRO) crosses it, joining the Manali–Leh highway (<a href="blog-manali-leh-road-status.html">2027 road status</a>) at Darcha to Padum, the main town of Zanskar.</p>
{tbl(['',''],[['Altitude','5,091 m (16,703 ft)'],['Starts from','Darcha, on the Manali–Leh highway, about 7 km past Jispa'],['Manali to the pass','About 137 km, 5 to 6 hours of driving'],['Open','Roughly June to mid-October; closed by snow in winter'],['Permit','No Inner Line Permit for Indian citizens (carry photo ID)'],['Last fuel','Tandi or Keylong'],['Mobile signal','Jio and Airtel up to Jispa, patchy at Darcha, then mostly none']])}
{h2('route','The route, stop by stop')}
<p>The drive splits neatly into two halves. The first is the smooth, fast highway from Manali through the Atal Tunnel into Lahaul. The second, after Darcha, is the climb to the pass, which is where the road gets wild.</p>
<h3>Manali to the Atal Tunnel (about 25 km)</h3>
<p>Leave Manali early and drive up past Palchan and Solang to the south portal of the Atal Tunnel at Dhundi. The tunnel itself is 9.02 km long and takes about ten minutes. It replaced the old drive over Rohtang Pass, which is why Keylong is now about 71 km from Manali instead of 116.</p>
<h3>Sissu, Tandi and Keylong</h3>
<p>You come out of the tunnel into a different world: bare rock, wide skies and the Chandra river. <strong>Sissu</strong> has a waterfall and a lake right by the road, and is worth twenty minutes. At <strong>Tandi</strong>, the Chandra and Bhaga rivers meet to form the Chenab, and there is a fuel pump. A few kilometres on is <strong>Keylong</strong>, with the last pump: <strong>there is no fuel after Keylong on this route</strong>. It is also the district headquarters, with ATMs, pharmacies and the last proper market.</p>
<h3>Jispa and Darcha</h3>
<p>About 21 km past Keylong the valley opens out at <a href="jispa.html">Jispa</a>, at 3,200 m, beside the Bhaga river. This is the natural base for Shinku La: close enough to drive up and back in a morning, and low enough to sleep well. Seven kilometres on is <strong>Darcha</strong>, a small army and police post with a checkpoint and a few dhabas. Just before Darcha, the Shinku La road branches off to the left.</p>
{fig('j_autumn','Glass domes beside the Bhaga river at Jispa in autumn','Jispa, the last village with proper stays before Shinku La. The Bhaga river runs right past YOLO Outdoors.')}
<h3>Darcha to Shinku La (about 38 km)</h3>
<p>From the turn, the road climbs through the last Lahauli hamlets, <strong>Rarik</strong> and <strong>Chikka</strong>, and then up the Jankar Nala valley past <strong>Palamo</strong> and <strong>Zanskar Sumdo</strong>, a camp with a helipad. The villages fall away and it is just you, the river and enormous scree slopes. The last stretch zigzags up to the top, where you find prayer flags, a small shrine and, in most months, snow on both sides of the road. On a clear day the Zanskar range spreads out to the north.</p>
<div class="tip"><b>Worth the detour:</b> Deepak Tal, a still, green lake just past Darcha on the Leh highway (not the Shinku La road). In early season, when Shinku La is still shut, the district often lets tourists drive as far as Deepak Tal, so it is a good plan B.</div>
{h2('distances','Distance and driving time')}
<p>Different websites quote anything from 140 to 165 km for Manali to Shinku La. The figures below are the ones we drive. Times assume a dry road and a few short stops.</p>
{tbl(['Stretch','Distance','Driving time'],[['Manali → Atal Tunnel (south portal)','about 25 km','45 min'],['Atal Tunnel','9 km','10 min'],['Manali → Keylong','about 71 km','2 to 2½ hr'],['Keylong → Jispa','about 21 km','30 min'],['Jispa → Darcha','7 km','15 min'],['Darcha → Shinku La','about 38 km','1½ to 2 hr'],['<strong>Manali → Shinku La</strong>','<strong>about 137 km</strong>','<strong>5 to 6 hr</strong>'],['Jispa → Shinku La','about 45 km','2 to 2½ hr'],['Shinku La → Gonbo Rangjon','about 18 km','45 min to 1 hr'],['Shinku La → Padum (Zanskar)','about 102 km','5 to 6 hr']])}
<p>The slow part is always Darcha to the pass. The road is mostly built now, but snow-melt streams cross it, there are rough unpaved patches, and army convoys have right of way.</p>
{h2('when','When the pass is open')}
<p>Shinku La is snowbound from roughly late October to April. BRO starts clearing it in spring. In 2025, for example, the road was restored on 8 April, but the district only allowed four-wheel drives with snow chains, on alternate days in each direction, between 9 am and 1 pm. That kind of early-season rule is normal, so do not plan a trip around the first opening date.</p>
{tbl(['Months','What to expect'],[['November to April','Closed by snow. Lahaul itself is cold and quiet; Jispa stays reachable through the Atal Tunnel on most days until mid-January.'],['May','Often open with restrictions (4x4 only, fixed hours). Huge snow walls at the top. Very cold.'],['June','The road usually opens properly. Snow still at the pass, streams running high in the afternoon.'],['July and August','The easiest months on the road itself. Some monsoon rain reaches Lahaul, but much less than Manali.'],['September','Our favourite. Clear air, golden light, almost no snow on the road and fewer cars.'],['October','Cold, beautiful and quiet. The first snowfall can shut the pass without warning from mid-October.']])}
<p>As we write this in December 2026, the pass is closed for winter. Check the Lahaul and Spiti district administration or BRO updates before any trip, or just message us: we hear from drivers on the road every day.</p>
{h2('permits','Permits, checkposts and rules')}
<ul><li><strong>Indian citizens</strong> do not need an Inner Line Permit to drive Manali–Darcha–Shinku La–Zanskar. Carry an original photo ID and your vehicle papers; you will register at the Darcha checkpoint.</li>
<li><strong>Foreign nationals</strong> should check the current rule before travelling, because requirements in border areas change. Carry your passport.</li>
<li><strong>Atal Tunnel</strong>: no permit needed. (The Rohtang permit only applies if you drive over Rohtang Pass itself.)</li>
<li><strong>Timings</strong>: in early and late season the district often limits travel to morning hours and to 4x4 vehicles. Follow police advisories; they are there because people get stuck.</li></ul>
{h2('road','Road conditions and which car to take')}
<p>Up to Darcha it is a good highway. After Darcha, expect a mix of fresh tarmac, gravel, mud and water crossings. In a dry week of August, a careful driver in a regular hatchback can make it. In May, June or after rain, you want ground clearance, and sometimes 4x4 is mandatory.</p>
<ul><li><strong>Best choice</strong>: an SUV with good ground clearance, or a local taxi from Manali or Jispa whose driver knows the road.</li>
<li><strong>Bikes</strong>: very popular, but the water crossings are cold and strong in the afternoon. Cross them before noon.</li>
<li><strong>Start early</strong>: snow-melt streams rise through the day. Leaving Jispa by 7 am means you meet them small.</li>
<li><strong>Carry</strong>: a full tank from Tandi, water, snacks, a warm layer for everyone, and cash. There are no ATMs after Keylong.</li></ul>
{h2('altitude','Altitude: the part people get wrong')}
<p>Manali is at about 2,050 m. Shinku La is at 5,091 m. Driving from one to the other in a single morning is a 3,000-metre jump, and that is exactly how people end up with a pounding headache and a ruined day. Altitude sickness does not care how fit you are.</p>
<ul><li><strong>Sleep at least one night in Lahaul first.</strong> Jispa (3,200 m) or Keylong (about 3,100 m) is ideal. Two nights is better if you plan to go on into Zanskar.</li>
<li><strong>Keep the top short.</strong> 20 to 40 minutes at the pass is plenty. Walk slowly and drink water.</li>
<li><strong>Turn back</strong> if anyone has a bad headache, vomits or becomes confused. Going down is the cure.</li></ul>
{tip('Our rule for guests:','we do not send anyone to Shinku La on the same day they arrive from Manali. Arrive, rest by the river, look at the stars, and go up the next morning.')}
{h2('gonbo','Beyond the pass: Gonbo Rangjon and Lungnak')}
<p>Most people take their photos at the top and turn around. Keep going for about 18 km down the Zanskar side and you reach the most striking mountain on the whole route: <a href="experience-gompa.html">Gonbo Rangjon</a>, also spelt Gumbok Rangan. It is a single tower of rock rising straight out of the flat floor of the Lungnak valley, with no ridge connected to it. The base sits at about 4,500 m, and the summit rises to 5,520 m (18,110 ft).</p>
<p>The peak is sacred to the Buddhist communities of Lungnak and Zanskar. Visitors walk the flat circuit at its base, clockwise, past mani walls and prayer flags. Nobody climbs it. Further north the road follows the Kurgiakh river through the first Zanskari villages towards Purne, the turn for the cave monastery of Phugtal, and on to Padum. Our <a href="blog-lungnak-valley.html">Lungnak valley guide</a> covers the villages and the Phugtal walk.</p>
{fig('ladakh','A wide high-altitude valley of fields below snow peaks in Ladakh','North of the pass the landscape turns fully Ladakhi: dry, wide and very high.')}
{h2('itinerary','Three ways to plan it')}
<h3>1. Day trip from Jispa (the easy one)</h3>
<p>Leave Jispa at 7 or 8 am, reach the pass by about 10:30, spend half an hour on top, and be back by mid-afternoon for lunch by the river. This is our <a href="experience-shinku-la.html">Shinku La day trip</a>, and it needs no experience at all, just warm clothes. In winter the pass is usually closed; see <a href="experience-lahaul-winter.html">Lahaul in Winter</a> for the snow road when it opens.</p>
<h3>2. Shinku La and Gonbo Rangjon in one day</h3>
<p>Start at 6 am, cross the pass, carry on to Gonbo Rangjon, walk the base circuit, eat a packed lunch by the river and drive back over the pass before the afternoon streams get big. A long but unforgettable day. See our <a href="experience-gompa.html">Gonbo Rangjon trip</a>.</p>
<h3>3. Manali to Zanskar, the full journey</h3>
<ul><li><strong>Day 1:</strong> Manali to Jispa through the Atal Tunnel (about 92 km). Rest and acclimatise.</li>
<li><strong>Day 2:</strong> A short drive to Deepak Tal or a walk around Jispa. Second night at altitude.</li>
<li><strong>Day 3:</strong> Jispa over Shinku La, past Gonbo Rangjon, to Purne or Padum.</li>
<li><strong>Day 4 onwards:</strong> Phugtal monastery, Padum, Zangla and Karsha, then either back over Shinku La or out to Kargil over Pensi La.</li></ul>
<p>Never plan Manali to Shinku La and back in a single day. It is around 275 km, with a 3,000 m altitude gain, and most of the day would be spent in the car.</p>
{h2('tunnel','The Shinku La tunnel')}
<p>Work on a 4.1 km twin-tube tunnel under Shinku La began in July 2024. When it is finished, expected around 2028, it will give Zanskar a road link that stays open all year, and the pass road will become the scenic option rather than the only one. So if you want to see Shinku La as a real high-pass crossing, with snow walls and prayer flags and nothing else around, the next couple of summers are the time to go.</p>'''
F=[('How far is Shinku La from Manali?',['About 137 km by road through the Atal Tunnel, Keylong, Jispa and Darcha. It takes 5 to 6 hours of driving. From Jispa it is about 45 km, or 2 to 2½ hours.']),
 ('What is the altitude of Shinku La?',['Shinku La stands at 5,091 m (16,703 ft) by the usual survey figure. The signboard at the top gives a slightly lower number.']),
 ('Is Shinku La open now?',['Shinku La is closed by snow from roughly late October to April. It usually opens fully in June, sometimes earlier with 4x4-only rules and fixed hours. As of December 2026 it is closed for winter. See our <a href="atal-tunnel-road-status.html">live road status for Shinku La and the Atal Tunnel</a>, or ask us before you travel.']),
 ('Do I need a permit for Shinku La?',['Indian citizens do not need an Inner Line Permit for the Manali–Darcha–Shinku La–Zanskar route. Carry original photo ID and vehicle papers for the checkpoint at Darcha. Foreign nationals should check the current rules before travelling.']),
 ('Can I do Manali to Shinku La in one day?',['You can drive it, but we strongly advise against a same-day return. It is about 275 km and a 3,000 m altitude gain. Sleep at Jispa or Keylong first, then visit the pass as a morning trip.']),
 ('Can a normal car go to Shinku La?',['In a dry week of July to September, a careful driver in a regular car can usually make it. In May, June or after rain, take an SUV with good ground clearance or a local taxi. Early in the season the district sometimes allows only 4x4 vehicles.']),
 ('What is the best time to visit Shinku La?',['June to early October. July and August have the most reliable road; September has the clearest skies and the fewest cars.']),
 ('How far is Gonbo Rangjon from Shinku La?',['About 18 km down the Zanskar side of the pass, in the Lungnak valley. From Jispa it is about 63 km, a full day trip there and back.']),
 ('Where should I stay for a Shinku La trip?',['Jispa, 7 km before the Darcha turn, is the best base: close to the pass but low enough (3,200 m) to sleep well. We run glass domes there at YOLO Outdoors.']),
 ('Is Shinku La the same as Shingo La?',['Yes. Shinku La, Shingo La and Shinkula are different spellings of the same pass between Lahaul and Zanskar.'])]
post(SHK,'Manali to Shinku La: Distance, Route & Road Guide (2027)',
 'Manali to Shinku La is about 137 km via the Atal Tunnel, Jispa and Darcha. Road conditions, opening months, permits and the drive on to Gonbo Rangjon.',
 'blog_hero','A jeep parked on a high, bare mountain road under a blue sky','Journal · Road guide','Manali to Shinku La',
 'The new road into Zanskar: the route, the real distances, when it is open and what to know before you go.',
 [('Distance','137 km'),('Altitude','5,091 m'),('Season','Jun – Oct'),('Base','Jispa')],'12 min read',A,F,
 [SNOW,OFF,('experience-gompa.html','j_snowriver','Gonbo Rangjon day trip','The lone sacred peak beyond the pass')],
 'Do Shinku La from Jispa','Stay with us at YOLO Outdoors, 7 km from the Darcha turn. We arrange the car, the driver and the timing, and tell you each morning what the road is doing.',
 btn('See the domes','outdoors.html')+btn('Ask about the road on WhatsApp',WAQ("Hi YOLO, I'm planning Manali to Shinku La. Can you help with the road and stay?"),True,True))

# ======================= 2. SNOW NEAR MANALI =======================
A=f'''<p>Every December the same question floods our WhatsApp: <em>“Will there be snow in Manali when we come?”</em> The honest answer is that Manali town is often green in December, and you usually have to drive a little higher to play in real snow. The good news is that “a little higher” is never far. Here is where to find snow around Manali this winter, how to reach it, and what is likely to be open.</p>
{toc([('town','Will it snow in Manali town?'),('where','Where to find snow, spot by spot'),('tunnel','Atal Tunnel, Sissu and Lahaul'),('open','What is closed in winter'),('tips','Driving, clothes and money tips'),('plan','A simple three-day snow plan'),('faq','Questions people ask')])}
{h2('town','Will it snow in Manali town?')}
<p>Manali sits at about 2,050 m. In an average year the first real snowfall in town comes some time between late December and mid-January, and January and February are the snowiest months. In December you can have bright, dry, sunny days with snow only on the peaks above you. If snow under your boots is the whole point of the trip, plan for <strong>January or early February</strong>, and stay flexible: one storm can bring 30 cm overnight, and then nothing for two weeks.</p>
{tbl(['Month','Snow in Manali town','Snow nearby (Solang, Sethan, Sissu)'],[['December','Possible, often late in the month','Likely at Solang and above; good at Sissu'],['January','Best chance','Almost certain, but roads close more often'],['February','Good chance','Deep snow; best for skiing at Solang'],['March','Melting fast','Still snow at Solang, Sethan and Gulaba']])}
{h2('where','Where to find snow, spot by spot')}
<h3>Solang Valley (about 14 km)</h3>
<p>The easiest and the busiest. Solang is where winter in Manali happens: skiing and snowboarding lessons, snow tubing, the ropeway, and plenty of stalls renting snow boots and suits. Go early (before 9:30 am) on a weekday and it is lovely; at noon on a Sunday it is a traffic jam. Taxis drop you at the base and the snow starts a short walk away.</p>
<h3>Sethan (about 12 km)</h3>
<p>Our pick for snow without the crowds. Sethan is a small Buddhist hamlet above Prini at about 2,700 m, known as the “igloo village” because several outfits build real igloos here in winter that you can stay in. Snow tends to hang around here longer than in Solang. The last part of the road from Prini is a private road, and private vehicles have to pay a small permit fee at the checkpost. After fresh snow, only 4x4 taxis go up.</p>
<h3>Gulaba (about 20 km)</h3>
<p>Gulaba sits on the old road to Rohtang, and in winter it is often as far up that road as vehicles are allowed. Wide snowy slopes, few facilities, and a good place for snow play when Solang is packed. Check at your hotel whether the Gulaba barrier is open on the day.</p>
<h3>Hamta and the Jobra road</h3>
<p>The road towards Hamta village (the start of the Hampta Pass trek) climbs through deodar forest that looks like a Christmas card after a snowfall. In deep winter it is usually blocked partway, which is fine: walk the last stretch and you will probably have the snow to yourself.</p>
{fig('j_snowriver','A glass dome on a snowy riverbank between white mountains in Lahaul','Fresh snow in Lahaul. North of the Atal Tunnel the snow is drier and lasts much longer than in Manali.')}
{h2('tunnel','Atal Tunnel, Sissu and Lahaul')}
<p>This is the big change of the last few years. Drive 25 km from Manali, go through the 9 km Atal Tunnel, and you come out in Lahaul, where winter is properly white. <strong>Sissu</strong>, just beyond the north portal, has a frozen waterfall and wide snowfields right by the road; see our <a href="blog-sissu-travel-guide.html">Sissu guide</a>. Further on, <a href="jispa.html">Jispa</a> at 3,200 m sits in a deep, quiet valley that turns completely white.</p>
<ul><li><strong>No permit</strong> is needed for the Atal Tunnel. Timings, rules and what is at each end are in our <a href="{ATAL}">Atal Tunnel guide</a>.</li>
<li><strong>After heavy snow</strong> the tunnel road closes for clearing, sometimes for a day or two. Police may allow only 4x4 vehicles or vehicles with snow chains for a while after it reopens.</li>
<li><strong>Sissu tourism closure:</strong> the Sissu panchayat has in recent winters closed the village to tourists for part of the coldest season. This winter it closes from <strong>20 January 2027</strong>. The reopening date is not confirmed yet; in 2026 the closure ran until 28 February. More in our <a href="blog-sissu-travel-guide.html#winter">Sissu guide</a>.</li></ul>
{tip('Staying in Lahaul this winter:','YOLO Outdoors in Jispa is open until mid-January, then closed until the end of February. Before mid-January you can sleep in a heated glass dome in the snow, beside a half-frozen river. Message us before booking so we can tell you what the tunnel road is doing.')}
{h2('open','What is closed in winter')}
<ul><li><strong>Rohtang Pass</strong> is closed from around 10 December to 15 May. You do not need it: the Atal Tunnel goes under it. For summer, see our <a href="blog-rohtang-pass-permit.html">Rohtang permit guide</a>.</li>
<li><strong>High passes</strong> (Shinku La, Baralacha La, Kunzum La) are all shut. <a href="blog-manali-leh-road-status.html">Manali to Leh</a> and Manali to Spiti via Kunzum are summer-only routes.</li>
<li><strong>Paragliding</strong> at Solang usually pauses in heavy snow and resumes on clear days.</li>
<li><strong>Treks</strong> like Hampta Pass and Bhrigu Lake are summer treks. In winter, stick to short snow walks with a local guide.</li></ul>
{h2('tips','Driving, clothes and money tips')}
<ul><li><strong>Do not self-drive on fresh snow</strong> unless you have done it before. Hire a local 4x4 taxi for Solang, Sethan or Sissu; drivers carry chains and know which stretches ice over in the shade.</li>
<li><strong>Leave early, come back early.</strong> Roads above Manali refreeze from about 4 pm, and that is when the skidding starts.</li>
<li><strong>Rent, do not buy</strong>, snow boots and suits. Stalls at Solang and on the way rent them for the day. Agree the price before you put them on.</li>
<li><strong>Layers beat one big jacket</strong>: thermal base layer, fleece, down or padded jacket, waterproof gloves, woollen cap, sunglasses (snow glare is fierce) and sunscreen.</li>
<li><strong>Carry cash.</strong> Networks drop in snowstorms and card machines go with them.</li>
<li><strong>Check road status</strong> on the morning you travel. Kullu and Lahaul police post updates, and any hotel or taxi driver in town will know.</li></ul>
{h2('plan','A simple three-day snow plan')}
<ul><li><strong>Day 1:</strong> Arrive in Old Manali. Walk the cafés, Hadimba temple and the Vashisht hot springs. Ask your hosts about the next day's roads.</li>
<li><strong>Day 2:</strong> Early start to Solang for skiing or snow tubing, or Sethan for a quieter day in the snow (or a night in an igloo).</li>
<li><strong>Day 3:</strong> Through the Atal Tunnel to Sissu and on to Jispa if the road is open. In early winter, stay the night in a dome and watch the stars over the snow.</li></ul>
<p>Coming in a group of friends or on your own? <a href="social.html">YOLO Social</a> in Old Manali is a social stay with a café, a rooftop and a fire going on cold nights, and the people at the next table will usually know exactly where the snow is that morning.</p>'''
F=[('Will there be snow in Manali in December?',['Manali town often has no snow in December, though a late-December fall is possible. You can almost always find snow higher up at Solang, Sethan, Gulaba or through the Atal Tunnel at Sissu.']),
 ('Which month is best for snowfall in Manali?',['January is the best month for snow in Manali town, followed by February. For skiing and deep snow at Solang, late January and February are best.']),
 ('Where can I see snow near Manali?',['The most reliable spots are Solang Valley (about 14 km), Sethan (about 12 km), Gulaba (about 20 km on the old Rohtang road) and Sissu in Lahaul, just through the Atal Tunnel.']),
 ('Is the Atal Tunnel open in winter?',['Yes, the Atal Tunnel stays open through most of the winter and no permit is needed. Check <a href="atal-tunnel-road-status.html">today\'s Atal Tunnel road status</a> before you drive. It closes for a day or two after heavy snowfall while the road is cleared, and police sometimes allow only 4x4 vehicles or cars with snow chains for a while after.']),
 ('Is Rohtang Pass open in winter?',['Not in deep winter. Rohtang Pass is closed from around 10 December to 15 May. In winter, go to Solang, Gulaba or through the Atal Tunnel to Sissu instead.']),
 ('Is Sissu open for tourists in winter?',['Sissu is usually open in early winter, but the local panchayat has closed it to tourists for the coldest weeks in recent years. This winter it closes from 20 January 2027. The reopening date is not confirmed yet; in 2026 the closure ran until 28 February.']),
 ('Can I stay in Jispa in winter?',['YOLO Outdoors in Jispa is open until mid-January and closed from mid-January to the end of February. Message us before booking so we can check the tunnel road for your dates.'])]
post(SNOW,'Where to See Snow Near Manali This Winter (2026–27 Guide)',
 'Where to find snow near Manali in December, January and February: Solang, Sethan, Gulaba, the Atal Tunnel and Sissu, with what is closed and road tips.',
 'winter','Snow-covered mountains and a valley in Lahaul at sunset','Journal · Winter guide','Where to see snow near Manali',
 'Manali town is often green in December. Here is where the snow actually is this winter, and how to reach it.',
 [('Best months','Jan – Feb'),('Nearest snow','Solang, 14 km'),('Quietest','Sethan'),('Deepest','Lahaul')],'8 min read',A,F,
 [SHK,JAN,('experience-lahaul-winter.html','j_snowriver','Lahaul in Winter','The winter drive to Jispa and the snow road to Shinku La'),('experience-solang.html','j_snowfall','Solang Valley','Skiing, snow and the ropeway')],
 'Spend a night in the snow','Old Manali for the cafés and the fire, Jispa for the domes in the snow (open until mid-January). Tell us your dates and we will tell you honestly what the roads are doing.',
 btn('Book a stay','index.html#book')+btn('Ask about snow on WhatsApp',WAQ("Hi YOLO, we're coming to Manali this winter and want to see snow. Can you help?"),True,True))

# ======================= 3. OFFBEAT PLACES =======================
A=f'''<p>Mall Road, Hadimba temple, Solang, Rohtang. They are famous for good reasons, and in season they are also packed. But the Kullu valley and Lahaul are full of places that the reels have not reached yet, or have only just started to. These are the ones we send our own guests to when they ask, “What would you do?” All of them are within a day of Manali.</p>
{toc([('near','Within an hour of Old Manali'),('kullu','Down the Kullu valley'),('tunnel','Through the Atal Tunnel'),('tips','How to visit without spoiling them'),('faq','Questions people ask')])}
{h2('near','Within an hour of Old Manali')}
<h3>Jogini waterfall and Vashisht</h3>
<p>Start at the hot springs in Vashisht, 3 km from Manali, then walk up through apple orchards and pine forest to Jogini falls. It is about an hour each way on an easy path, and the waterfall drops in long ribbons from a cliff above the valley. Go early in the morning and you will meet more shepherds than tourists.</p>
<h3>Sethan</h3>
<p>A tiny Buddhist hamlet at about 2,700 m, roughly 12 km above Manali via Prini. In summer it is a meadow with wide views of the Pir Panjal; in winter it is the “igloo village”, where you can sleep in a real snow igloo. The last stretch is a private road with a small permit fee for private cars.</p>
<h3>Hamta village and Jobra</h3>
<p>The road towards Hamta climbs through dense deodar and maple forest to the meadows at Jobra, where the Hampta Pass trek begins. Even if you are not trekking, the drive and a short walk along the stream are among the prettiest half-days near Manali.</p>
{fig('hampta','A rushing stream with pink wildflowers below green mountain slopes near Hampta','The meadows on the Hampta side in summer, an hour from Old Manali.')}
<h3>Gulaba</h3>
<p>About 20 km up the old Rohtang road, Gulaba is a high, open slope with big views back down the valley. In winter it often has the best snow you can reach without crossing the tunnel; in summer, almost everyone drives past it on the way to Rohtang, which is exactly why it is worth stopping.</p>
{h2('kullu','Down the Kullu valley')}
<h3>Naggar and Jana waterfall</h3>
<p>Naggar, about 21 km from Manali on the quieter left bank of the Beas, was the old capital of Kullu. Its castle, built of stone and wood without nails, has views across the valley, and the Roerich art gallery sits just above. Carry on up the hill to <strong>Jana</strong> for a waterfall with dhabas beside it that serve proper Himachali food: siddu, rajma and red rice cooked on wood fires.</p>
<h3>The left-bank road</h3>
<p>Instead of the busy highway, drive between Manali and Naggar on the left bank of the Beas through Jagatsukh and Arjun Gufa. Orchards, old temples, slate roofs and almost no traffic.</p>
{h2('tunnel','Through the Atal Tunnel')}
<p>The Atal Tunnel turned Lahaul into a day trip, and it is the biggest secret in plain sight near Manali. Twenty minutes after leaving Solang you are in a high, dry valley that looks more like Ladakh than Himachal.</p>
<ul><li><strong><a href="blog-sissu-travel-guide.html">Sissu</a></strong>: a waterfall, a lake and wide fields right by the road. Check for winter closures between late January and February.</li>
<li><strong>Tandi</strong>: where the Chandra and Bhaga rivers meet to form the Chenab.</li>
<li><strong>Jispa</strong>: a riverside village at 3,200 m with some of the darkest night skies in India. It is where we built <a href="outdoors.html">YOLO Outdoors</a>, and where <a href="experience-stargazing.html">stargazing</a> is part of every stay.</li>
<li><strong>Deepak Tal</strong>: a quiet green lake just past Darcha on the Leh highway.</li>
<li><strong>Shinku La</strong>: the new road into Zanskar, at 5,091 m. Read our full <a href="{SHK}">Manali to Shinku La guide</a>.</li></ul>
{fig('dusk','Sunset over a river valley with glass domes on the bank in Jispa','Evening at Jispa, a little over two hours from Manali through the Atal Tunnel.')}
<p>Lahaul is at least 1,000 m higher than Manali. If you are going beyond Sissu, spend a night at Jispa or Keylong rather than doing a long same-day round trip.</p>
{h2('tips','How to visit without spoiling them')}
<ul><li><strong>Ask before you photograph people</strong>, homes and temples, especially in Buddhist villages like Sethan and in Lahaul.</li>
<li><strong>Carry your rubbish back</strong> to Manali. Small villages have no way of dealing with plastic.</li>
<li><strong>Walk the last stretch</strong> when the road gets narrow. Village roads are lifelines, not parking lots.</li>
<li><strong>Eat local.</strong> A plate of siddu at a dhaba does more for a village than a packed lunch from town.</li>
<li><strong>Keep the quiet places quiet.</strong> No speakers, no drones near monasteries, and leave the campfire to the people who live there.</li></ul>
<p>Based in Old Manali? <a href="social.html">YOLO Social</a> is two minutes from the old market, and our team is happy to sketch out a route for any of these. Prefer peace and an orchard view? Try <a href="homes-manali.html">YOLO Homes Manali</a>.</p>'''
F=[('What are some offbeat places near Manali?',['Sethan, Jogini waterfall, Hamta and Jobra, Gulaba, Naggar and Jana waterfall, and the Lahaul valley through the Atal Tunnel: Sissu, Jispa, Deepak Tal and Shinku La.']),
 ('Which hidden places can I visit in a day from Manali?',['Jogini waterfall, Sethan, Hamta, Gulaba, Naggar with Jana waterfall, and Sissu through the Atal Tunnel can all be done as day trips from Manali.']),
 ('How far is Sethan from Manali?',['About 12 km, via Prini. The last part is a private road with a small permit fee for private vehicles, and in winter only 4x4 taxis go up after fresh snow.']),
 ('Is Lahaul worth visiting from Manali?',['Yes. Since the Atal Tunnel opened, Lahaul is about two hours from Manali. Sissu works as a day trip; for Jispa, Deepak Tal or Shinku La, stay at least one night to adjust to the altitude.']),
 ('How far is Jispa from Manali?',['About 92 km through the Atal Tunnel, 3 to 4 hours by road.'])]
post(OFF,'Offbeat Places Near Manali: Villages & Waterfalls (2027)',
 'Sethan, Jogini falls, Hamta, Gulaba, Naggar and Lahaul through the Atal Tunnel: offbeat places near Manali, how to reach them and when to go.',
 'hampta','A stream and pink wildflowers in a green Himalayan valley','Journal · Local guide','Offbeat places near Manali',
 'Quiet villages, waterfalls and the valley on the other side of the tunnel, all within a day of Old Manali.',
 [('Day trips','All of them'),('Furthest','Shinku La'),('Easiest','Jogini falls'),('Best for snow','Sethan')],'9 min read',A,F,
 [SHK,SNOW,('manali.html','oldmanali','Manali guide','Old Manali, getting there and when to go')],
 'Start from Old Manali','Stay with people who know these roads. We will help you pick the right spot for the season and the day.',
 btn('Book a stay','index.html#book')+btn('Ask us on WhatsApp',WAQ("Hi YOLO, can you suggest some offbeat places near Manali for our trip?"),True,True))

# ======================= 4. MANALI IN JANUARY =======================
A=f'''<p>January is the month people picture when they say “snow in Manali”, and it is also the month that surprises them most. Some years the town is white for a week. Some years it is cold, bright and dry, and the snow stays up at Solang. Either way, it is one of the quietest and most beautiful times to be here, with empty cafés, woodsmoke in the lanes and the peaks sharp against a blue sky.</p>
<p>We run <a href="social.html">YOLO Social in Old Manali</a> and <a href="homes-manali.html">YOLO Homes Manali</a>, and our domes in Jispa sit on the far side of the Atal Tunnel, so we spend every January watching both sides of the mountain. This is what we tell guests who ask, “Should we come in January?”</p>
{toc([('glance','Manali in January at a glance'),('weather','Weather and snow, week by week'),('open','What is open and what is closed'),('do','What to do'),('road','Getting here and driving in snow'),('pack','What to pack'),('stay','Where to stay'),('lahaul','Beyond the tunnel in January'),('faq','Questions people ask')])}
{h2('glance','Manali in January at a glance')}
<p>Manali town sits at about 2,050 m. In January the days are short and sunny when the sky is clear, and the nights are properly cold. The numbers below are typical, not promises: the mountains do what they like, and one storm can change the week.</p>
{tbl(['',''],[['Altitude','2,050 m (Solang, the snow zone, is at about 2,560 m)'],['Daytime','Cold but pleasant in sun, roughly 5 to 10°C; far colder in shade and after sunset'],['Night','Around freezing, and well below it in a cold spell'],['Snow','Best chance of the year in town; almost certain at Solang and above'],['Crowds','Busy over New Year, then quiet'],['Rohtang Pass','Closed to vehicles (open '+ROHTANG_SEASON+')'],['Atal Tunnel','Open most days; can shut for clearing after heavy snow'],['Our rooms','YOLO Social and YOLO Homes open all year; Jispa domes close mid-January']])}
{h2('weather','Weather and snow, week by week')}
<h3>1 to 7 January: New Year crowds</h3>
<p>The first week is the loudest. Hotels fill, Mall Road is slow, and the road from Kullu crawls in the afternoon. If you must come now, book early, start drives before 8 am and stay in Old Manali or the orchards rather than the main town. Snow is possible but not guaranteed.</p>
<h3>8 to 20 January: the sweet spot</h3>
<p>The crowds thin quickly after the first week. This is when we like Manali best: fires lit in the cafés, a fair chance of snowfall, and prices that settle back down. If your dates are flexible, aim for here.</p>
<h3>21 to 31 January: deep winter</h3>
<p>The coldest stretch, and often the whitest. Roads above Manali ice over more often, Lahaul is mostly closed to visitors, and many small places pause for the season. It suits people who want a still, snowy week and have no fixed plan for the road.</p>
{fig('winter','Snow-dusted mountains and the Lahaul valley at sunset','Lahaul in winter, an hour or so beyond the tunnel: dry snow and very clear air.')}
{tip('Honest note:','Manali’s snow is not on a timetable. We have had white Januaries and green ones. Do not book a non-refundable trip around one particular snowfall. Book for the cold, the quiet and the sky, and treat snow as the bonus.')}
{h2('open','What is open and what is closed')}
<ul><li><strong>Open:</strong> Old Manali cafés and bookshops, Hadimba temple, Manu temple, the Vashisht hot springs, Solang (skiing, snow tubing, the ropeway when conditions allow), Naggar and the left-bank road.</li>
<li><strong>Open but weather-dependent:</strong> Sethan, Gulaba and the Atal Tunnel road. Check the morning of your drive.</li>
<li><strong>Closed or very limited:</strong> Rohtang Pass, Hampta Pass, Bhrigu Lake and all high-pass treks. Rafting on the Beas pauses over winter. Paragliding at Solang stops in heavy snow and runs on clear days.</li>
<li><strong>Seasonal closures in Lahaul:</strong> the Sissu panchayat has closed the village to tourists in recent winters, and this winter it closes from 20 January 2027; see our <a href="blog-sissu-travel-guide.html#winter">Sissu guide</a>. Our Jispa domes are open until mid-January and closed until the end of February.</li></ul>
<p>A few smaller shops and cafés in Old Manali shut for a few weeks in the deepest cold. The busy ones stay open all winter, so you will never go hungry, but call ahead if you have your heart set on one place.</p>
{h2('do','What to do')}
<h3>Snow and Solang</h3>
<p>Solang is 14 km from Manali. Activity prices are set on the day: snow scooters from about ₹500 a ride and skiing from about ₹500 a session. Beginners can take a lesson on the gentle slope, and snow tubing is the easy win for groups. See where else to find it in our guide to <a href="{SNOW}">where to see snow near Manali</a>, or the <a href="experience-solang.html">Solang day plan</a>.</p>
<h3>Hot springs and temples</h3>
<p>The Vashisht hot springs, 3 km from Manali, are at their best on a freezing morning. Hadimba temple, in its cedar forest, is peaceful in the cold, and the Manu temple above Old Manali is quiet in January.</p>
<h3>Old Manali by the fire</h3>
<p>January is the month for long café afternoons: coffee, a book, a heater and a view of white peaks. Walk the lanes at dusk when the woodsmoke settles. It is also the best month for working from the mountains, with a quiet town and plenty of tables. At <a href="social.html">YOLO Social</a> there is a co-working room with Wi-Fi and power backup, and the café fills with people doing the same.</p>
<h3>Easy walks</h3>
<p>The path to Jogini falls from Vashisht is walkable in a dry January, and the frozen falls are a sight. After snow it can be icy, so wear boots with grip and take it slowly. Read more in our <a href="{OFF}">offbeat places near Manali</a> guide.</p>
{h2('road','Getting here and driving in snow')}
<ul><li><strong>By air:</strong> Bhuntar airport is 50 km, about 1.5 hours, from Manali, with flights from Delhi and Chandigarh. Winter fog and weather can delay flights, so keep a buffer day.</li>
<li><strong>By bus:</strong> Volvo buses run overnight from Delhi, about 12 to 14 hours. Book ahead for New Year.</li>
<li><strong>By road:</strong> About 530 km from Delhi, or 310 km and 8 hours from Chandigarh. In January allow extra time, and avoid driving the last stretch after dark.</li>
<li><strong>Snow rules:</strong> carry chains if you are driving yourself, leave early, and come back before about 4 pm when the roads refreeze. If you have never driven on snow, hire a local 4x4 taxi for Solang or Sethan.</li>
<li><strong>Check first:</strong> before every drive through the tunnel, read today’s <a href="atal-tunnel-road-status.html">Atal Tunnel road status</a> and weather.</li></ul>
{h2('pack','What to pack')}
<ul><li>Thermal base layers, a fleece and a down or padded jacket, so you can add and remove layers.</li>
<li>Waterproof boots with real grip. Trainers are the most common mistake we see.</li>
<li>Woollen cap, gloves and thick socks. Spare socks matter after snow play.</li>
<li>Sunglasses and sunscreen. Snow glare is fierce, even in January.</li>
<li>Lip balm and moisturiser. The air is very dry.</li>
<li>A power bank and some cash. Cold drains phone batteries and networks drop in storms.</li></ul>
<p>You can rent snow boots and suits at Solang for the day. Agree the price before you put them on.</p>
{h2('stay','Where to stay')}
<p>In January, how warm the room is matters more than almost anything. Ask any place you are considering whether heating is included in the price or charged separately, and whether hot water runs through the day.</p>
<ul><li><strong><a href="social.html">YOLO Social, Old Manali</a></strong> suits solo travellers, friends and remote workers: rooms with balconies, a café, a rooftop and a co-working room, two minutes from the old market. Rooms start from ₹799 a night.</li>
<li><strong><a href="homes-manali.html">YOLO Homes Manali</a></strong> suits couples and families who want quiet: heated rooms in the apple orchards above Old Manali, from ₹3,500 a night, and rated 4.9 from 87 reviews on Google and Booking.com. Booking is by WhatsApp so a person confirms your dates.</li></ul>
{h2('lahaul','Beyond the tunnel in January')}
<p>Twenty-five kilometres north of Manali, the Atal Tunnel takes you into Lahaul, where January is a different world: dry, deep snow, a half-frozen river and some of the clearest night skies in India. <a href="experience-lahaul-winter.html">Lahaul in Winter</a> is our guided drive for it, and <a href="outdoors.html">YOLO Outdoors in Jispa</a> is open until mid-January, then closed until the end of February. If you want a dome night in the snow, come in the first half of the month and message us first so we can check the road for your dates.</p>
{fig('j_snowfall','Glass domes and a snowy river bank in Jispa during a snowfall','Fresh snow at YOLO Outdoors in Jispa.')}
<p>Jispa is about 92 km from Manali through the tunnel, about 3 to 4 hours in winter conditions. Never plan a same-day return to anywhere beyond Sissu in January; daylight is short.</p>'''
F=[('Does it snow in Manali in January?',['Often, yes, but not every year. January and February are the snowiest months, and Solang and the slopes above Manali almost always have snow. In town it depends on the storm; some Januaries are white and some are cold and dry.']),
 ('How cold is Manali in January?',['Days are roughly 5 to 10°C in sun and much colder in shade. Nights are around freezing and drop well below in a cold spell. Weather sources differ on exact averages, so pack for sub-zero nights.']),
 ('Is January a good time to visit Manali?',['Yes, if you want snow, quiet cafés and clear skies and do not mind the cold. The first week is crowded for New Year; the middle of the month is calmer. It is not the time for trekking or Rohtang.']),
 ('Is Rohtang Pass open in January?',['No. Rohtang is closed to vehicles in January. It is open '+ROHTANG_SEASON+'. The Atal Tunnel goes under it, so you can still reach Lahaul.']),
 ('Is the Atal Tunnel open in January?',['Usually yes, with no permit needed. It can close for a day or two after heavy snow while the road is cleared. Check <a href="atal-tunnel-road-status.html">today’s road status</a> before you go.']),
 ('Can I stay in Jispa in January?',['YOLO Outdoors is open until mid-January and closed from then until the end of February. Message us before booking so we can check the road for your dates.']),
 ('Is Manali crowded in January?',['Only around New Year. After the first week it quiets down, and the second half of January is one of the least crowded times of the year.'])]
post(JAN,"Manali in January 2027: Snow, Weather, What's Open",
 'Does it snow in Manali in January? Typical temperatures, what is open and closed, what to pack and where to stay, from our team in Old Manali.',
 'oldmanali','Old Manali rooftops under a snow-capped peak on a clear winter day','Journal · Month guide','Manali in January',
 'Cold, bright and quiet. What the weather is really like, whether it will snow, and what is open.',
 [('Altitude','2,050 m'),('Snow','Best chance'),('Rohtang','Closed'),('Crowds','Peak at New Year')],'9 min read',A,F,
 [SNOW,OFF,('experience-lahaul-winter.html','j_snowriver','Lahaul in Winter','Snow in Sissu, silence in Jispa')],
 'Plan your January','Old Manali for the cafés and the fire, the orchards for quiet, Jispa for a dome in the snow. Tell us your dates and we will tell you what the roads are doing.',
 btn('Book a stay','index.html#book')+btn('Ask us on WhatsApp',WAQ("Hi YOLO, we're planning Manali in January. Can you help with stays and the roads?"),True,True),
 date='2026-12-10',datestr='10 December 2026')

# ======================= 5. ATAL TUNNEL GUIDE =======================
A=f'''<p><strong>The short answer:</strong> the Atal Tunnel is a 9.02 km road tunnel on the Manali to Leh highway, under the Rohtang Pass. It starts about 25 km from Manali, takes about ten minutes to drive, and needs no permit. In normal weather there are no time slots to book. The thing that does shut it, or limits it to 4x4 vehicles, is snow, so check the <a href="atal-tunnel-road-status.html">live road status</a> on the morning you travel.</p>
<p>We run <a href="outdoors.html">YOLO Outdoors in Jispa</a> on the Lahaul side and two stays in Manali, so this tunnel is our daily road. This guide covers what the status page does not: how it works, the rules, how it came to be built, and what is worth stopping for on each side.</p>
{toc([('glance','The Atal Tunnel at a glance'),('timings','Timings, permit and rules'),('winter','The tunnel in winter'),('history','A short history'),('built','How it was built'),('south','The Manali side: before you go in'),('north','The Lahaul side: what to see'),('plan','Planning your drive'),('faq','Questions people ask')])}
{h2('glance','The Atal Tunnel at a glance')}
<style>.post .tbl.fit table{{min-width:0}}</style>
{tbl(['',''],[['Length','9.02 km'],['Where','Under Rohtang Pass, on the Manali to Leh highway (NH 3)'],['Height above sea level','About 3,000 to 3,100 m'],['From Manali','About 25 km to the south portal, past Palchan and Solang'],['Drive through','About 10 minutes'],['Speed','Roughly 40 to 60 km/h; follow the signs inside'],['Lanes','Two, one each way, in a single tube'],['Permit','None'],['Opened','3 October 2020'],['Built and run by','Border Roads Organisation (BRO)']]).replace('class="tbl"','class="tbl fit"')}
{h2('timings','Timings, permit and rules')}
<p>For regular traffic in good weather the tunnel works like any other stretch of highway: you drive up and go through, with no booking and no pass. That changes after snow, during an accident or when police are controlling a jam. Then they may stop traffic, let it through one way at a time, set a cut-off time, or allow only some kinds of vehicle. Those orders change by the day, which is why we do not print a fixed timetable here.</p>
<p>You do <strong>not</strong> need the Rohtang permit to use the tunnel. That permit is only for driving over the old pass itself; how to get it is in our <a href="blog-rohtang-pass-permit.html">Rohtang permit guide</a>.</p>
<p>Inside and around the tunnel, keep to these:</p>
<ul><li><strong>Do not stop</strong> inside unless there is a real emergency. No photo stops, no parking, no U-turns.</li>
<li><strong>Watch your speed.</strong> There are cameras inside. Signs show the limit, which is lower near the two ends.</li>
<li><strong>Keep your headlights on</strong>, leave a gap to the car ahead and keep your lane.</li>
<li><strong>If you break down</strong>, pull as far to the side as you can, switch on the hazard lights and wait for help. There are cameras and a public address system, so you will be seen.</li>
<li><strong>Do not stop at the portals</strong> for reels and photos. Cars stopped there cause a lot of the jams.</li></ul>
<p>The north end needs extra care. In April 2026 the Lahaul and Spiti district administration banned stopping, parking, gathering and roadside stalls around the north portal and the river below it, because of avalanche risk, until a fresh hazard check says it is safe. Treat it as still in force and drive straight on to Sissu.</p>
{h2('winter','The tunnel in winter')}
<p>Before 2020, Lahaul was cut off by road for about half the year once snow closed Rohtang Pass. The tunnel ended that. It is now open through most of the winter, and that one change is why you can wake up in Manali, have breakfast in a white Lahaul village and be back by evening.</p>
<p>The catch is that the tunnel is only as open as the roads leading to it. The climb from Solang to the south portal and the stretch beyond the north portal both collect snow and ice. After a heavy fall the road can close for a day or two while it is cleared, and when it reopens the police often allow only 4x4 vehicles, sometimes with snow chains. In a jam you can sit for hours.</p>
<ul><li>Leave Manali early. Queues at the south portal build from late morning.</li>
<li>Carry warm layers, water, food and a charged phone, even for a half-day trip.</li>
<li>If you have not driven on snow before, take a local 4x4 taxi.</li>
<li>Think about the way back before you set off. Most people who get stuck get stuck on the return.</li></ul>
{tip('Before you leave:','open our <a href="atal-tunnel-road-status.html">Atal Tunnel road status page</a>. It shows each stretch from Manali to Darcha, the weather at every stop, and when our team last checked.')}
{h2('history','A short history')}
<p>The idea of going under Rohtang is much older than the tunnel. Moravian missionaries talked about it in 1860, and a geologist with the Geological Survey of India, J. B. Auden, proposed it again in 1942. For the people of Lahaul the reason was plain: every winter the only road out disappeared under snow.</p>
{tbl(['When','What happened'],[['June 2000','Prime Minister Atal Bihari Vajpayee announces the tunnel'],['2002','The work is handed to the Border Roads Organisation'],['September 2009','The government clears the project; an Afcons and Strabag joint venture gets the contract'],['28 June 2010','Drilling starts at the south portal'],['13 October 2017','The two ends meet inside the mountain'],['November 2019','A trial bus service carries people through in winter'],['December 2019','The Rohtang Tunnel is renamed Atal Tunnel'],['3 October 2020','Prime Minister Narendra Modi opens it']])}
<p>It was useful even before it was finished. In September 2018, when early snow shut Rohtang and stranded people in Lahaul, the unfinished tunnel was used to bring them out.</p>
<p>The change to the drive was large. By the old road over the pass, Manali to Keylong was about 116 km and a good five to six hours. Through the tunnel it is about 71 km and around two hours.</p>
{h2('built','How it was built')}
<p>This was slow, hard work. The tunnel was cut by drilling and blasting, using what engineers call the New Austrian Tunnelling Method, with sprayed concrete and rock bolts to hold the mountain. Boring machines were ruled out because nobody could be sure what rock lay ahead. In places there is up to 1,900 m of mountain above the road.</p>
<p>The hardest section was under a stream bed called Seri Nala, where water and loose rock poured in. In June 2012 the inflow reached up to three million litres a day, and progress at times fell to half a metre a day. Winter made it harder: the north end could not be reached once the snow came, so most of the digging was done from the south.</p>
<p>The finished tunnel is horseshoe shaped, with about 8 m of road and a footpath on each side. Beneath the road runs a smaller emergency tunnel. Fire hydrants, cameras, air quality sensors and large ventilation fans are built in. It is recognised as the longest single-tube highway tunnel in the world above 10,000 feet.</p>
{h2('south','The Manali side: before you go in')}
<p>The 25 km from Manali to the south portal is a sight in itself. The road climbs past Palchan, where the old road to Rohtang splits off, and along the Solang side of the valley towards Dhundi, where the tunnel begins at about 3,060 m.</p>
<ul><li><strong>Solang Valley</strong>: snow activities in winter and the ropeway when conditions allow. Stop here on the way back if you want to get through the tunnel early. See our <a href="experience-solang.html">Solang day plan</a>.</li>
<li><strong>Gulaba</strong>: on the old Rohtang road rather than the tunnel road, so it is a separate outing. In winter it is a good snow spot when it is open.</li>
<li><strong>Old Manali</strong>: your last easy coffee. <a href="social.html">YOLO Social</a> is two minutes from the old market, and <a href="homes-manali.html">YOLO Homes Manali</a> is in the orchards above it.</li></ul>
{h2('north','The Lahaul side: what to see')}
<p>The best moment is the exit. You go in among deodar forest and come out beside the Chandra river, under bare brown or white mountains, often in completely different weather. From near the north portal one road heads down the valley to Sissu and Keylong, and another heads up the valley to Koksar and Gramphu, the way to Spiti over Kunzum La in summer.</p>
<h3>Sissu</h3>
<p>The first village most people stop at (full details in our <a href="blog-sissu-travel-guide.html">Sissu guide</a>), at about 3,100 m and roughly 40 km from Manali. Look across the river for the tall waterfall, walk by the lake near the helipad, and if you have time visit the temple of Raja Ghepan, the most important deity of Lahaul, in the neighbouring village of Shashin. Ask before you photograph inside any temple. In recent winters the panchayat has closed Sissu to tourists for the coldest weeks, and this winter it closes from 20 January 2027. The reopening date is not confirmed yet, so check before you plan a trip after that.</p>
<h3>Tandi and Keylong</h3>
<p>At Tandi the Chandra and Bhaga rivers meet and become the Chenab. There is a fuel pump here and another in Keylong, and none further along this road. Keylong, a few kilometres on, is the district headquarters, with ATMs, pharmacies and the last proper market. Kardang monastery looks down on the town from across the river.</p>
<h3>Jispa</h3>
<p>About 21 km past Keylong the valley opens out at <a href="jispa.html">Jispa</a>, 3,200 m up, with the Bhaga river running beside it and very little light at night. It is about 92 km from Manali. This is where our <a href="outdoors.html">glass domes</a> are, and it makes a good first night at altitude if you are going on towards <a href="{SHK}">Shinku La</a> or Leh.</p>
{fig('j_autumn','Glass domes beside the Bhaga river at Jispa in autumn','YOLO Outdoors in Jispa, about 92 km from Manali through the tunnel.')}
{h2('plan','Planning your drive')}
<p>Times below are for a clear day without queues. Add plenty on winter weekends and around New Year.</p>
{tbl(['From Manali to','Distance','Time','Good for'],[['South portal','about 25 km','45 min','Solang on the way'],['Sissu','about 40 km','1½ hr','A half-day trip'],['Keylong','about 71 km','2 to 2½ hr','A long day, or one night'],['Jispa','about 92 km','3 to 4 hr','One night or more']])}
<h3>A day trip</h3>
<p>Start by 8 am, go through to Sissu, have breakfast, see the waterfall and the lake, drive on to Tandi if the road is good, and turn back after lunch. That gets you through the tunnel ahead of the afternoon rush.</p>
<h3>A night in Lahaul</h3>
<p>This is what we would do. You see the valley without watching the clock, you get the evening sky, and you are not racing the queue home. Our <a href="experience-manali-jispa.html">Beyond the Tunnel trip</a> runs Manali to Jispa for two to four days, in our 4x4 with a driver-guide or in your own car behind our lead vehicle. In deep winter see <a href="experience-lahaul-winter.html">Lahaul in Winter</a>.</p>
<p>Note that YOLO Outdoors is open until mid-January and then closed until the end of February.</p>
<p class="by">Cover photo: Atal Tunnel north portal by Jagseer S Sidhu, <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>, via Wikimedia Commons.</p>'''
F=[('What are the Atal Tunnel timings?',['In normal weather there are no time slots and no booking; traffic goes through like on any highway. After snow or during jams, police can close it, set cut-off times or allow only certain vehicles. Check <a href="atal-tunnel-road-status.html">today’s road status</a> before you drive.']),
 ('Is a permit needed for the Atal Tunnel?',['No. You do not need a permit for the Atal Tunnel. The Rohtang permit applies only if you drive over Rohtang Pass itself.']),
 ('How long is the Atal Tunnel and how far is it from Manali?',['It is 9.02 km long and takes about ten minutes to drive. The south portal is about 25 km from Manali, past Palchan and Solang.']),
 ('Can I stop or take photos inside the Atal Tunnel?',['Do not stop inside unless it is a real emergency, and do not stop for photos inside or at the portals. The district has also banned stopping and gathering around the north portal because of avalanche risk.']),
 ('Is the Atal Tunnel open in winter?',['Yes, through most of the winter. It can close for a day or two after heavy snow while the approach roads are cleared, and police may then allow only 4x4 vehicles or vehicles with chains.']),
 ('Who built the Atal Tunnel and when did it open?',['The Border Roads Organisation built it, with an Afcons and Strabag joint venture as contractor. Drilling began in June 2010 and it opened on 3 October 2020.'])]
post(ATAL,'Atal Tunnel Guide: Timings, Length, Permit and What to See (2027)',
 'Atal Tunnel timings, permit, length and distance from Manali, the rules inside, winter closures, how it was built and what to see at each end.',
 'atal','The north portal of the Atal Tunnel below a green mountainside in Lahaul','Journal · Travel guide','Atal Tunnel guide',
 'Ten minutes under Rohtang Pass, and you are in another world. What to know before you drive through, and what to see on the other side.',
 [('Length','9.02 km'),('Permit','None'),('From Manali','25 km'),('Opened','2020')],'8 min read',A,F,
 [SHK,SNOW,('experience-manali-jispa.html','j_autumn','Beyond the Tunnel','Manali to Jispa, two to four days')],
 'Stay the night beyond the tunnel','Old Manali or the orchards before you go, a glass dome in Jispa once you are through. Tell us your dates and we will tell you what the road is doing.',
 btn('Book a stay','index.html#book')+btn('Ask about the road on WhatsApp',WAQ("Hi YOLO, I'm planning to drive through the Atal Tunnel. Can you help with the road and a stay?"),True,True),
 date='2026-12-14',datestr='14 December 2026')

# ======================= 6. LUNGNAK VALLEY =======================
A=f'''<p><strong>The short answer:</strong> the Lungnak (also written Lungnag) valley is the southern side of Zanskar in Ladakh, the first country you enter after crossing <a href="{SHK}">Shinku La</a> from Lahaul. It is where you find the lone peak of Gonbo Rangjon, villages such as Kargyak, Testa and Purne, and Phugtal monastery. From Jispa you can reach Gonbo Rangjon and return in a long day. To see Phugtal properly, plan at least one night in the valley. The road is a summer road, and as of December 2026 it is closed for winter.</p>
<p>We run <a href="outdoors.html">YOLO Outdoors in Jispa</a>, the Lahaul village where most trips into Lungnak begin, and we take guests over the pass in summer. This guide is about the valley itself: what is where, how long it takes, and how to visit without rushing or getting sick.</p>
{toc([('glance','Lungnak at a glance'),('where','Where the Lungnak valley is'),('reach','Getting there from Jispa'),('route','Down the valley, stop by stop'),('gonbo','Gonbo Rangjon'),('phugtal','Visiting Phugtal'),('when','When to go'),('stay','Where to sleep and what to carry'),('plan','One day, two days or a week'),('faq','Questions people ask')])}
{h2('glance','Lungnak at a glance')}
{tbl(['',''],[['Where','South-eastern Zanskar, Ladakh, just over Shinku La from Lahaul'],['Way in from Himachal','Jispa, Darcha, Shinku La (5,091 m)'],['Main places','Gonbo Rangjon, Kargyak, Testa, Purne, Phugtal'],['Jispa to Gonbo Rangjon','About 63 km, about 3½ hours'],['Season by road','Roughly June to early October'],['Permit','No Inner Line Permit for Indian citizens (carry photo ID)'],['Fuel','Fill up at Tandi or Keylong'],['Phone and cash','Expect no signal and no ATM after Darcha']]).replace('class="tbl"','class="tbl fit"')}
<style>.post .tbl.fit table{{min-width:0}}</style>
{h2('where','Where the Lungnak valley is')}
<p>Zanskar is a high, dry region of Ladakh, shaped roughly around three river valleys that meet near Padum, its main town. Lungnak is the south-eastern one. Two streams feed it. The Kargyak river (you will also see Kargiakh or Kurgiakh) comes down from near Shinku La. The Tsarap comes from the direction of Baralacha La, further east. They join below Purne village, and from there the river runs north-west through a narrow gorge towards Padum.</p>
<p>For a traveller coming from Himachal the important point is simple. You do not have to reach Padum, or even spend a night, to be in Zanskar. Ten minutes past the top of Shinku La you are already heading down into Lungnak.</p>
<p>A note on names, because maps disagree. Lungnak and Lungnag are the same valley. Gonbo Rangjon, Gombo Rangjon and Gumbok Rangan are the same mountain. Purne is often written Purney, and Phugtal as Phuktal. Zanskar itself was part of Kargil district until 2026, when it became a district of its own with its headquarters at Padum, so older pages still say Kargil.</p>
{fig('zanskar','A wide Zanskar valley with a patchwork of fields below bare brown mountains','Zanskar from above: green fields wherever water reaches, bare mountain everywhere else.')}
{h2('reach','Getting there from Jispa')}
<p>From the Manali side you drive through the <a href="{ATAL}">Atal Tunnel</a>, past Sissu, Tandi and Keylong, to <a href="jispa.html">Jispa</a>. That is about 92 km and three to four hours. Seven kilometres beyond Jispa, at Darcha, the Zanskar road leaves the Manali to Leh highway and starts climbing.</p>
{tbl(['Stretch','Distance','Driving time'],[['Manali to Jispa','about 92 km','3 to 4 hr'],['Jispa to Darcha','7 km','15 min'],['Darcha to Shinku La','about 38 km','1½ to 2 hr'],['Shinku La to Gonbo Rangjon','about 18 km','about 1 hr'],['Jispa to Gonbo Rangjon','about 63 km','about 3½ hr'],['Shinku La to Padum','about 102 km','5 to 6 hr']]).replace('class="tbl"','class="tbl fit"')}
<p>Treat the times as dry-weather times. The road is largely built but still rough in places, snow-melt streams run across it, and they rise through the afternoon. A vehicle with good ground clearance, a driver who knows the road, or both, make a real difference. The full details of the climb, the checkpost and the pass are in our <a href="{SHK}">Manali to Shinku La guide</a>.</p>
{tip('Do not try this from Manali in one day.','It is about 155 km to Gonbo Rangjon and a jump of more than 3,000 m to the pass. Sleep in Lahaul first.')}
{h2('route','Down the valley, stop by stop')}
<p>This is the order you meet things in as you come down from the pass towards Padum.</p>
<h3>The descent from Shinku La</h3>
<p>North of the pass the colours change quickly. Lahaul's dark rock and grass give way to pale, wide, open country. There are few buildings for a long stretch, and the river grows beside you as side streams come in.</p>
<h3>Gonbo Rangjon</h3>
<p>About 18 km below the pass, a single tower of rock stands up from the flat valley floor. It is the sight most people come for, and it has its own section below.</p>
<h3>Kargyak</h3>
<p>Kargyak, at about 4,120 m, is usually described as the first village in Zanskar after Shinku La. It is a small farming village of whitewashed houses, on the old walking route between Darcha and Padum that trekkers used long before there was a road. Treat it as someone's home rather than a viewpoint: ask before photographing people, and do not walk across fields.</p>
<h3>Testa</h3>
<p>Further down, at about 3,980 m, Testa sits on a level shelf above the Kargyak river. It is another small village, and a good example of how life here is arranged around the short growing season.</p>
<h3>Purne</h3>
<p>Purne is where the Kargyak and Tsarap rivers meet, and it is the practical base of the lower valley. Trekkers and pilgrims stop here because it is the usual starting point for Phugtal, and it has homestays and simple places to stay. It is lower than the upper villages, which helps with sleep.</p>
<h3>On to Padum</h3>
<p>Beyond Purne the road follows the Lungnak river through its gorge, past villages in the Ichar and Raru area, and opens into the broad central valley around Padum. From there you can visit the monasteries of Karsha, Stongdey and Sani.</p>
{fig('blog_hero','A jeep on a gravel stretch below bare mountains on a high Himalayan road','Long empty stretches are normal on this side. Carry what you need, including water and warm layers.')}
{h2('gonbo','Gonbo Rangjon')}
<p>Gonbo Rangjon rises to <strong>5,520 m (18,110 ft)</strong> from a base of about 4,500 m, with no ridge joining it to the mountains around it. The communities of Lungnak and Zanskar hold it sacred. Nobody visiting with us climbs it, and you should not either.</p>
<p>What you can do is walk. A flat path leads towards the base, past mani walls and prayer flags, and a 3 to 4 km round trip is enough to see how the peak changes as you move. Walk the sacred circuit clockwise and keep mani walls on your right. At this height, walk slowly even though the ground is level.</p>
<p>If you only have one day in Zanskar, make it this one. Our <a href="experience-gompa.html">Gonbo Rangjon day trip</a> leaves Jispa at 6 am and is back by about 5 pm. It costs ₹3,999 per person with four guests, with the 4x4, driver-guide, fuel, breakfast and lunch; your night at Outdoors is separate.</p>
{h2('phugtal','Visiting Phugtal')}
<p>Phugtal monastery is built into the mouth of a huge cave in a cliff above the Tsarap, with rooms stacked down the rock beneath it. The cave was a place of retreat long before the present buildings; today it is a working monastery of the Gelug school, with monks and a school to support.</p>
<p>This used to be a walk of a few hours from Purne. That changed last year, when a road was built almost all the way to the monastery. You still cannot drive to the door, but only about <strong>1.5 km</strong> is left on foot each way. Many older guides and maps still describe the long walk.</p>
<p>The last stretch is short, but you are close to 4,000 m, so take it slowly. A new mountain road can also be blocked by slides or water, so ask in Purne how far vehicles are getting that day.</p>
<ul><li>Carry water and wear shoes with grip.</li>
<li>Dress modestly, take your shoes off where asked and ask before photographing monks or prayer rooms.</li>
<li>There is a basic guest house by the monastery, but beds are limited. Do not count on one without arranging it.</li></ul>
<p>The walk is now easy to fit in, but the drive is not. Phugtal is still too far for a day trip from Jispa. Our <a href="experience-zanskar.html">seven-day Zanskar Expedition</a> drives to Purne one day and visits Phugtal the next before carrying on to Padum.</p>
{h2('when','When to go')}
<p>The valley's visiting season is set by the pass.</p>
{tbl(['Months','What it is like'],[['November to April','Shinku La is closed by snow. Do not plan a road trip into Lungnak.'],['May','The pass may open with limits, such as 4x4 only and fixed hours. Very cold, deep snow at the top.'],['June','The road usually opens properly. Streams run high in the afternoon.'],['July and August','The most reliable road. Fields are green and villages are busy.'],['September','Our favourite: clear air, harvest colours and fewer vehicles.'],['October','Beautiful and cold. An early snowfall can close the pass with little warning.']]).replace('class="tbl"','class="tbl fit"')}
<p>Even in July, mornings are cold and the sun is fierce by noon. Bring a warm layer, a windproof jacket, a hat, sunglasses and sunscreen.</p>
{h2('stay','Where to sleep and what to carry')}
<p>Accommodation in Lungnak is simple: village homestays, a few camps, and basic rooms around Purne. Expect shared meals, early nights, limited power and toilets that may not be what you are used to. That is part of the reason to stay. In summer, ask ahead if you can, because a small village has only a few beds.</p>
<p>Altitude matters more here than comfort. Jispa is at 3,200 m, Kargyak at about 4,120 m. Going straight from Manali to a night in the upper valley is how people end up with a bad headache far from a hospital. Spend at least one night in Jispa or Keylong first, and two if you are going on for several days. If someone has a severe headache, vomits or gets confused, go down.</p>
<ul><li><strong>Documents:</strong> original photo ID and vehicle papers for the Darcha checkpost. Foreign nationals should check the current rules before travelling.</li>
<li><strong>Money and fuel:</strong> enough cash for the whole trip and a full tank from Tandi.</li>
<li><strong>Power and maps:</strong> a charged power bank and offline maps. Tell someone at home you will be out of reach.</li>
<li><strong>Health:</strong> your own medicines, water and some food in case a stream holds you up.</li>
<li><strong>Rubbish:</strong> bring it back with you. These villages have no way to deal with it.</li></ul>
{h2('plan','One day, two days or a week')}
<h3>One day from Jispa</h3>
<p>Cross Shinku La early, see Gonbo Rangjon, eat by the river and be back over the pass before the streams rise. You will have seen the upper valley, not all of it.</p>
<h3>Two or three days</h3>
<p>Drive to Purne with a stop at Gonbo Rangjon, sleep there, visit Phugtal the next morning, then either stay a second night or head back towards Jispa if the road and your legs allow. This suits people who have their own vehicle and have already acclimatised.</p>
<h3>A week</h3>
<p>Add Padum and the monasteries, and keep one spare day for weather. Our expedition runs from mid-June to September, with three nights in Jispa and three in Zanskar homestays and camps, from ₹35,999 per person plus taxes, for four to eight guests.</p>
{fig('j_autumn','Glass domes beside the Bhaga river at Jispa in autumn','YOLO Outdoors in Jispa: the night before Lungnak, and the hot meal after it.')}'''
F=[('Where is the Lungnak valley?',['In south-eastern Zanskar, Ladakh, on the north side of Shinku La. From Himachal you reach it through Jispa and Darcha. Its river flows north-west to Padum.']),
 ('How far is the Lungnak valley from Jispa?',['Shinku La, the way in, is about 45 km from Jispa. Gonbo Rangjon, inside the valley, is about 63 km, or about three and a half hours.']),
 ('Can I visit the Lungnak valley in a day?',['You can reach Gonbo Rangjon from Jispa and return in one long day in summer. You cannot fit in Phugtal as well; plan at least one night in the valley for that.']),
 ('How do I get to Phugtal monastery?',['Drive to Purne in the Lungnak valley and take the new road towards the monastery. About 1.5 km is left on foot each way. There is a basic guest house by the monastery with limited beds.']),
 ('When is the Lungnak valley open?',['By road from Himachal, roughly June to early October, when Shinku La is open. As of December 2026 the pass is closed for winter.']),
 ('Do I need a permit for the Lungnak valley?',['Indian citizens need no Inner Line Permit on the Darcha to Shinku La route. Carry original photo ID for the checkpost. Foreign nationals should check the current rules.'])]
post(LUNG,'Lungnak Valley, Zanskar: Gonbo Rangjon, Villages & Phugtal (2027)',
 'A guide to the Lungnak (Lungnag) valley in Zanskar: how to reach it from Jispa over Shinku La, Gonbo Rangjon, Kargyak, Purne, Phugtal and when to go.',
 'zanskar','A wide Zanskar valley with fields below bare mountains','Journal · Valley guide','Lungnak Valley',
 'The first valley of Zanskar beyond Shinku La: a sacred rock tower, small villages and a monastery built into a cliff.',
 [('From Jispa','63 km'),('Way in','Shinku La'),('Season','Jun – Oct'),('Peak','5,520 m')],'9 min read',A,F,
 [SHK,('experience-gompa.html','j_snowriver','Gonbo Rangjon day trip','The lone sacred peak beyond the pass'),('experience-zanskar.html','zanskar','The Zanskar Expedition','Seven days to Phugtal and Padum')],
 'See Lungnak from Jispa','Acclimatise by the river at YOLO Outdoors, then cross Shinku La with a driver who knows the road. Trips run in summer; tell us your dates.',
 btn('See the Zanskar Expedition','experience-zanskar.html')+btn('Ask about Lungnak on WhatsApp',WAQ("Hi YOLO, I'm planning a trip to the Lungnak valley. Can you help with the road and a stay?"),True,True),
 date='2026-12-17',datestr='17 December 2026')

# ======================= 7. ROHTANG PASS PERMIT =======================
# Sources (21 Dec 2026): rohtangpermits.hp.gov.in (Informatory screens, Refund policy), Wikipedia "Rohtang Pass" and "Marhi",
# The Tribune on Tuesdays opening. Rohtang status from data/road-status.json. Prices and Gulaba distance from the site's own pages.
A=f'''<p><strong>The short answer:</strong> to drive a vehicle up to Rohtang Pass (3,978 m, about 51 km from Manali) you need an online permit from the Himachal government portal, <strong>rohtangpermits.hp.gov.in</strong>. For a car, jeep or MUV it costs ₹500 plus a ₹50 congestion charge, it is good for one day there and back, and you can only book it for the next two days. About 1,200 permits are issued a day, in two batches at 10 am and 4 pm. The pass is open from about 15 May to 10 December, except Tuesdays, and is now <a href="atal-tunnel-road-status.html">closed for the season</a>. If you only want to get to Lahaul, you do not need it at all: the <a href="{ATAL}">Atal Tunnel</a> goes under the pass and needs no permit.</p>
<p>We run <a href="social.html">YOLO Social</a> in Old Manali and <a href="outdoors.html">YOLO Outdoors</a> on the far side of the mountain in Jispa, so Rohtang is the pass we look up at every summer. The permit causes more confusion than the road. This guide sets out what the official portal actually says, and what we tell guests who ask.</p>
{toc([('glance','The Rohtang permit at a glance'),('who','Who needs a permit'),('apply','How to apply, step by step'),('rules','Fees, quota and rules'),('tuesday','Is Rohtang closed on Tuesdays?'),('when','When Rohtang is open'),('drive','The drive up from Manali'),('tunnel','Rohtang or the Atal Tunnel?'),('tips','Tips from our team'),('faq','Questions people ask')])}
{h2('glance','The Rohtang permit at a glance')}
<style>.post .tbl.fit table{{min-width:0}}</style>
{tbl(['',''],[['Official website','rohtangpermits.hp.gov.in (District Administration Kullu)'],['Cost for a car, jeep or MUV','₹500 permit fee + ₹50 congestion charge'],['Buses and heavy vehicles','₹500 permit fee + ₹100 congestion charge'],['Valid for','One day, there and back'],['Book how far ahead','Only the next two days'],['Daily quota','800 petrol and 400 diesel vehicles'],['When permits are released','10:00 and 16:00 (half the quota each time)'],['Vehicle age','Not more than 10 years from registration'],['Refunds','None once paid'],['Pass height','3,978 m (13,051 ft)'],['From Manali','About 51 km'],['Season','About 15 May to 10 December'],['Weekly closure','Tuesday']]).replace('class="tbl"','class="tbl fit"')}
{h2('who','Who needs a permit')}
<p>The permit is for the <strong>vehicle</strong>, not for each person. If you are driving your own car, or hiring a taxi, the car going up to the pass needs one. Passengers do not need separate passes, but each person should carry a valid photo ID, because the details on the permit are checked against real documents at the barrier.</p>
<p>The portal offers two kinds of Rohtang permit:</p>
<ul><li><strong>Rohtang Pass Permit</strong>, the normal one for a day visit. This is the one almost everyone needs. Each vehicle can get at most three of these in a week (counted Tuesday to Monday).</li>
<li><strong>Special Rohtang Pass Permit</strong>, listed for private vehicles only. It has its own small quota of 60 petrol and 40 diesel vehicles a day, it can be issued only once to a vehicle in the whole season, and it asks for your address details as well. Read the conditions on the portal before you choose it.</li></ul>
<p>Taxi drivers in Manali do this every day in season. If you are hiring a car with a driver, ask whether the permit is already in the fare and who is booking it, so that nobody books twice and nobody forgets.</p>
<p>Driving <strong>over the pass</strong> and down the far side into Lahaul also needs a permit. Its conditions are not the same as the day-visit permit, so check the portal or ask us before you plan that route.</p>
<p>You do <strong>not</strong> need a Rohtang permit for the Atal Tunnel, for Solang Valley, or for the road through the tunnel to Sissu, Keylong and Jispa. The same portal also issues permits for Hamta Pass, which is a separate trip; see our <a href="experience-hampta.html">Hampta Pass trek</a>.</p>
{h2('apply','How to apply, step by step')}
<ol><li><strong>Open the official site</strong>, rohtangpermits.hp.gov.in. Older guides and some booking apps still give an address ending in nic.in. Type the address yourself rather than following an ad, because several look-alike sites take a booking fee on top.</li>
<li><strong>Pick the permit type</strong>: the normal Rohtang Pass Permit unless you have a reason to use the special one.</li>
<li><strong>Choose the date.</strong> Only the next two days can be booked. You cannot book a week ahead, so plan the day you go up once you are in or near Manali.</li>
<li><strong>Be ready at release time.</strong> Half the day's permits open at 10:00 and the other half at 16:00. In June and over long weekends they go quickly.</li>
<li><strong>Enter the vehicle and driver details</strong> exactly as on the documents: registration number, registration date, fuel type, the pollution (PUC) certificate and a photo ID. A mismatch means you are turned back at the barrier.</li>
<li><strong>Pay online.</strong> The permit is issued only after the payment gateway confirms the payment.</li>
<li><strong>Print it.</strong> The portal says a printout is compulsory. Do not rely on a screenshot on your phone; there is no network for long stretches of this road anyway.</li></ol>
{tip('If the payment fails:','the portal says to wait 72 hours for an automatic refund, then email the refund address given on its Refund Policy page with your bank transaction ID, the transaction date, the permit date, the vehicle number and your mobile number. Successful bookings are not refunded, even if the road closes, so check the weather before you pay.')}
{h2('rules','Fees, quota and rules')}
<p>These are the figures on the official portal as of December 2026. They are set by the administration and can change, so check them again before you book.</p>
{tbl(['Vehicle','Permit fee','Congestion charge'],[['Car or jeep','₹500','₹50'],['MUV','₹500','₹50'],['Bus or heavy vehicle','₹500','₹100']]).replace('class="tbl"','class="tbl fit"')}
<ul><li><strong>The congestion charge</strong> is paid by every vehicle that crosses the Gulaba bridge, and it is valid for one day there and back.</li>
<li><strong>Daily limit:</strong> 800 petrol and 400 diesel vehicles, released 400 petrol and 200 diesel at 10:00 and the same again at 16:00. The cap comes from National Green Tribunal orders aimed at cutting traffic and pollution on the pass.</li>
<li><strong>Vehicle age:</strong> no more than 10 years from the registration date.</li>
<li><strong>Documents to carry:</strong> the printed permit, a valid photo ID, a valid PUC certificate and the vehicle's registration papers.</li>
<li><strong>Three a week:</strong> one vehicle can get at most three normal permits between a Tuesday and the following Monday.</li></ul>
{h2('tuesday','Is Rohtang closed on Tuesdays?')}
<p><strong>Yes.</strong> Rohtang is closed on Tuesdays for road maintenance, so plan your day trip for any other day of the week.</p>
<p>One note: when we read the official portal on 21 December 2026, after the season had ended, it did not list a weekly closure day. Check the portal again before you book. Build in a spare day too: snow, landslides or a heavy army convoy can close the road at short notice whatever the weekday.</p>
{h2('when','When Rohtang is open')}
<p>Rohtang has no fixed opening date. The Border Roads Organisation clears the snow each spring, and the administration opens the road to tourist vehicles once it is safe. The pass then stays open until the first heavy snow of autumn.</p>
{tbl(['Months','What to expect'],[['Mid-December to mid-May','Closed to tourist vehicles. In winter police often stop vehicles around Gulaba. Go to Solang, Gulaba or through the tunnel instead.'],['From about 15 May','The pass reopens, with tall walls of snow beside the road. Permits are in high demand.'],['June','Peak season and the longest queues. Book the moment permits open.'],['July to September','Monsoon months. Rain, fog and landslides on the way up; less snow at the top.'],['October','Clear, cold and quieter. Fresh snow can arrive any week.'],['November to about 10 December','Cold, with fresh snow likely. Heavy snow can close the road early, so check before you go.']]).replace('class="tbl"','class="tbl fit"')}
<p>If you want snow, May and June are the months, plus October and November after a fresh fall. Through the summer the snow at the top shrinks to patches and slopes higher up; do not expect snowfields everywhere in August.</p>
{fig('winter','Snow-covered mountains and terraced fields above a river in Lahaul at dusk','Lahaul in early winter, on the far side of the pass. When Rohtang is shut, the tunnel still gets you here.')}
{h2('drive','The drive up from Manali')}
<p>It is about 51 km from Manali to the top. Our day trip leaves at 5:30 am and, with a stop or two, reaches the top around 10 am; in June traffic can add a couple of hours. The road climbs in long bends out of the Beas valley, and the vegetation thins out as you go.</p>
<h3>Palchan and Kothi</h3>
<p>Just north of Manali the road to Rohtang splits from the road to Solang and the Atal Tunnel at Palchan. From here you are on the old pass road, climbing through Kothi with the Beas gorge below.</p>
<h3>Gulaba</h3>
<p>About 20 km from Manali, Gulaba is a wide, open slope and, at the Gulaba bridge, the place where the congestion charge is checked. In winter it is often as far up as vehicles are allowed, and it is a good snow spot in its own right; see our <a href="{SNOW}">snow guide</a>.</p>
<h3>Marhi</h3>
<p>Roughly halfway between Manali and the pass, at about 3,360 m, Marhi is a row of seasonal dhabas where buses and taxis stop. It is the last place for hot food and a toilet before the top, and the first on the way down. Most of it closes for the winter.</p>
<h3>The top</h3>
<p>At 3,978 m Rohtang is the watershed between the Beas, which rises on the Kullu side, and the Chandra on the Lahaul side, which flows on to become the Chenab. Look south and you see the green Kullu valley; look north and the bare, brown mountains of Lahaul. That contrast is the real reason to come. In season there are snow activities and adventure rides at the top, such as sledging, snow scooters and ski hire. Agree the price before you start.</p>
<p>The air is thin. Most people are fine for a couple of hours, but do not run about, keep drinking water and come down if anyone gets a bad headache or feels sick. Children and older travellers feel it more.</p>
{h2('tunnel','Rohtang or the Atal Tunnel?')}
<p>People often mix these up, so here they are side by side.</p>
{tbl(['','Rohtang Pass','Atal Tunnel'],[['What it is','A high pass, the old road over the mountain','A 9.02 km road tunnel under the same range'],['Height','3,978 m','About 3,000 to 3,100 m'],['From Manali','About 51 km','About 25 km to the south portal'],['Permit','Yes, online, for the vehicle','None'],['Season','About 15 May to 10 December, not Tuesdays','Most of the year; can close after heavy snow'],['Good for','A day trip to the top and back','Getting to Sissu, Keylong, Jispa and Leh']])}
<p>If your goal is Lahaul, use the tunnel. It is shorter, lower, open most of the year and has no permit. Keylong is about 71 km from Manali that way, against about 116 km over the pass. Rohtang is worth doing for its own sake, as a day out to stand on top of the range, but it is no longer the way to anywhere.</p>
{fig('atal','The north portal of the Atal Tunnel below a green mountainside','The Atal Tunnel north portal. No permit, and open when Rohtang is not.')}
{h2('tips','Tips from our team')}
<ul><li><strong>Book on the first evening.</strong> Arrive in Manali, rest, then try the 16:00 release for the day after tomorrow. That also gives you a night at 2,050 m before going to nearly 4,000.</li>
<li><strong>Leave early.</strong> Set off around 5:30 am. The queues build from mid-morning and the weather at the top is usually best before noon.</li>
<li><strong>Dress for winter even in June.</strong> A warm jacket, gloves, a hat, sunglasses and shoes that can get wet. Snow at the top is soft and slushy by midday.</li>
<li><strong>Carry water, snacks and cash.</strong> Do not count on an ATM or card payments above Manali, and the phone signal comes and goes.</li>
<li><strong>Check the weather the night before</strong> and again in the morning. A permit is not refunded if the road closes.</li>
<li><strong>Take your rubbish back.</strong> The pass takes up to 1,200 vehicles a day in season and has no way to clear what they leave.</li></ul>
<h3>Where to stay</h3>
<p>For a Rohtang day out, sleep in Manali. <a href="social.html">YOLO Social</a> is two minutes from the Old Manali market, and <a href="homes-manali.html">YOLO Homes Manali</a> has quiet rooms in the orchards above it. If you want to see the other side properly, go through the tunnel and spend a night or two in a glass dome at <a href="outdoors.html">YOLO Outdoors in Jispa</a>, 3,200 m up beside the Bhaga river. Our <a href="experience-rohtang.html">Rohtang day trip</a> runs in season from about ₹1,200 per person in a shared car from Manali, on days the road and permits allow.</p>
<p>The Jispa domes close from mid-January to the end of February; Social and Homes are open all year.</p>
{fig('j_autumn','Glass domes beside the Bhaga river at Jispa in autumn','YOLO Outdoors in Jispa: the Lahaul side of the mountain, through the tunnel.')}
<p class="by">Sources: the official permit portal rohtangpermits.hp.gov.in (permit information and refund pages, read on 21 December 2026); Wikipedia, "Rohtang Pass" and "Marhi". Figures can change; the portal has the final word.</p>
<p class="by">Cover photo: snow at the top of Rohtang Pass by Anshul24Sharma, <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>, via Wikimedia Commons.</p>'''
F=[('How do I get a Rohtang Pass permit?',['Apply online at rohtangpermits.hp.gov.in, the official Himachal portal. Choose the date (only the next two days can be booked), enter the vehicle and ID details, pay and print the permit. Permits are released at 10:00 and 16:00.']),
 ('What is the Rohtang permit fee?',['For a car, jeep or MUV it is ₹500 permit fee plus a ₹50 congestion charge. Buses and heavy vehicles pay ₹500 plus ₹100. The fee is not refunded once paid.']),
 ('Is Rohtang Pass closed on Tuesday?',['Yes. It is closed on Tuesdays for road maintenance, so plan for another day. Check the official portal before you book, as rules can change.']),
 ('Is Rohtang Pass open now?',['As of December 2026 it is closed for the winter. It usually reopens around 15 May and stays open until about 10 December, depending on snow. Check our <a href="atal-tunnel-road-status.html">road status page</a>.']),
 ('Do I need a Rohtang permit for the Atal Tunnel or Lahaul?',['Not for the tunnel. The Atal Tunnel needs no permit, and through it you can reach Sissu, Keylong and Jispa. Driving over Rohtang Pass into Lahaul does need a permit.']),
 ('How many vehicles are allowed to Rohtang each day?',['800 petrol and 400 diesel vehicles a day on the normal permit, with a small separate quota for the special permit. Each vehicle can get at most three normal permits a week.'])]
ROH='blog-rohtang-pass-permit.html'
POSTS[ROH]=('Rohtang Pass permit: how to apply, fees and rules','rohtang_top','Booking, the daily quota, Tuesdays and when it opens')
post(ROH,'Rohtang Pass Permit 2027: How to Apply Online, Fees, Tuesday Rule',
 'How to get a Rohtang Pass permit online: the official site, ₹500 + ₹50 fee, daily quota and release times, the Tuesday rule, when Rohtang opens and Rohtang vs Atal Tunnel.',
 'rohtang_top','Visitors on the snowfield at the top of Rohtang Pass, with snow peaks behind','Journal · Permit guide','Rohtang Pass permit',
 'What the official portal says, how to book it without a middleman, and when you do not need it at all.',
 [('Fee','₹500 + ₹50'),('Quota','1,200 a day'),('From Manali','51 km'),('Height','3,978 m')],'9 min read',A,F,
 [ATAL,SNOW,('experience-rohtang.html','rohtang_top','Rohtang day trip','Shared car from Manali, in season')],
 'Base yourself in Manali, or beyond the pass','Old Manali for an early start up the mountain, a glass dome in Jispa for the other side. Tell us your dates and we will tell you what the road is doing.',
 btn('Book a stay','index.html#book')+btn('Ask about Rohtang on WhatsApp',WAQ("Hi YOLO, I'm planning a trip to Rohtang Pass. Can you help with the permit, the road and a stay?"),True,True),
 date='2026-12-21',datestr='21 December 2026')

# ======================= 8. SISSU TRAVEL GUIDE =======================
# Sources (24 Dec 2026): site's own pages (distances, times, fuel at Tandi, north portal ban); Wikipedia "Sissu" (3,120 m, Khwaling, Palden Lhamo Dhar,
# Labrang Gompa, Gyephang Goh 5,870 m); The Tribune 3 and 19 Jan 2025 (2025 closure, helipad, rest of Lahaul open); Outlook Traveller 14 Jan 2026
# (2026 closure 20 Jan to 28 Feb, Losar and Halda). No notice for 2027 was found, so the post gives past dates only.
# Sissu to Keylong (31 km) and to Jispa (52 km) are the site's Manali distances subtracted.
SIS='blog-sissu-travel-guide.html'
POSTS[SIS]=('Sissu travel guide: lake, waterfall and winter closure','winter','The first village beyond the Atal Tunnel')
A=f'''<p><strong>The short answer:</strong> Sissu is a village in Lahaul at about 3,120 m, roughly 40 km and an hour and a half from Manali through the Atal Tunnel. People come for the waterfall across the Chandra river, the small lake beside the helipad, and snow in winter. You need no permit. It works well as a day trip, with one catch: the village closes to tourists for its winter festivals, this winter from 20 January 2027. The reopening date is not confirmed yet; in 2025 and 2026 it was closed until 28 February.</p>
<p>We run <a href="outdoors.html">YOLO Outdoors in Jispa</a>, further up the same road, and two stays in Manali, so Sissu is on our way in both directions. This guide covers what there is to see, how long to give it, when to go, and when to leave the village alone.</p>
{toc([('glance','Sissu at a glance'),('reach','How to reach Sissu from Manali'),('see','What to see in Sissu'),('winter','Sissu in winter: snow and the closure'),('when','Best time to visit'),('day','A day trip from Manali, hour by hour'),('stay','Where to stay'),('tips','Practical tips'),('faq','Questions people ask')])}
{h2('glance','Sissu at a glance')}
{tbl(['',''],[['Where','Lahaul valley, on the right bank of the Chandra river, Himachal Pradesh'],['Height','About 3,120 m (10,235 ft)'],['From Manali','About 40 km, 1½ hours on a clear day'],['Permit','None through the Atal Tunnel'],['Known for','The waterfall, the lake, winter snow, Raja Ghepan'],['Time needed','Two to three hours for the village; half a day with the drive'],['Best months','June to October for green fields and gold trees; December to mid-January for snow'],['Closed to tourists','From 20 January 2027; reopening date not confirmed yet'],['Next fuel','Tandi, then Keylong']]).replace('class="tbl"','class="tbl fit"')}
<style>.post .tbl.fit table{{min-width:0}}</style>
{h2('reach','How to reach Sissu from Manali')}
<p>There is one road and it is easy to follow. Leave Manali past Palchan and Solang, climb to the south portal of the <a href="{ATAL}">Atal Tunnel</a>, drive the 9 km under Rohtang, and turn down the valley on the other side. Sissu is a few kilometres beyond the north portal.</p>
{tbl(['From Manali to','Distance','Time on a clear day'],[['Solang','about 14 km','30 to 40 min'],['Atal Tunnel, south portal','about 25 km','45 min'],['Sissu','about 40 km','1½ hr'],['Keylong','about 71 km','2 to 2½ hr'],['Jispa','about 92 km','3 to 4 hr']])}
<p><strong>By car or taxi:</strong> any car can make the drive when the road is dry. After snow, police often let only 4x4 vehicles through, or ask for chains. Agree with a taxi driver before you leave whether the price covers waiting time and a stop at Solang.</p>
<p><strong>By bus:</strong> Himachal's state buses (HRTC) between Manali and Keylong use this road and pass Sissu. There are only a few a day, times change with the season, and the service stops when snow closes the road. Ask at the Manali bus stand the day before, and ask about the last bus back.</p>
<p><strong>Permit:</strong> none if you come through the tunnel. The Rohtang permit is only for driving over the old pass. If that is your plan, read our <a href="{ROH}">Rohtang permit guide</a>.</p>
{tip('Do not stop at the tunnel mouth.','In April 2026 the district banned stopping, parking and gathering around the north portal because of avalanche risk. Treat it as still in force. Drive on to Sissu, which is only minutes away.')}
{h2('see','What to see in Sissu')}
<h3>The waterfall</h3>
<p>You will see it before you reach the village: a long white drop down the cliff on the far side of the Chandra. Its local name is Palden Lhamo Dhar, after the goddess Palden Lhamo, and the monastery in nearby Labrang village is dedicated to her too. In summer it is loud with snowmelt. In deep winter it freezes.</p>
<p>The best view is the free one, from the village side of the river, where you can see the whole fall at once. There is a footbridge across the Chandra and a rough path towards the base, but the rocks are slippery and guides disagree on how long the walk takes. Ask in the village whether the path is in use before you start. Do not climb or bathe at the fall: people here hold it sacred.</p>
<h3>Sissu lake and the helipad</h3>
<p>The lake is small and sits right next to the helipad, close to the road. On a still day it reflects the mountains. It is an easy, flat stop for children and older parents. Keep to the paths, and leave the helipad clear if anyone asks you to.</p>
<p>In the season you may find a zipline across the river, ATV rides, and snow tubes and skis for hire in winter. Operators come and go, so we have not printed prices. Settle the price and the length of the ride first, and look at the harness and helmet before you pay.</p>
<h3>Raja Ghepan at Shashin</h3>
<p>Raja Ghepan, also written Gyephang, is the most important deity of Lahaul, and his home is Shashin, the village next to Sissu. The mountain east of Sissu, Gyephang Goh (5,870 m), carries his name. Every few years the deity is taken in procession through the valley.</p>
<p>This is a living place of worship, not a viewpoint. We have read different accounts of whether visitors may go inside, so ask someone from the village first, dress modestly, and do not photograph the deity or the inside of the temple without permission.</p>
<h3>Labrang and the fields</h3>
<p>If you have an extra hour, spend it walking. The villages around Sissu, Labrang and Shashin among them, sit among fields and willows above the river. This is what most day visitors miss while they queue at the lake. Stay on the tracks, as the fields are people's income for the year.</p>
{fig('atal','The north portal of the Atal Tunnel below a green mountainside in Lahaul','The Lahaul side of the Atal Tunnel in summer. Sissu is a few kilometres down the valley from here.')}
{h2('winter','Sissu in winter: snow and the closure')}
<h3>Is there snow?</h3>
<p>Usually, yes. Lahaul gets drier, colder snow than Manali and keeps it longer, so Sissu is often white in December when Manali town is still green. For other places to find it, see our guide to <a href="{SNOW}">snow near Manali</a>.</p>
<p>The road is the harder question. After a heavy fall the tunnel road can shut for a day or two while it is cleared, and then open to 4x4 vehicles first. Our team updates the <a href="atal-tunnel-road-status.html">live road status page</a>, which has a separate line for Sissu and the weather there. Look at it on the morning you leave, not the night before.</p>
<h3>Why Sissu closes to tourists</h3>
<p>Midwinter is when Lahaul holds its own festivals. Families are home, the farm work is done, and these are days of worship. The village council, together with the temple and monastery committees, has asked for quiet, and has stopped tourism in the panchayat area for those weeks:</p>
{tbl(['Winter','Closed to tourists','What was reported'],[['2025','From mid-January to 28 February','All tourism activity in the Sissu panchayat, including the helipad'],['2026','20 January to 28 February','All tourism activity, for observances including Losar and Halda'],['2027','From 20 January','Reopening date not confirmed as of 24 December 2026']])}
<p>Do not book a room in Sissu for late January or February. The last two closures ended on 28 February, but wait for the reopening date before you plan around that. We will update this page when we have it.</p>
<p>In 2025 the local MLA said the closure covered only the Sissu panchayat area and that visitors were welcome in the rest of Lahaul and Spiti. So it is a closure of one village area, not of the valley. If you drive past in those weeks, keep going: no picnic stop, no loud music, no drone.</p>
{h2('when','Best time to visit')}
{tbl(['Months','What you get','Keep in mind'],[['April to May','Snow melting, waterfall building up, fewer people','Patches of old snow and mud; cold nights'],['June to September','Green fields, a full waterfall, long days','Busy weekends. Rain on the Manali side can bring landslides in July and August'],['October','Clear air, gold willows and poplars','Cold as soon as the sun drops'],['November','Quiet and brown, first snow possible','Call ahead to check what is open'],['December to 19 January','The best chance of snow with the village open','Road limits after snowfall; very cold; crowded around New Year'],['20 January to February','Deep winter','Closed to tourists from 20 January 2027']])}
<p>For one pick, we would choose a weekday in late September or early October. The road is at its easiest, the light is clear and the summer crowds have thinned. For snow, come in December or the first half of January and keep a spare day in Manali in case the road shuts. Our <a href="{JAN}">Manali in January</a> guide covers that side of the trip.</p>
{h2('day','A day trip from Manali, hour by hour')}
{tbl(['Time','Plan'],[['7:30 am','Check the road status, fill up and leave Manali'],['9:00 am','Through the tunnel and down to Sissu, before the queue builds'],['9:15 am','Tea and breakfast at a dhaba, looking at the waterfall'],['10:00 am','The lake, then a walk through the fields towards Shashin'],['12:00 noon','Turn back, or carry on to Tandi and Keylong if the road is good'],['1:30 pm','Lunch, with a stop at Solang on the way down'],['4:00 pm','Back in Manali before the road ices over']]).replace('class="tbl"','class="tbl fit"')}
<p>In winter, treat the turn-back time as fixed. Roads above Manali start to refreeze from about 4 pm, and most people who get stuck are on their way back.</p>
<p>If you go on to Keylong, about 31 km past Sissu, you will need the whole day. Beyond that, do not try to be back in Manali the same evening. Stay a night.</p>
{h2('stay','Where to stay')}
<p><strong>In Sissu:</strong> there are a few small hotels, homestays and camps. Staying gives you the lake in the early morning before the day visitors arrive. Phone ahead between November and April to check that a place is open.</p>
<p><strong>In Manali, for a day trip:</strong> <a href="social.html">YOLO Social</a> is a sociable place in Old Manali with a café and rooftop, good if you want to share a taxi. <a href="homes-manali.html">YOLO Homes Manali</a> is quieter, in the orchards, and suits families.</p>
<p><strong>In Jispa, to see more of Lahaul:</strong> about 52 km past Sissu, <a href="outdoors.html">YOLO Outdoors</a> has glass domes beside the Bhaga river at 3,200 m. It is almost the same height as Sissu but far from the day crowds. The domes are open until mid-January and closed from then to the end of February. Read more in our <a href="jispa.html">Jispa guide</a>.</p>
{fig('j_autumn','Glass domes beside the Bhaga river at Jispa in autumn','Jispa in autumn, about 52 km past Sissu. Stay here if you want a night in Lahaul rather than a day.')}
<p>If you would rather not drive, our <a href="experience-manali-jispa.html">Beyond the Tunnel trip</a> stops in Sissu on the way to Jispa and runs for two to four days. In snow season, look at <a href="experience-lahaul-winter.html">Lahaul in Winter</a>.</p>
{h2('tips','Practical tips')}
<ul><li><strong>Dress for a different place.</strong> Sissu is more than 1,000 m above Manali and the wind comes straight down the valley. Bring a warm layer and a windproof one, even in June.</li>
<li><strong>Go gently.</strong> At 3,120 m you may feel short of breath or get a mild headache. Walk slowly and drink water. If someone feels properly unwell, head back down.</li>
<li><strong>Fuel and cash.</strong> Fill up in Manali. The next pump is at Tandi. Carry cash. Keylong has ATMs, but it is another 31 km.</li>
<li><strong>Take your rubbish back.</strong> A small village cannot deal with what a holiday weekend leaves behind.</li>
<li><strong>Ask before you photograph</strong> people, homes and temples, and ask before you fly a drone anywhere near the helipad or a place of worship.</li></ul>
{tip('Going today?','Check the <a href="atal-tunnel-road-status.html">road status from Manali to Sissu and Jispa</a> first. It shows what kind of vehicle can get through and when our team last checked.')}
<p class="by">Tunnel photo: Atal Tunnel north portal by Jagseer S Sidhu, <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>, via Wikimedia Commons. Closure dates: The Tribune (January 2025) and Outlook Traveller (January 2026).</p>'''
F=[('How far is Sissu from Manali?',['About 40 km through the Atal Tunnel, or roughly an hour and a half on a clear day. Allow much longer on winter weekends and around New Year, when queues build at the tunnel.']),
 ('Is Sissu open for tourists in winter?',['This winter it is open until 19 January 2027, when the road allows, and closed to tourists from 20 January for the village’s winter festivals. The reopening date is not confirmed yet; in 2025 and 2026 the closure ended on 28 February.']),
 ('Is a permit required for Sissu?',['No, not if you come through the Atal Tunnel. The Rohtang permit applies only if you drive over Rohtang Pass. See our <a href="blog-rohtang-pass-permit.html">Rohtang permit guide</a>.']),
 ('Does Sissu get snow, and when?',['Yes. Snow is likely from December and often stays on the ground for weeks. December to 19 January is the best window this winter, because the village closes to tourists from 20 January 2027.']),
 ('Can I visit Sissu and come back to Manali the same day?',['Yes, it is an easy day trip. Leave by 7:30 am, spend the morning at the lake and in the villages, and start back around noon in winter so that you are down before the road refreezes.']),
 ('Is Sissu or Jispa better for a night in Lahaul?',['Sissu is closer and suits a short visit. <a href="jispa.html">Jispa</a> is about 52 km further, quieter and darker at night, and a better base for Deepak Tal and Shinku La. The road to Jispa passes through Sissu, so you can see both.'])]
post(SIS,'Sissu Travel Guide: Lake, Waterfall, Snow & Closure (2027)',
 'Sissu, Lahaul: distance from Manali, the lake and waterfall, snow, the best months, a day plan and the winter closure to tourists, from a team based nearby.',
 'winter','Snow-covered mountains above a river valley in Lahaul at dusk','Journal · Travel guide','Sissu travel guide',
 'The first village beyond the Atal Tunnel: a waterfall, a small lake and a lot of sky. How to visit well, and when to stay away.',
 [('From Manali','40 km'),('Height','3,120 m'),('Permit','None'),('Time needed','Half a day')],'10 min read',A,F,
 [ATAL,SNOW,('experience-manali-jispa.html','j_autumn','Beyond the Tunnel','Manali to Jispa, two to four days')],
 'See more of Lahaul than one stop','Start in Old Manali or the orchards, or wake up in a glass dome in Jispa. Tell us your dates and we will tell you what the road is doing.',
 btn('Book a stay','index.html#book')+btn('Ask about Sissu on WhatsApp',WAQ("Hi YOLO, I'm planning a trip to Sissu. Can you help with the road and a stay?"),True,True),
 date='2026-12-24',datestr='24 December 2026')

# ======================= 9. GLASS DOMES NEAR MANALI =======================
# Every figure is from facts.py, the owner's confirmed list in the office, or the dome cards on outdoors.html. "Glamping" stays in titles and meta only.
DOM='blog-glass-domes-near-manali.html'
POSTS[DOM]=('Glass domes near Manali: a night in Jispa','j_snowfall','Six heated domes on the Bhaga river')
A=f'''<p><strong>The short answer:</strong> our glass domes are in Jispa, in the Lahaul valley, {MANALI_JISPA_TIME} by road from Manali through the Atal Tunnel. There are six of them at {JISPA_ALT}, each heated, each with a glass front, on our own stretch of the Bhaga riverbank. Rates start at ₹10,000 a night. This winter the last night is 15 January 2027, and the domes then stay closed to the end of February.</p>
<p>They are not in Manali itself, and that is the point of them. We run these domes, so this guide covers what we get asked most: which dome to pick, what winter is like, and how to get here.</p>
{toc([('glance','The domes at a glance'),('why','Why a dome in Lahaul'),('pick','The six domes, and which to pick'),('winter','Winter in a dome'),('around','Around the domes'),('reach','Getting there'),('book','How to book'),('faq','Questions people ask')])}
{h2('glance','The domes at a glance')}
{tbl(['',''],[['Where','Jispa, Lahaul, Himachal Pradesh, on the Manali–Leh highway'],['Height',JISPA_ALT],['The domes','Six geodesic domes, 7 m across, heated, each with a glass front and its own bathroom'],['Also on site','One wooden cottage for groups'],['Season','Open about ten months; closed '+JISPA_CLOSED],['Last night this winter','15 January 2027'],['Check in and out',OUTDOORS_CHECKIN+' and '+OUTDOORS_CHECKOUT],['Price','From ₹10,000 a night'],['Book','<a href="outdoors.html#book">Online</a>, or WhatsApp '+PHONE_TXT]]).replace('class="tbl"','class="tbl fit"')}
<style>.post .tbl.fit table{{min-width:0}}</style>
{h2('why','Why a dome in Lahaul')}
<p>Beyond the Atal Tunnel the valley opens up. The trees thin out, the mountains turn bare, and the air gets thin and clear. A glass front lets you stay in the middle of that and still be warm. The view is the first thing you see when you wake up, and the river runs just below.</p>
{fig('j_window','The river and snowy cliffs through a dome window','The Bhaga and the cliffs opposite, from inside a dome.')}
{h2('pick','The six domes, and which to pick')}
{tbl(['Dome','Guests','Choose it for'],[['Couples’ Retreat (two)','2','A king bed facing the river and a clear ceiling panel'],['Riverside Vista (one)','2','The spot closest to the water, with floor-to-ceiling glass'],['Dome Loft (one)','2','Two levels: a sleeping loft, a reading nook and a skylight'],['Family &amp; Friends (two)','4','A double and single beds, with wide mountain views'],['The cottage','4','Wooden walls, several beds and a private deck']]).replace('class="tbl"','class="tbl fit"')}
<p>You can see photos of each one on the <a href="outdoors.html#rooms">YOLO Outdoors page</a>. If you are not sure, send us your dates and who is coming, and we will tell you what is free.</p>
{h2('winter','Winter in a dome')}
<p>Nights in Jispa drop below zero from October. The domes are heated and the dome fabric is rated to -30°C, so the cold stays outside. Bring thermals, a down or fleece jacket, warm socks and a windproof layer for when you step out.</p>
<p>We close every year from {JISPA_CLOSED}. If you want snow on the valley this winter, plan your stay up to the night of 15 January 2027.</p>
{fig('j_snowfall','Domes in falling snow beside the river','Snowfall at the domes.')}
<p>Staying lower down? Read <a href="{JAN}">Manali in January</a> and our <a href="{SIS}">Sissu guide</a>, which has this winter’s closure dates for the village.</p>
{h2('around','Around the domes')}
<ul><li><strong>The cafe</strong> is the A-frame with the blue roof. The kitchen cooks Himachali thalis, breakfasts and valley trout; <a href="jispamenu.html">see the menu</a>.</li>
<li><strong>The fire pit</strong> is where people end up after dark.</li>
<li><strong>The sky.</strong> There are no streetlights. The Milky Way is best from May to November; our <a href="experience-stargazing.html">stargazing page</a> says what you can see each season.</li>
<li><strong>The village and the passes.</strong> Our <a href="jispa.html">Jispa guide</a> covers what is nearby.</li></ul>
{h2('reach','Getting there')}
<p>Drive up from Manali through the <a href="{ATAL}">Atal Tunnel</a>, past Sissu and Keylong. Leave by 7 or 8 in the morning and you arrive comfortably by noon. If you are coming from Delhi, sleep a night in Manali on the way: it breaks the journey and helps you get used to the height.</p>
<p>In winter the road can change from one day to the next, and heavy snow can shut it for a day or two. Look at our <a href="atal-tunnel-road-status.html">road status page</a> before you set off, and keep a spare day.</p>
{h2('book','How to book')}
<p>Choose your dates on the <a href="outdoors.html#book">YOLO Outdoors page</a> and you will see the domes that are free, with the exact price. If you would rather talk to someone first, WhatsApp or call {PHONE_TXT}.</p>'''
F=[('Are the glass domes in Jispa heated?',['Yes. Every dome is heated, and the dome fabric is rated to -30°C.']),
 ('Are there glass domes in Manali itself?',['Ours are in Jispa, not in Manali town. The drive is '+MANALI_JISPA_TIME+' through the Atal Tunnel. In Manali we have rooms at <a href="social.html">YOLO Social</a> and <a href="homes-manali.html">YOLO Homes Manali</a>.']),
 ('How much does a dome in Jispa cost?',['From ₹10,000 a night. The rate depends on the dome and your dates.']),
 ('When are the Jispa domes closed?',['From '+JISPA_CLOSED+'. This winter the last night is 15 January 2027.']),
 ('Do the domes have private bathrooms?',['Yes. Every dome has its own bathroom.']),
 ('Is the road to Jispa open in winter?',['On most days, but it changes with the snow. Our <a href="atal-tunnel-road-status.html">road status page</a> shows the latest update from our team, and you can message us on the day you travel.'])]
post(DOM,'Glass Domes and Glamping near Manali: Jispa, Lahaul',
 'Six heated, glass-front domes on the Bhaga river at Jispa, 3,200 m. Which dome to pick, what winter is like, prices and how to book.',
 'j_riverdomes','White domes on the bank of the Bhaga River at sunset, Jispa','Journal · Stays','Glass domes near Manali',
 'Six heated domes on the Bhaga river in Jispa, on the far side of the Atal Tunnel. Which one to pick, and when to come.',
 [('Where','Jispa, Lahaul'),('Height',JISPA_ALT),('From','₹10,000 a night'),('Last night','15 January')],'5 min read',A,F,
 [JAN,SIS,('experience-stargazing.html','night','Stargazing in Jispa','What you can see, month by month')],
 'Wake up on the Bhaga','Tell us your dates and who is coming. We will tell you which dome is free and what the road is doing.',
 btn('Check dates','outdoors.html#book')+btn('Ask about the domes',WAQ("Hi YOLO, I'd like to stay in a glass dome in Jispa. Which ones are free?"),True,True),
 date='2026-12-27',datestr='27 December 2026')

# ======================= 10. MANALI TO LEH ROAD STATUS 2027 (update monthly) =======================
# Sources (28 Dec 2026). Opening: The Tribune 27 Mar, 25 and 26 Apr 2022; 26 Mar and 16 May 2023; 24 Apr 2024; 12 and 13 May 2025; 12, 13 and 16 May 2026.
# Closing: Outlook Traveller 24 Nov 2023; The Tribune 19 Nov and 7 Dec 2024, 21 and 30 Nov 2025, 9 Dec 2026; Himachal Guardian (PTI) 15 Oct 2026.
# Pass heights: facts.py for Baralacha La; Wikipedia "Leh-Manali Highway" for Nakee La and Lachulung La; experience-ladakh for Tanglang La.
# Drive times beyond Jispa are the ones on experience-ladakh. No e-pass needed (owner, 28 Dec 2026). No BRO date for 2027 was found.
# MONTHLY UPDATE: change the short answer, the at-a-glance rows, the "Update log" table, the first FAQ and datestr. Add the 2027 row to both tables once it is reported.
LEH='blog-manali-leh-road-status.html'
POSTS[LEH]=('Manali to Leh road status 2027','ladakh','Closed now, when it opens, and five years of dates')
A=f'''<p><strong>The short answer:</strong> the Manali to Leh road is closed for the winter. On 8 December 2026 the Lahaul and Spiti administration banned all vehicles between Darcha and Sarchu until further orders, because of black ice around Baralacha La. No opening date for 2027 has been announced. In 2025 and 2026 the road was cleared on 12 May, and light vehicles were moving within a few days. If you are planning now, plan for June or later.</p>
<p>We run <a href="outdoors.html">YOLO Outdoors in Jispa</a>, on this highway, about 7 km before the Darcha checkpost where the road is shut each winter. This page keeps the dates in one place: what is closed today, when the road opened and closed in past years, and what the first weeks after opening are like. We update it once a month, and more often in spring.</p>
{toc([('now','Road status now'),('open','When will it open in 2027?'),('stages','“Open” comes in stages'),('close','When it closes for winter'),('road','The road, section by section'),('month','Which month to go'),('jispa','Why to sleep in Lahaul first'),('before','Before you drive'),('winter','If you need to reach Leh in winter'),('log','Update log'),('faq','Questions people ask')])}
{h2('now','Road status now')}
{tbl(['As of 28 December 2026',''],[['Manali to Leh, end to end','<strong>Closed for the winter</strong>'],['Where it is shut','Darcha to Sarchu, over Baralacha La ('+BARALACHA_M+')'],['Since','8 December 2026, for all vehicles, until further orders'],['Reason given','Black ice, on the advice of the Border Roads Organisation (BRO)'],['Opening date for 2027','Not announced'],['Manali to Jispa','A separate question: it changes with each snowfall. See the <a href="atal-tunnel-road-status.html">live road status</a>'],['Next update here','End of January 2027']]).replace('class="tbl"','class="tbl fit"')}
<style>.post .tbl.fit table{{min-width:0}}.post ul+p,.post ol+p{{margin-top:20px}}@media(max-width:520px){{.post .tbl.fit th,.post .tbl.fit td{{padding:11px 9px;font-size:14px}}}}</style>
<p>The ban also covers the old road from Rohtang Pass down to Gramphu. It does not cover the <a href="{ATAL}">Atal Tunnel</a>, which is how you reach Lahaul in winter. So two different things are true at once: Leh is out of reach by this road until spring, and Jispa can be reached on most winter days, when the snow allows.</p>
{tip('Travelling this week?','This page is about the road to Leh. For the tunnel, Sissu, Keylong and Jispa, use our <a href="atal-tunnel-road-status.html">road status board</a>. It shows which vehicles can get through and when our team last checked.')}
{h2('open','When will it open in 2027?')}
<p>Nobody can give you a date yet. BRO clears the snow from both ends, and how long that takes depends on what falls between now and April. What we can give you is the record:</p>
{tbl(['Year','Road cleared by BRO','Who could use it, and when'],[['2022','Late March','Light vehicles from 25 April, until 1 pm each day. No motorcycles or trucks at first'],['2023','25 March, then again on 15 May','From 16 May, local residents only, in 4x4 vehicles with chains, 8 am to 11 am. Tourists could go as far as Patseo'],['2024','23 April, a single lane','The administration had to inspect the road before letting civilian traffic on. We have not found that date'],['2025','12 May','Traffic from 13 May, regulated between Darcha and Sarchu'],['2026','12 May, after 42 days of clearing','Light vehicles from 15 May, heavy vehicles later']]).replace('class="tbl"','class="tbl fit"')}
<p>In those five years the clearing finished anywhere between late March and mid-May. An early finish did not mean an early holiday. In 2022 the road was cleared in March and visitors waited a month. In 2023 it was cleared in March, and in the middle of May tourists still could not go beyond Patseo.</p>
<p><strong>Our advice for 2027:</strong> do not book flights, hotels or leave around a May crossing. Mid-May is possible, going by the last two years. June is a much safer plan. This is our reading of past dates, not an official forecast.</p>
{h2('stages','“Open” comes in stages')}
<p>Every spring there is a day when the news says the highway has reopened, and people in Manali start packing. That day usually means the snow-clearing teams from the two sides have met. It does not mean you can drive to Leh the next morning. The order usually goes like this:</p>
<ol><li><strong>The teams meet.</strong> There is one lane between walls of snow. BRO and army vehicles go first.</li>
<li><strong>The district inspects the road.</strong> The Lahaul and Spiti administration decides when civilians can use it. Until then the police turn visitors back at Darcha.</li>
<li><strong>Limited traffic.</strong> Light vehicles come first, often with fixed hours that end by late morning or 1 pm. Motorcycles and trucks may have to wait longer.</li>
<li><strong>Normal two-way traffic.</strong> Restrictions ease as the road widens and dries. Fresh snow can bring them back for a day or two.</li></ol>
<p>The morning hours have a reason. Meltwater freezes on the road overnight, thaws as the sun gets higher, and by afternoon the streams crossing the road are at their strongest. If you are given a window, be at the checkpost before it opens.</p>
{fig('blog_hero','A white jeep beside a stony riverbed below bare brown mountains','High, dry and empty: this is what the country past Darcha looks like once the snow has gone.')}
{h2('close','When it closes for winter')}
<p>The end of the season is as uneven as the start. It begins with short closures after a snowfall, then fixed hours, then a full stop.</p>
{tbl(['Year','What happened'],[['2023','Closed on 20 November'],['2024','From 19 November, traffic only between 8 am and 1 pm. Shut to all vehicles from 8 December until the next summer'],['2025','Closed beyond Zingzingbar on 20 November. Reopened from 9 am to 3 pm until 7 December'],['2026','Snow blocked Darcha to Sarchu in mid-October. Shut to all vehicles from 8 December until further orders']]).replace('class="tbl"','class="tbl fit"')}
<p>So October is a gamble, and November is not a month to plan on. If you do go in early October, keep two spare days, and be ready to turn round at Jispa or Darcha. Do not try to slip past a closure: the 2024 order carried up to a year in prison, a fine, or both.</p>
{h2('road','The road, section by section')}
<p>BRO gives the length as 427 km. It is not one long climb. You go up and down over four high passes, and much of the second half is above 4,000 m.</p>
{tbl(['Section','What to know','Driving time'],[['Manali to Jispa','92 km through the Atal Tunnel, Sissu, Tandi and Keylong. Good road. Fuel at Tandi and Keylong',MANALI_JISPA_TIME],['Jispa to Darcha','7 km to the checkpost. Carry photo ID. The road to <a href="'+SHK+'">Shinku La and Zanskar</a> turns off here','15 min'],['Darcha to Sarchu','Patseo, Deepak Tal, Zingzingbar, Suraj Tal and Baralacha La ('+BARALACHA_M+'). The first part to close and the last to open','Jispa to Sarchu: 6 to 7 hr with stops'],['Sarchu to Leh','The Gata Loops (21 hairpins), Nakee La (4,739 m), Lachulung La (5,065 m), Pang, the Moore plains and Tanglang La (5,328 m)','8 to 9 hr']]).replace('class="tbl"','class="tbl fit"')}
<p>These are the times we allow on our own <a href="experience-ladakh.html">Ladakh trip</a>, which takes two days from Jispa to Leh with a night at Sarchu. In the first weeks of the season, add several hours for queues, water crossings and one-way stretches.</p>
<p>The section people underestimate is the one just past us. From Jispa at {JISPA_ALT} the road climbs to {BARALACHA_M} in about 50 km. Snow lies longest there, and that is why “is Baralacha La open?” and “is the Leh road open?” are nearly the same question.</p>
{h2('month','Which month to go')}
{tbl(['Month','What to expect'],[['January to March','Closed. BRO starts clearing towards the end of March'],['April','Closed to visitors in most years. Lahaul itself is thawing and quiet'],['May','May open around the middle of the month. Snow walls, fixed hours, very cold nights. Only with spare days'],['June','The first month we would plan around. Snow beside the road at the passes, cold streams across it in the afternoon'],['July and August','The busiest months. Lahaul and Ladakh are fairly dry, but heavy rain can block the road below Manali'],['September','Our pick. Clear skies, a drier road and fewer vehicles'],['October','Beautiful and risky. The first heavy snow can shut the pass, as it did in mid-October 2026'],['November and December','Short windows at best, then closed']]).replace('class="tbl"','class="tbl fit"')}
{h2('jispa','Why to sleep in Lahaul first')}
<p>Manali is at about 2,050 m. The camps at Sarchu are above 4,200 m. If you drive that in one day, you try to sleep more than 2,000 m higher than the night before, and a bad headache at Sarchu is a miserable thing: the way down in either direction is over a pass.</p>
<p>Break the climb. Spend your first night in Jispa or Keylong, both a little over 3,000 m. Two nights are better. Use the spare day for an easy trip to <a href="experience-twin-lakes.html">Deepak Tal and Suraj Tal</a>, so your body meets the height and then comes back down to sleep. If anyone vomits, becomes confused or is short of breath while resting, go down at once and find a doctor.</p>
{fig('j_autumn','Glass domes beside the Bhaga river at Jispa in autumn','Jispa in autumn. The Leh highway runs through the village, and Darcha is 15 minutes further on.')}
<p>Our domes stand on the riverbank here. They close from {JISPA_CLOSED}, so they are open again well before the road to Leh is. If you arrive in the season and find the pass shut for the day, this is a good place to wait. The <a href="jispa.html">Jispa guide</a> has ideas for a day like that.</p>
{h2('before','Before you drive')}
<ul><li><strong>Check the same morning.</strong> A status from the night before is old news up here. Ask at the Darcha checkpost before you commit to the pass.</li>
<li><strong>Fill up at Tandi or Keylong.</strong> Do not count on fuel after Keylong until Karu, close to Leh. That is more than 300 km, at a height where engines drink more. Work out your range, and carry spare fuel safely if you need it.</li>
<li><strong>Carry the originals.</strong> Photo ID, licence, registration, insurance and pollution certificate. If you plan to go on to Nubra or Pangong, you need inner line permits, which you can arrange in Leh.</li>
<li><strong>Start early.</strong> Leave Jispa by 6 or 7 am, so that you cross the streams below Baralacha La while they are low.</li>
<li><strong>Do not count on your phone.</strong> Signal gets patchy at Darcha and there is very little until you near Leh. Download maps and tell someone your plan.</li>
<li><strong>Carry a day’s margin.</strong> Food, water, warm layers and cash. The last ATMs are in Keylong.</li></ul>
<p>In an emergency call 112. The district disaster helpline is 1077.</p>
{h2('winter','If you need to reach Leh in winter')}
<p>Fly. Leh airport works through the winter, with some flights lost to weather, so do not book a tight connection. The new road over <a href="{SHK}">Shinku La</a> into Zanskar is not a way round: it leaves from Darcha too, and it was closed when our team last checked, on 27 December. A tunnel under that pass is being built, and is expected to give a year-round route once it is finished.</p>
<p>The other road to Leh runs from Srinagar over Zoji La and through Kargil. It is a different highway with its own closures, and we do not track it, so check with the police in Kargil or Leh.</p>
<p>If it is snow and high mountains you want rather than Leh itself, you do not need to cross the pass. <a href="experience-lahaul-winter.html">Lahaul in Winter</a> stays on this side, and our <a href="{SNOW}">snow guide</a> covers the places closer to Manali.</p>
{h2('log','Update log')}
{tbl(['Date','What changed'],[['28 December 2026','Page published. Darcha to Sarchu closed to all vehicles since 8 December. No opening date for 2027']]).replace('class="tbl"','class="tbl fit"')}
{tip('Want to hear when it opens?','Send us a WhatsApp message with your rough dates. Our team in Jispa will tell you what the road is doing before you book anything.')}
<p class="by">Opening and closing dates: reports in The Tribune (2022 to 2026), Outlook Traveller (November 2023) and Himachal Guardian (October 2026). Heights of Nakee La and Lachulung La: Wikipedia.</p>'''
F=[('Is the Manali to Leh road open now?',['No. As of 28 December 2026 it is closed for the winter. All vehicles have been banned between Darcha and Sarchu since 8 December 2026, until further orders. The road from Manali to Jispa is separate; see our <a href="atal-tunnel-road-status.html">live road status</a>.']),
 ('When will the Manali Leh highway open in 2027?',['No date has been announced. In 2025 and 2026 the road was cleared on 12 May and light vehicles were allowed within a few days. We suggest planning for June or later.']),
 ('When does the Manali to Leh road close for winter?',['Usually between mid-November and early December. In both 2024 and 2026 all vehicles were stopped from 8 December. Snow can block the road for days from October.']),
 ('Is Baralacha La open?',['No. Baralacha La (4,890 m) lies between Darcha and Sarchu, the section that is closed for the winter. It opens and closes with the Manali to Leh road.']),
 ('Can I go from Manali to Leh in one day?',['It is possible in high summer, but we advise against it. It is about 427 km over four high passes, and you gain height too fast. Allow at least two days, and three with a night in Jispa first.']),
 ('Can motorcycles go as soon as the road opens?',['Not always. In 2022 only light vehicles were allowed at first, and motorcycles had to wait. Check the order for this year before you ride up, and expect ice in the mornings and deep streams in the afternoons in May.'])]
post(LEH,'Manali to Leh Road Status 2027: Opening Date, Is It Open?',
 'Is the Manali to Leh road open? Closed for winter since 8 December 2026. Opening and closing dates for the last five years, and when to plan for in 2027.',
 'ladakh','A wide high valley with green fields, a river plain and snow peaks in Ladakh','Journal · Road status','Manali to Leh road status 2027',
 'Closed for the winter. When it is likely to open, how the last five years went, and what “open” really means in May.',
 [('Status','Closed for winter'),('Shut since','8 December 2026'),('Cleared in 2026','12 May'),('Plan for','June onwards')],'10 min read',A,F,
 [SHK,ATAL,('experience-ladakh.html','nubra','Ladakh from Jispa','Leh, Nubra and Pangong in 9 or 10 days')],
 'Start the Leh road from Jispa','A night by the Bhaga river before the high passes, or a warm place to wait when they are shut. Tell us your dates and we will tell you what the road is doing.',
 btn('Book a stay','outdoors.html#book')+btn('Ask about the Leh road',WAQ("Hi YOLO, I'm planning to drive from Manali to Leh. Can you tell me about the road and a stay in Jispa?"),True,True),
 date='2026-12-28',datestr='28 December 2026')

# ======================= 11. IS JISPA OPEN IN WINTER =======================
# Facts: office facts.md and facts.py only. No price, rating, network, WiFi or road tips. Reopening date not confirmed: "reopening dates to follow".
# The snow line text describes p_96road.py: Open-Meteo, next 24 hours, shown from 0.5 cm, fetched when the page opens and kept for up to 15 minutes.
# UPDATE AFTER 15 JANUARY 2027: change the short answer, the "Right now" table, FAQ 1 and 2, and datestr.
JWI='blog-jispa-in-winter.html'
POSTS[JWI]=('Is Jispa open in winter?','j_snowriver','What is open now, and when the domes close')
A=f'''<p><strong>The short answer:</strong> yes, until 15 January. Our six glass domes at YOLO Outdoors in Jispa, at {JISPA_ALT} on NH-3, are open through December and up to the night of 15 January 2027. After that we close until the end of February, with reopening dates to follow. The Swiss camps are closed until 15 May 2027. Whether you can drive up on a given day depends on the snow, and our <a href="atal-tunnel-road-status.html">road status page</a> has the latest.</p>
<p>This page is only about now: what is open this winter, how the road is reported, and when the domes close. For the guided winter drive, see <a href="experience-lahaul-winter.html">Lahaul in Winter</a>. For the village and what is nearby, see our <a href="jispa.html">Jispa guide</a>. To choose a dome, read <a href="{DOM}">which glass dome to pick</a>.</p>
{toc([('now','What is open right now'),('when','December or January'),('dome','Winter in a dome'),('road','The road, and the snow line'),('close','When the domes close and reopen'),('camp','At the domes in winter'),('book','Check dates'),('faq','Questions people ask')])}
{h2('now','What is open right now')}
{tbl(['At YOLO Outdoors, Jispa','This winter'],[['The six glass domes','<strong>Open.</strong> The last night is 15 January 2027'],['16 January to the end of February','Closed. Reopening dates to follow'],['Swiss camps','Closed until 15 May 2027'],['The road to Jispa','Changes with the snow. See our <a href="atal-tunnel-road-status.html">road status page</a>'],['Sissu, on the way','Has its own winter closure. Dates are in our <a href="'+SIS+'#winter">Sissu guide</a>']]).replace('class="tbl"','class="tbl fit"')}
<style>.post .tbl.fit table{{min-width:0}}</style>
{h2('when','December or January')}
<p>Winter in Jispa is quiet. The valley turns white and the Bhaga runs slow under the ice.</p>
<p>In December the domes are open all month. In January they are open up to the night of 15 January 2027. If that is your night, you check out on the morning of 16 January, by {OUTDOORS_CHECKOUT}. Once we close, there is no dome to come back to until the spring, so plan your stay before then.</p>
{fig('j_snowriver','Snow on the riverbank and domes under a grey sky in Jispa','Winter on the Bhaga at Jispa.')}
{h2('dome','Winter in a dome')}
<p>Every dome is heated and has a glass front, and the dome fabric is rated to -30°C. You stay warm inside and still watch the snow on the valley. The domes stand on our own stretch of the Bhaga riverbank. The six domes and the differences between them are in our <a href="{DOM}">glass domes guide</a>.</p>
{h2('road','The road, and the snow line')}
<p>Up here, the road decides the day. We do not give road advice on this page. Our <a href="atal-tunnel-road-status.html">road status page</a> has the latest.</p>
<p><strong>What the snow line means.</strong> On that page, every stop on the road shows one short line next to its temperature, such as “❄ 6 cm in 24 h”. That is the snow forecast at that stop for the next 24 hours, from the Open-Meteo forecast for that place and its altitude. It is fetched when you open the page and is never more than 15 minutes old when the page opens. When less than half a centimetre is forecast, the line shows the weather now instead, such as “Clear sky”. Tap a stop to see today, tomorrow and the day after, with each day’s snow forecast.</p>
<p>The snow line is a forecast. It is not a measurement and not a road report. Whether a stretch is open comes from the coloured road and the tiles at the top of the page.</p>
{h2('close','When the domes close and reopen')}
<p>We are open ten months of the year. This winter the last night is 15 January 2027, and we stay closed until the end of February. Reopening dates are still to follow, and we will add them here when they are set. The Swiss camps open again on 15 May 2027.</p>
{h2('camp','At the domes in winter')}
<ul><li><strong>The YOLO cafe</strong> is the A-frame with the blue roof.</li>
<li><strong>The fire pit</strong> is the bonfire spot after dark.</li>
<li><strong>The sky.</strong> On a clear night, step out onto the riverbank. Our <a href="experience-stargazing.html">stargazing page</a> says what you can see each season.</li></ul>
{h2('book','Check dates')}
<p>Pick your nights on the <a href="outdoors.html#book">YOLO Outdoors page</a>. You will see which domes are free up to 15 January, with the price for your dates. Booking goes through Stayflexi.</p>'''
F=[('Is Jispa open or closed in winter?',['Our domes in Jispa are open through December and up to the night of 15 January 2027. From 16 January to the end of February they are closed. Reopening dates to follow.']),
 ('Is Jispa open in January?',['Yes, until 15 January. That is the last night at our domes this winter. After that we are closed until the end of February.']),
 ('Is the road to Jispa open now?',['It changes with the snow. Our <a href="atal-tunnel-road-status.html">road status page</a> has the latest.']),
 ('What does the snow line on your road status page mean?',['It is the snow forecast for the next 24 hours at that stop, from Open-Meteo. It is fetched when you open the page and is never more than 15 minutes old when the page opens. It is a forecast, not a road report. Whether the road is open comes from the coloured road and the tiles at the top of the page.']),
 ('Are the domes warm enough in winter?',['Every dome is heated, and the dome fabric is rated to -30°C.']),
 ('Are the Swiss camps open in winter?',['No. The Swiss camps are closed until 15 May 2027. In winter we offer the glass domes, up to 15 January.'])]
post(JWI,'Is Jispa Open in Winter? December and January Guide',
 'Is Jispa open in winter? What is open in December and January, how the road is reported, and when the Jispa glass domes and glamping close and reopen.',
 'j_snowriver','Snow on the riverbank and domes under a grey sky in Jispa','Journal · Winter','Is Jispa open in winter?',
 'What is open in December and January, how to read the road, and when the domes close.',
 [('Domes','Open to 15 January'),('Closed','To end of February'),('Height',JISPA_ALT),('Swiss camps','From 15 May 2027')],'4 min read',A,F,
 [DOM,SIS,('experience-lahaul-winter.html','j_snowriver','Lahaul in Winter','Snow in Sissu, silence in Jispa')],
 'Your last winter nights on the Bhaga','The domes are open up to the night of 15 January. Pick your dates and see what is free.',
 btn('Check dates','outdoors.html#book'),
 date='2026-12-31',datestr='31 December 2026')
