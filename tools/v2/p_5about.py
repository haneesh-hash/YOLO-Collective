# ---------------- ABOUT ----------------
b=hero('jispa_hero','Glass domes by the Bhaga River at sunset','About us','Built for those who refuse to settle',
 'An experience-led hospitality collective from the Himalayas: social stays, quiet homes and domes under the Milky Way.',
 facts(('Since','2017'),('Valleys','Manali, Lahaul'),('Experiences','13'),('Google rating','<i>★</i> 4.2 · 637 reviews')),crumb=crumb(('Home','index.html'),('About',None)))
b+=sec('<div class="split"><div class="rv"><p class="eyebrow">The vision</p><h2><span class="gt">Design, adventure and people</span></h2><p class="big" style="margin-top:22px">We build stays that respect their surroundings and bring people together.</p><p>Each property is made for its place: a social house in Old Manali, quiet homes in the orchards and the Parvati Valley, and architectural domes on the Bhaga River.</p></div><div class="im rv">'+img('warm2','A warm dome interior with the valley outside')+'</div></div>')
TL=[('2017','One house, one idea','The YOLO Collective began on a mountain ridge in Himachal: a place where strangers arrive as travellers and leave as family.'),
 ('2019','The Parvati Valley','YOLO arrived in Kasol. Two valleys, one growing community.'),
 ('2023','YOLO Outdoors','What if you could sleep under the Milky Way in a dome, a few metres from the river? Jispa was the answer.'),
 ('2025','One collective, three stays','Social, Homes and Outdoors come together under one name.'),
 ('Next','The slow stay','More YOLO Homes: warm, quiet retreats for longer stays.')]
b+=sec(sh('Our story')+'<div class="tline rv">'+''.join(f'<div><span class="y num">{y}</span><h3>{h}</h3><p>{p}</p></div>' for y,h,p in TL)+'</div>',cls='tight')
BR=f'''<div class="lc rv">
<a href="social.html"><div class="im" style="filter:grayscale(1) contrast(1.1)">{img('social_hero','YOLO Social, Old Manali')}</div><div class="bd"><span class="m">High contrast · Social</span><h3>YOLO Social</h3><p>For solo travellers, remote workers and the community-minded. A house that turns strangers into friends.</p><span class="go2">Explore Social →</span></div></a>
<a href="homes-hub.html"><div class="im">{img('homes_nook','A warm doorway in YOLO Homes Manali')}</div><div class="bd"><span class="m">Soft and warm · Homes</span><h3>YOLO Homes</h3><p>Homes for couples, families and anyone who travels for stillness. Warm textures and private views.</p><span class="go2">Explore Homes →</span></div></a>
<a href="outdoors.html"><div class="im">{img('dusk','YOLO Outdoors domes at dusk')}</div><div class="bd"><span class="m">Blue hour · Outdoors</span><h3>YOLO Outdoors</h3><p>Architectural domes on the Bhaga at 3,200 metres, made for milestone moments.</p><span class="go2">Explore Outdoors →</span></div></a></div>'''
b+=sec(sh('One collective, three stays','Each one has its own rhythm.')+BR,cls='tight')
b+=sec('<div class="quote rv"><p>“We didn’t build hotels. We built a feeling: arriving somewhere that seems made just for you, by people who love the mountains as much as you do.”</p><small>Founder, The YOLO Collective · Manali</small></div>',cls='tight')
b+=sec(sh('What we stand for')+cards([('01','Nature first','We build around the landscape, never over it. A small footprint and a lot of respect.'),('02','Community over transaction','Shared meals, trail stories and friendships that outlast the trip.'),('03','Design with intent','From the angle of a window to the smell of cedar at arrival, everything is considered.'),('04','Adventure as a way of life','The best version of you lives just past your comfort zone.')],'c4'),cls='tight')
b+=sec(sh('How we host')+cards([('Welcome','The Himalayan host','A seated welcome with mountain herb tea, and a team that knows every road.'),('Pace','Slow travel','Unhurried plans built around the mountains, not a checklist.'),('Local','Local at heart','We buy from local farms, hire from local villages and work with local guides.'),('Care','Stewardship','Low-waste operations, solar where we can, and regular trail clean-ups.')],'c4'),cls='tight')
b+=cta('Your Himalayan story starts here','The mountains are ready when you are.',btn('Book a stay','index.html#book')+btn('Talk to us','contact.html',True))
page('about.html','About The YOLO Collective','Social stays, quiet homes and glass domes in the Himalayas, since 2017.','about',b)

