BS='https://cf.bstatic.com/xdata/images/hotel/max1024x768/'
SR=[("Standard Room with Balcony","A comfortable double bed, an attached bathroom and your own balcony.","2 guests","3 rooms",BS+"602912314.jpg?k=b02db5cb079a4b5463023d1ca2d63d90c23412ce0565e098e2a66b33483e6710&o=",""),
 ("Superior Room, Mountain View","Queen bed, attached bathroom, a wide balcony facing the peaks, and a desk in good light.","2 guests","Balcony",BS+"602912325.jpg?k=29fea328d51b5bf1e098ffe58908cae54d7eed356c63c7e7ec0ea40ed5f574f9&o=","Mountain view"),
 ("Deluxe Room, Private Balcony","Our largest room: a king bed, a private balcony and the best furnishings in the house.","2 guests","Balcony",BS+"599750098.jpg?k=1ef3d8e97380519c7297651af57adb92deed6eb7be3c21700818ff2755ee6922&o=","")]
def srooms(i,R,book):
    c=''
    for n,d,g,u,src,ch in R:
        chip=('<span class="chip">%s</span>'%ch) if ch else ''
        c+=f'<article class="room"><div class="im"><img src="{src}" alt="{E(n)} at YOLO Social" loading="lazy">{chip}</div><div class="bd"><h3>{n}</h3><p>{d}</p><div class="meta"><span>{g}</span><span>{u}</span></div><div class="ft"><span style="color:var(--faint);font-size:14px">Attached bath</span><a class="btn" href="{book}">Check dates</a></div></div></article>'
    return f'<div class="rail" id="{i}">{c}</div>'
DAY_S=[("7:00 AM","Mountain morning","The sun reaches Old Manali first. Coffee is downstairs."),("9:00 AM","Work mode","Fast Wi-Fi, power backup and a proper desk in the co-working room."),
 ("11:00 AM","Café walk","Old Manali's lanes are full of cafés. Every corner has a story."),("1:00 PM","Shared lunch","The kitchen fills up. Share a table and a story."),
 ("3:00 PM","Adventure hour","Paragliding in Solang, rafting on the Beas, or a walk through the old town."),("5:00 PM","Rooftop","Watch the light turn the peaks gold."),
 ("7:30 PM","Music","Guitars come out. Someone starts singing."),("11:00 PM","Late","Board games and long conversations.")]
AM_S=[("Together",["In-house café","Rooftop deck","Shared kitchen","Board games","Movie nights","Live music"]),("Work",["Fast Wi-Fi","Co-working room","Power backup","Quiet zone","Printing","Monitor rental"]),
 ("Comfort",["Hot showers","Fresh linen","Lockers","Laundry","Towels","24/7 reception"]),("Help",["Travel desk","Local maps","Luggage storage","First aid","Book exchange"])]
Q_S=["The best hostel in Manali. The community is unmatched.","The café alone is worth the visit. Add the rooftop and the people, and it's perfect.","I came for two nights and stayed two weeks. The co-working setup is real.","Clean, well designed and full of life. Not your usual mountain hostel."]
FAQ_S=[("What are the check-in and check-out times?",["Check in from 1:00 PM, check out by 11:00 AM. Early check-in depends on availability."]),
 ("Is it safe for women travelling alone?",["Yes. There are women-only dorms and the reception is open 24/7."]),
 ("Can I work remotely from here?",["Yes. There's a co-working room with fast Wi-Fi and power backup."]),
 ("Do you run group activities?",["Treks, bonfire nights and plenty of unplanned adventures. Check the notice board each day."]),
 ("Is YOLO Social the same place as YOLO Backpackers Manali?",["Yes. YOLO Backpackers Manali is now called YOLO Social. Same house in Old Manali, same team, new name."]),
 ("What are the house rules?",["Quiet after 10 PM, no smoking indoors, and respect for everyone staying."])]
b=hero('social_hero','The YOLO Social building in Old Manali','YOLO Social · Old Manali','A social house in Old Manali',
 'Balcony rooms, a café, a rooftop and a room to work, two minutes from the old market.',
 facts(('Altitude','2,050 m'),('From','₹799 a night'),('Open','All year'),('Rating','<i>★</i> 4.7 · 312 reviews'))+bk('28180'),crumb=crumb(('Home','index.html'),('Stays',None)))
