# ---------------- YOLO HOMES KASOL ----------------
KR=[("Mountain View Room","King bed, wide views over the Parvati valley, a private balcony and good linen.","2 guests","Balcony","kasol_river","Valley view"),
 ("Standard Room","A comfortable queen bed, pine-panelled walls, an en-suite bathroom and garden access.","2 guests","3 rooms","kasol","")]
ROOMTAG='Heated'
DAY_K=[("6:00 AM","River dawn","Wake to the Parvati rushing through the valley."),("8:00 AM","Valley breakfast","Fresh parathas, local honey and chai on the terrace."),
 ("10:00 AM","Village wander","Walk through Kasol, or follow the river to Chalal."),("12:30 PM","Lunch by the river","A Himachali thali and a book by the water."),
 ("3:00 PM","Pine forest walk","Tall deodar cedars and cool mountain air."),("5:30 PM","Cafés","Israeli food, good coffee and the slow Parvati pace."),
 ("7:30 PM","Dinner on the deck","Home-cooked food as the valley lights come on."),("9:30 PM","River lullaby","Fall asleep to the sound of the river.")]
AM_K=[("In your room",["Heating","Good linen","Hot water","Tea and coffee"]),("Outside",["Mountain-view deck","River access","Reading corner"]),("Practical",["Wi-Fi","Parking","Power backup","First aid"]),("Help",["Travel desk","Luggage storage"])]
Q_K=["The sound of the river is the best alarm clock. We didn't want to leave.","Kasol has a hundred stays but this one felt like home. Clean, warm and soulful.","Pine trees and river mist every morning.","The best value in Kasol. The terrace views alone are worth it."]
FAQ_K=[("What are the check-in and check-out times?",["Check in from 1:00 PM, check out by 11:00 AM."]),("How far is it from the market?",["About a five-minute walk from Kasol's main market."]),
 ("Can we swim in the river?",["The Parvati has strong currents, so we suggest relaxing by it rather than swimming."]),("Is there vegetarian food?",["Plenty. Kasol is full of vegetarian cafés."]),("Is there Wi-Fi?",["Yes, though the valley is a good reason to switch off."])]
b=hero('kasol_river','The Parvati River running through cedar forest near Kasol','YOLO Homes · Kasol','A home by the Parvati',
 'Pine-scented mornings, river sounds and unhurried days in the Parvati Valley.',
 facts(('Altitude','1,640 m'),('From','₹2,500 a night'),('Best','Mar–Jun, Sep–Nov'),('Rating','<i>★</i> 4.8 · 64 reviews'))+bk('homes'),crumb=crumb(('Home','index.html'),('Homes','homes-hub.html'),('Kasol',None)),wx=('40%','55%'))
b+=sec('<div class="split"><div class="rv"><p class="eyebrow">The home</p><h2><span class="gt">Slow mornings in the valley</span></h2><p class="big" style="margin-top:22px">Mist over the water, the smell of pine and no particular plan.</p><p>An intimate mountain home in the Parvati Valley, a short walk from Kasol village. Afternoons are for river walks and village chai; evenings are warm and quiet.</p></div><div class="im rv">'+img('kasol','A balcony with chairs looking over the Parvati Valley')+'</div></div>')
b+=sec(sh('Rooms','Booking is by WhatsApp, so a person confirms your dates.',rnav('krooms'))+rooms('krooms',KR,'#book','Ask about dates'),cls='tight')
b+=sec(sh('A day in Kasol','',rnav('dayk'))+days('dayk',DAY_K,'var(--warm)','var(--warm-l)'),cls='tight')
b+=sec(sh('In the home')+amen(AM_K),cls='tight')
b+=sec(sh('Guest voices','',rnav('qk'))+quotes('qk',Q_K),cls='tight')
b+=sec(sh('Getting here','In the heart of the Parvati Valley.')+gh([("From Delhi","About 12 hours"),("From Chandigarh","About 7 hours"),("Airport","Bhuntar, 30 km"),("Altitude","1,640 m"),("Kasol village","5 min walk")]),cls='tight')
b+=sec(sh('Questions')+faq(FAQ_K),cls='tight')
b+=cta('Your valley room is waiting','Send us your dates on WhatsApp and we will confirm within the day.',btn('Ask about dates',WA+'?text=Hi%20YOLO%2C%20I%27d%20like%20to%20stay%20at%20YOLO%20Homes%20Kasol.',False,True)+btn('All homes','homes-hub.html',True))
# YOLO Homes Kasol is off the site for now (Dec 2026): the page is not built and .htaccess sends homes.html to homes-manali.html.
# To bring it back, uncomment this line, remove that redirect and add homes.html back to sitemap.xml.
# page('homes.html','YOLO Homes Kasol','A quiet home by the Parvati River in Kasol. From ₹2,500 a night.','homes',b,'#book','homes')

