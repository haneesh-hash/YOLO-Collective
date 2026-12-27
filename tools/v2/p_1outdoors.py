BK_O='#book'
DOMES=[("Couples' Retreat","King bed, a clear ceiling panel and a heated interior, facing the river. Made for two.","2 guests","2 domes","d_couples","Most booked","10,500"),
 ("Riverside Vista","Our premium dome, right on the bank, with floor-to-ceiling glass and luxury bedding.","2 guests","1 dome","d_vista","On the river","12,000"),
 ("Dome Loft","Two levels: a sleeping loft, a reading nook and a skylight for late-night stars.","2 guests","1 dome","j_loft","","15,000"),
 ("Family & Friends","A double and single beds, with wide mountain views. Room for a small group.","4 guests","2 domes","d_family","","14,000"),
 ("Friends & Family Cottage","Wooden interiors, several beds and a private deck, for groups who want more space.","4 guests","1 cottage","d_cottage","","12,000")]
GAL_O=[('j_autumn','White domes on the bank of the glacier-blue Bhaga in autumn, with golden willows and a shaft of sunlight','Autumn on the Bhaga','w'),
 ('j_snowfall','Domes in falling snow beside the river','First snow','t'),
 ('j_window','The river and snowy cliffs through a dome window','The view from inside',''),
 ('j_deck','A snow-covered table and chairs on a dome deck above the river','Your deck after a snowfall',''),
 ('j_terrace','A glass-railed terrace with white chairs above the river, mountains in cloud','The terrace','w'),
 ('j_campus','Domes and blue-roofed cottages in fresh snow under a cloudy sky','Around camp',''),
 ('j_swing','A white garden swing on the snowy lawn with domes behind','The lawn',''),
 ('j_cottage','A blue-roofed cottage with white benches in the snow, sun over the valley','Morning sun after snow','w'),
 ('j_snowriver','Snow on the riverbank and domes under a grey sky','Winter on the river','w'),
 ('j_campus_sun','Domes in the snow with the sun breaking over the valley','Sun through the valley','w')]
ROOMTAG='Heated · river side'
DAY_O=[("5:30 AM","First light","The peaks turn pink before the sun is up. Step out of your dome into the quiet."),("7:30 AM","Breakfast by the river","Hot chai, fresh parathas and the Bhaga for company."),
 ("10:00 AM","Into the valley","Monasteries, hanging glaciers and high passes, with a local guide if you want one."),("1:00 PM","Lunch at camp","A slow Himachali lunch, then a nap in the dome or a book by the water."),
 ("3:30 PM","River walk","Follow the Bhaga downstream and watch the glacier-blue water."),("5:30 PM","Blue hour","The sky goes deep blue and the domes start to glow."),
 ("7:00 PM","Dinner by the fire","A fire, a warm meal and an open sky."),("9:00 PM","The Milky Way","No streetlights. The Milky Way runs from one ridge to the other.")]
FOOD=[("Himachali thali","Red rice, rajmah in Lahauli spices, seasonal greens, lingdi achaar, siddu and makki ki roti."),("Mountain breakfast","Parathas, eggs your way, seasonal fruit and masala chai."),
 ("Valley trout","Pan-seared with lemon, garlic and butter, from Himachali farms."),("Sea-buckthorn tea","Golden, tangy valley berries. You won't find it in the city.")]
AM_O=[("In your dome",["Heated dome","Premium bedding","Hot water","Private deck","Welcome drink","Room service"]),("Outdoors",["Guided treks","River access","Mountain biking","Photography walks","Monastery visits","Stargazing"]),
 ("Around camp",["Firepit","Telescope","Campfire meals","Board games","Riverside seating"]),("Practical",["Parking","24/7 security","First aid","Power backup","Luggage storage","Satellite internet"])]
Q_O=["Sleeping under the Milky Way in a heated dome. This is bucket-list stuff.","The most cinematic place I've ever stayed. Every angle is a photograph.","Jispa is raw and real. The team makes it comfortable without taming the wild.","Blue hour at 3,200 m is something else. Bring your camera.","We've glamped in Bali, Namibia and Iceland. Jispa tops them all."]
FAQ_O=[("Where is YOLO Outdoors, and how far is it from Manali?",["In Jispa, Lahaul, on the Manali–Leh Highway at 3,200 m. It is about 92 km from Manali, 3 to 4 hours by road through the Atal Tunnel."]),
 ("What are the check-in and check-out times?",["Check in from 1:00 PM. Check out by 11:00 AM.","Leave Manali by 7 or 8 AM and you'll arrive comfortably by noon. Ask us in advance about late check-out."]),
 ("When are the domes open?",["From March to mid-January. The domes close from mid-January to the end of February. For winter stays from November, message us to check the road."]),
 ("How cold does it get, and what should I pack?",["Even in summer, nights drop to 3–8°C, and below zero from October. Bring thermals, a down or fleece jacket, warm socks, a windproof layer, sunscreen and sunglasses."]),
 ("Is there phone signal and Wi-Fi?",["Airtel and Jio work at the property. Vodafone doesn't. We also have satellite internet on site."]),
 ("Should I worry about altitude?",["Most guests are fine, especially after a night in Manali first. Drink water, skip alcohol on night one and take it easy on arrival day. Save the high passes for day two."]),
 ("Do I need a permit?",["Indian nationals don't. Foreign nationals should carry their passport for the Darcha checkpoint, 7 km north of Jispa."]),
 ("Is there an ATM nearby?",["Not a reliable one. Bring cash from Manali, or use Keylong, 21 km away. Fuel is at Tandi and Keylong."])]