# ---------------- CONTACT ----------------
CC=[('Call','+91 98161 52788','tel:+919816152788'),('Alternate line','+91 70185 91758','tel:+917018591758'),('WhatsApp','Message us',WA),('Email','hello@theyolocollective.com','mailto:hello@theyolocollective.com'),('Instagram','@the.yolo.collective','https://www.instagram.com/the.yolo.collective')]
b=hero('homes_chairs','Two chairs on a balcony over the Manali valley','Contact','Talk to a person',
 'We are a small team who know every room and every road. WhatsApp is the quickest way to reach us.','<div class="acts">'+btn('Message on WhatsApp',WA,False,True)+btn('Call us','tel:+919816152788',True)+'</div>',True,crumb(('Home','index.html'),('Contact',None)),('60%','50%'))
b+=sec('<div class="cc rv">'+''.join(f'<a href="{u}"><span>{a}</span><b>{t}</b></a>' for a,t,u in CC)+'</div>')
b+=sec('<div class="split"><div class="rv"><p class="eyebrow">Write to us</p><h2><span class="gt">What’s on your mind?</span></h2><p class="lede">Dates, group trips, roads or rooms. We reply within the day.</p></div><div class="rv"><form class="form" id="cform"'+(' data-endpoint="https://yolowebsite26.vercel.app/api/contact" data-ok="You’re all set. We got your message and will reply soon."' if PROD else '')+'><label>Your name<input name="name" autocomplete="name" maxlength="100" required></label><label>Phone number<input name="phone" type="tel" inputmode="tel" autocomplete="tel" maxlength="30" required></label><label>Your message<textarea name="message" maxlength="2000" required></textarea><label class="hp" aria-hidden="true">Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label></label><button class="btn" type="submit">Send</button><p class="msg" id="cmsg" role="status"></p></form></div></div>',cls='tight')
LOCS=[('YOLO Outdoors','Jispa, Lahaul · on the Manali–Leh Highway','outdoors.html','j_deck'),('YOLO Social','Old Manali · 2 minutes from the market','social.html','oldmanali'),('YOLO Homes','Manali orchards','homes-hub.html','homes_valley')]
b+=sec(sh('Where to find us')+'<div class="lc rv">'+''.join(f'<a href="{u}"><div class="im">{img(k,n,sizes=CARD)}</div><div class="bd"><h3>{n}</h3><p>{d}</p><span class="go2">See the stay →</span></div></a>' for n,d,u,k in LOCS)+'</div>',cls='tight')
page('contact.html','Contact The YOLO Collective','Call, WhatsApp or email the YOLO team.','contact',b)

# ---------------- HOME ----------------
if not PROD:
  h=open(R+'/.claude/v2-sample/yolo-homepage-hospitality.html').read()
  for p in ['outdoors','social','homes-hub','homes-manali','experience','experience-stargazing','blog','about','jispa','contact']:
    h=h.replace(f'https://theyolocollective.com/{p}.html',f'{p}.html')
  h=h.replace('<nav aria-label="Main"><a href="#stays">Stays</a>','<nav aria-label="Main"><a href="#stays">Stays</a><a href="jispa.html">Jispa</a>').replace('<a href="blog.html">Journal</a><a href="#talk">Contact</a>','<a href="blog.html">Journal</a><a href="about.html">About</a><a href="contact.html">Contact</a>')
  open(O+'/index.html','w').write(h)