# ---------------- destination guides: Manali and Kasol ----------------
def guide(fn,k,alt,name,sub,F,intro_h,intro_big,intro_p,intro_img,stays,special,reach,when,todo,cta_h,book):
    b=hero(k,alt,'Destination guide',name,sub,facts(*F),crumb=crumb(('Home','index.html'),(name,None)))
    b+=sec('<div class="split"><div class="rv"><p class="eyebrow">Welcome</p><h2><span class="gt">'+intro_h+'</span></h2><p class="big" style="margin-top:22px">'+intro_big+'</p><p>'+intro_p+'</p></div><div class="im rv">'+img(intro_img[0],intro_img[1])+'</div></div>')
    if stays:b+=sec(sh('Where to stay')+'<div class="lc rv" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))">'+''.join(f'<a href="{u}"><div class="im">{img(ik,al[0] if al else n)}<span class="chip">{c}</span></div><div class="bd"><h3>{n}</h3><p>{d}</p><span class="go2">See the stay →</span></div></a>' for n,c,d,u,ik,*al in stays)+'</div>',cls='tight')
    b+=sec(sh('What makes it special')+cards(special),cls='tight')
    b+=sec(sh('Getting there')+cards(reach)+((RDLINK+RDJAN) if fn=='manali.html' else ''),cls='tight')
    b+=sec(sh('When to go')+cards(when),cls='tight')
    b+=sec(sh('Things to do nearby','We can arrange transport and a local guide for any of these.')+cards(todo)+'<div class="acts">'+tl('See all experiences','experience.html')+'</div>',cls='tight')
    b+=guide_faq(fn)
    b+=cta(cta_h,'Stay with us and let the people who live here plan the rest.',btn('Book a stay',book)+btn('Ask on WhatsApp',WA,True,True)) if stays else \
       cta(cta_h,'Ask us on WhatsApp and we will help you plan the Parvati Valley, or stay with us in Manali on the way.',btn('Ask on WhatsApp',WA,False,True)+btn('YOLO stays in Manali','homes-hub.html',True))
    page(fn,name,sub,fn[:-5],b,book)