GH_O=[("From Manali","3–4 hours"),("Distance",MANALI_JISPA_KM),("From Delhi","About 16 hours"),("Nearest town","Keylong, "+KEYLONG_JISPA_KM),("Airport","Bhuntar, about 190 km")]

b=hero('dusk','Glass domes on the Bhaga River at sunset, Jispa','YOLO Outdoors · Jispa, Lahaul','Glass domes on the Bhaga',
 'Heated geodesic domes on a private stretch of riverbank, 3,200 metres up in the Lahaul valley.',
 facts(('Altitude','3,200 m'),('From','₹10,000 a night'),('Season','March to mid-January'),('Rating',grate('outdoors')))+bk('28012'),
 crumb=crumb(('Home','index.html'),('Stays',None)),wx=('80%','70%'))
b+=sec('<div class="split"><div class="rv"><p class="eyebrow">The place</p><h2><span class="gt">Where the road meets the river</span></h2><p class="big" style="margin-top:22px">Architectural domes set right on the bank of the Bhaga, where the green of Kullu gives way to the cold desert of Lahaul.</p><p>Every dome is heated, with proper beds and its own bathroom. Days are for the valley. Nights are for the sky. The river is always there.</p><div class="acts">'+tl('Read about Jispa','jispa.html')+'</div></div><div class="im rv">'+img('j_riverdomes','White domes on the bank of the Bhaga River at sunset, Jispa').replace('<img ','<img style="object-position:88% 50%" ',1)+'</div></div>')
b+=sec(sh('Choose your dome','Five ways to stay on the riverbank. Every dome is heated, with a private bathroom. Tap a photo to see the whole room, or read <a class="tl" href="blog-glass-domes-near-manali.html">which dome to pick</a>.',rnav('rooms'))+rooms('rooms',DOMES,BK_O,gal=['couples','vista','loft','family','cottage']),cls='tight')
b+=sec(sh('Jispa through the seasons','Golden autumns, first snow and long blue days. Tap a photo to see it larger.')+gallery(GAL_O),cls='tight')
b+=sec(sh('A day at the domes','From first light to the Milky Way.',rnav('dayo'))+days('dayo',DAY_O),cls='tight')
b+=sec('<div class="split rev"><div class="rv"><p class="eyebrow">The kitchen</p><h2><span class="gt">Cooked at 3,200 metres</span></h2><p class="lede">Himachali thalis, mountain breakfasts and valley trout, made fresh in camp.</p><div class="acts">'+tl('See the full menu','jispamenu.html')+'</div></div><div class="food rv">'+''.join(f'<div><h3>{a}</h3><p>{c}</p></div>' for a,c in FOOD)+'</div></div>',cls='tight')
b+=band('night','The Milky Way over a mountain ridge','Stargazing is included','From May to November the Milky Way is visible with your own eyes. Tea, quilts and a sky map come with every stay.',tl('About the night sky','experience-stargazing.html'))
b+=sec(sh('Everything you need','The comforts of a good hotel, in the wild.')+amen(AM_O))
b+=sec(sh('Guest voices','',rnav('qo'))+quotes('qo',Q_O)+QNOTE+gmaps('outdoors'),cls='tight')
b+=sec(sh('Seen on Instagram','Reels from guests and from us at the domes. Follow <a class="tl" href="'+IG_OUT+'" target="_blank" rel="noopener">@yolo.outdoors</a> for snow and sky updates.',rnav('reels'))+reels('reels',['DbFVqB2RkSY','DfBhu3jR49C','DegVGLopRDT','DTs-6JCE7Dn'],'yolo.outdoors'),cls='tight')
b+=sec(sh('Getting here','Through the Atal Tunnel, open all year.')+gh(GH_O)+'<p class="lede" style="font-size:16px">Fill up at Tandi or Keylong. There is no fuel beyond Keylong.</p>'+'<p class="lede" style="font-size:16px">Once Shinku La is open, see Gonbo Rangjon (Gumbok Rangan) on a full day from Jispa. <a href="experience-gompa.html" style="color:var(--sky)">The Gonbo Rangjon day trip</a>.</p>'+RDLINK,cls='tight')
b+=sec(sh('Questions')+faq(FAQ_O),cls='tight')
b+=cta('Your dome is waiting','Limited domes, open March to mid-January. Book online, or ask us anything on WhatsApp.',btn('Check dates','#book')+btn('Message us',WA+'?text=Hi%20YOLO%2C%20a%20question%20about%20the%20domes.',True,True))
page('outdoors.html','YOLO Outdoors, Jispa: glass domes on the Bhaga River','Heated geodesic domes on the Bhaga River in Jispa, Lahaul, at 3,200 m. From ₹10,000 a night.','outdoors',b,BK_O)