b+=sec('<div class="split"><div class="rv"><p class="eyebrow">The house</p><h2>Arrive alone, leave with friends</h2><p class="big" style="margin-top:22px">Work from the café in the morning, swap stories on the rooftop at dusk, and let the evening decide itself.</p><p>Built for solo travellers, remote workers and anyone who likes company. Simple, clean rooms, and a common space that does the rest.</p></div><div class="im rv">'+img('oldmanali','Old Manali houses and the snow peaks behind')+'</div></div>')
b+=sec(sh('Rooms','Three kinds of room, all with an attached bathroom and a balcony.',rnav('srooms'))+srooms('srooms',SR,'#book')+'<p class="note">These room photos load from Booking.com, as they do on the live site. It would be better to host your own.</p>',cls='tight')
b+=sec(sh('A day at Social','',rnav('days'))+days('days',DAY_S,'#fff','#fff'),cls='tight')
b+=band('social_wall','A painted wall in Old Manali','Old Manali on your doorstep','Cafés, apple orchards and the river are all a short walk away. The market is two minutes from the door.',tl('Read the Old Manali guide','blog.html'))
b+=sec(sh('In the house')+amen(AM_S))
b+=sec(sh('Guest voices','',rnav('qs'))+quotes('qs',Q_S)+QNOTE+gmaps('social'),cls='tight')
b+=sec(sh('Getting here','In the heart of Old Manali.')+gh([("From Delhi","About 14 hours"),("From Chandigarh","About 8 hours"),("Airport","Bhuntar, 50 km"),("Old Manali market","2 min walk"),("Mall Road","15 min walk")]),cls='tight')
b+=sec(sh('Questions')+faq(FAQ_S),cls='tight')
b+=cta('Find your people','Book a room online, or ask us about longer stays.',btn('Check dates','#book')+btn('Message us',WA,True,True))
page('social.html','YOLO Social, Old Manali','A social stay in Old Manali with balcony rooms, a café, a rooftop and co-working.','social',b,'#book','social')

# ---------------- HOMES HUB ----------------
b=hero('homes_nook','Looking out from a warm wooden doorway to a deck and the mountains, Manali','YOLO Homes · Manali and Kasol','Quiet homes in the mountains',
 'Private stays for couples and families who want their own space, warm rooms and a slow morning.',
 '<div class="acts">'+btn('Explore Homes Manali','homes-manali.html')+btn('Ask about dates',WA+'?text=Hi%20YOLO%2C%20I%27d%20like%20to%20ask%20about%20YOLO%20Homes.',True,True)+'</div>',crumb=crumb(('Home','index.html'),('Stays',None)),wx=('55%','30%'))
b+=sec('<div class="split"><div class="rv"><p class="eyebrow">The idea</p><h2><span class="gt">Homely warmth, considered design</span></h2><p class="big" style="margin-top:22px">Natural light, soft textures and a view from the nook. Homes made for stillness.</p><p>No forced socialising and no noise after 10 PM. These are retreats for couples, families, writers and anyone who wants a quiet room with a view.</p></div><div class="im rv">'+img('homes_balcony','A guest on a wooden balcony looking over the Manali valley')+'</div></div>')
LOC=f'''<div class="lc rv" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))">
<a href="homes-manali.html"><div class="im">{img('homes_valley','Blossom and snow peaks above Manali')}<span class="chip">Manali</span></div><div class="bd"><h3>YOLO Homes Manali</h3><p>Rooms tucked into old apple orchards above the town. Sunny balconies, the sound of leaves, and Old Manali a short walk away.</p><span class="m"><span>2,050 m</span><span>From ₹3,500 a night</span><span><b style="color:var(--warm)">★</b> 4.9 · 87 reviews</span></span><span class="go2">Explore Manali →</span></div></a>
<a href="homes.html"><div class="im">{img('kasol','A jeep on a riverside track in the Parvati Valley near Kasol')}<span class="chip">Kasol</span></div><div class="bd"><h3>YOLO Homes Kasol</h3><p>A riverside retreat in the Parvati Valley. Good linen, cedarwood, a garden and a library lounge.</p><span class="m"><span>Parvati Valley</span><span><b style="color:var(--warm)">★</b> 4.8 · 64 reviews</span></span><span class="go2">Explore Kasol →</span></div></a></div>'''
b+=sec(sh('Two homes, two valleys')+LOC,cls='tight')
b+=sec(sh('What makes a YOLO Home')+cards([('Design','Calm, simple rooms','Natural materials, soft lighting and nothing you don’t need.'),('Comfort','Thought-through details','Good linen, heated blankets, a library and a host who knows the valley.'),('Local','Food from the garden','Vegetables from our gardens, local artisans and guides who grew up here.'),('Quiet','Made for peace','No noise after 10 PM. Slow mornings by design.')],'c4'),cls='tight')
b+=band('homes_valley','Blossoming trees and snow peaks above Manali','Stay a week, or a month','Longer stays get a better rate. Tell us your dates and we will sort the rest on WhatsApp.',btn('Ask on WhatsApp',WA+'?text=Hi%20YOLO%2C%20I%27d%20like%20a%20long%20stay%20at%20YOLO%20Homes.',False,True))
b+=cta('Choose your valley','The apple orchards of Manali or the river in Kasol. Either way, it will be quiet.',btn('Homes Manali','homes-manali.html')+btn('Ask about dates',WA,True,True))
page('homes-hub.html','YOLO Homes: quiet stays in Manali and Kasol','Private, warm homes in Manali and Kasol for couples and families.','homes',b,'homes-manali.html#book','homes')