guide('manali.html','hadimba','Hadimba Temple among deodar trees in Manali','Manali','Where the road north begins: Old Manali’s cafés, the Beas River and the gateway to Lahaul.',
 [('Altitude','2,050 m'),('Airport','Bhuntar, 50 km'),('Best time','All year'),('Temperature','−7°C to 30°C')],
 'Welcome to Manali','At the top of the Kullu valley, where the Beas comes down from the glaciers.','Once a quiet village named after the sage Manu, Manali became a stop on the 1960s hippie trail and is now the starting point for the Manali–Leh Highway, treks and the high passes.',('oldmanali','Old Manali houses and snow peaks'),
 [('YOLO Social','Old Manali','A social house with balcony rooms, a café, a rooftop and a room to work.','social.html','social_hero','YOLO Social, a tall stone-and-wood building with orange balconies, a teal café sign and a sunny courtyard in Old Manali'),('YOLO Homes Manali','Apple orchards','Warm, quiet rooms in the orchards above the town.','homes-manali.html','homes_chairs')],
 [('History','Old Manali','Cobbled lanes, cafés, live music and bookshops under tall deodars, with the Manalsu river below.'),('Adventure','The adventure capital','Paragliding in Solang, rafting on the Beas, skiing in winter, and the start of the Manali–Leh Highway.'),('Nature','Four real seasons','Snow in winter, blossom in spring, green monsoons and golden autumns.')],
 [('By air','Bhuntar airport','50 km, about 1.5 hours away, with daily flights from Delhi and Chandigarh.'),('By bus','Overnight from Delhi','Volvo buses run daily from Delhi, about 12–14 hours via Chandigarh. Book ahead in peak season.'),('By road','Self drive','About 530 km from Delhi, or 310 km and 8 hours from Chandigarh, through the Kullu valley.')],
 [('Winter','December to February','Snow in the valley and down to −7°C. Solang opens for skiing; cafés light their fires.'),('Spring','March to May','Blossom and wildflowers, 10–25°C. The best time for treks and paragliding.'),('Monsoon','June to August','Warm days and afternoon rain. Very green. The Atal Tunnel keeps the road to Lahaul open.')],
 [('Adventure','Solang Valley','Paragliding, zorbing, skiing in winter and the ropeway, 14 km from Manali.'),('Drive','Rohtang Pass','At 3,978 m, open '+ROHTANG_SEASON+' with a permit, and '+ROHTANG_WEEKLY+'.'),('Culture','Old Manali cafés','Live music, wood-fired pizza and mountain views from the rooftops.'),('Heritage','Hadimba Temple','A 500-year-old wooden temple in a sacred cedar forest.'),('Walk','Jogini Waterfall','A short walk from Vashisht through orchards to a tall waterfall.'),('Spiritual','Vashisht hot springs','Free public hot springs in an old village, 3 km from town.')],
 'Start your Himalayan trip in Manali','index.html#book')
guide('kasol.html','kasol_river','The Parvati River in cedar forest near Kasol','Kasol','Cedar forests, the Parvati River and the trails of the Parvati Valley.',
 [('Altitude','1,580 m'),('Airport','Bhuntar, 30 km'),('Best time','All year'),('Temperature','5°C to 28°C')],
 'Welcome to Kasol','A small village on the Parvati River that became a meeting point for travellers from everywhere.','Trekkers, remote workers and people looking for quiet come for the cedar forests, the riverside cafés and the trails to Kheerganga, Tosh and Malana.',('kasol','A balcony over the Parvati Valley'),
 [],  # no YOLO stay in Kasol while Homes Kasol is closed
 [('Culture','A meeting of cultures','Hebrew signs, Israeli cafés serving shakshuka next to dal makhani, and a cosmopolitan village feel.'),('Valley','The Parvati Valley','Home to old villages like Malana, Tosh and Kheerganga, each with its own story.'),('Nature','Cedar and river','Tall deodar forest and the milky-blue Parvati running right through the village.')],
 [('By air','Bhuntar airport','Only 30 km away, about an hour by taxi.'),('By bus','Overnight from Delhi','Buses run from Delhi (about 13 hours) and Chandigarh (about 10 hours) to Bhuntar or Kasol.'),('By road','Self drive','Via Chandigarh and Mandi to Bhuntar, then 30 km up the narrow Parvati Valley road.')],
 [('Spring','March to May','Rhododendrons, blossom and 10–25°C. The best window for Kheerganga and Rasol.'),('Monsoon','June to September','Very green and very quiet, with some treks closed after heavy rain.'),('Autumn and winter','October to February','Clear autumn skies, then snow from December. Cafés light their fires.')],
 [('Trek','Kheerganga','A 12 km trek through forest to hot springs at 2,960 m.'),('Village','Chalal','A 30-minute riverside walk to a small village of hillside cafés.'),('Heritage','Malana','One of the oldest democracies in the world, with its own laws. Look, but don’t touch.'),('Trek','Rasol','A steep 3-hour climb to a hilltop village with huge valley views.'),('Spiritual','Manikaran Sahib','A Sikh and Hindu pilgrimage site with hot springs, 5 km away.'),('Village','Tosh','At 2,400 m at the end of the road, with snow peaks all around.')],
 'Slow down in the Parvati Valley','index.html#book')
