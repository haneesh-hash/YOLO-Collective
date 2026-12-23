# ---------------- visible FAQs on the three destination guides (plan item F3) ----------------
# The old page heads carried FAQPage data for questions no visitor could see. Now the questions are on the page, and the
# structured data is made from the same text, so the two cannot drift apart. Every figure is already used elsewhere on the
# site or comes from facts.py; do not add one you have not checked.
def _l(t,u):return f'<a href="{u}" style="color:var(--sky)">{t}</a>'
GUIDE_FAQ={
'jispa.html':[
 ('What is the best time to visit Jispa?',['June to September for warm days, green valleys and the high passes. May, October and November are quieter and colder, with very clear skies.','December brings deep snow. The domes at YOLO Outdoors close from '+JISPA_CLOSED+'.']),
 ('How do I reach Jispa from Manali?',[f'Jispa is about {MANALI_JISPA_KM} from Manali, {MANALI_JISPA_TIME} by road through the Atal Tunnel. In winter heavy snow can close the road for a day or two, so check '+_l("today's road status",'atal-tunnel-road-status.html')+' before you leave.']),
 ('How do I reach Jispa from Delhi?',['Take an overnight bus to Manali, 12 to 14 hours, then a car for the last '+MANALI_JISPA_TIME+'. A night in Manali on the way breaks the journey and helps you get used to the height.']),
 ('Can you see the Milky Way from Jispa?',['Yes, on clear nights with little moon. The bright core is up from May to September. October and November have the clearest air, but the core fades. '+_l('More on stargazing in Jispa','experience-stargazing.html')+'.']),
 ('Is altitude a problem in Jispa?',['Jispa is at '+JISPA_ALT+'. Most guests are fine, especially after a night in Manali first. Drink water, skip alcohol on the first night and leave the high passes for day two.']),
 ('Do I need a permit for Jispa?',['Indian nationals do not. Foreign nationals should carry their passport for the Darcha checkpoint, 7 km north of Jispa.']),
 ('Is there phone signal and an ATM in Jispa?',[f'Airtel and Jio work at YOLO Outdoors. Vodafone does not. There is no reliable ATM, so bring cash from Manali or use Keylong, {KEYLONG_JISPA_KM} away.']),
],
'manali.html':[
 ('What is the best time to visit Manali?',['It depends on what you want. March to May is 10–25°C and good for treks and paragliding. June to August is warm and green, with afternoon rain. September to November is clear and golden. December to February is for snow, with nights down to −7°C.']),
 ('How do I reach Manali from Delhi?',['Volvo buses run overnight, about 12 to 14 hours via Chandigarh. By car it is about 530 km. You can also fly to Bhuntar, 50 km from Manali, and take a taxi for about 1.5 hours.']),
 ('Should I stay in Old Manali or near Mall Road?',['Old Manali is the quieter side, with cafés, live music, bookshops and lanes to walk. Mall Road is the busy town centre, with the shops and the traffic.','Our own places are '+_l('YOLO Social','social.html')+' in Old Manali and '+_l('YOLO Homes Manali','homes-manali.html')+' in the orchards above it.']),
 ('When does it snow in Manali?',['January is the best month for snow in the town, followed by February. December is often dry in town, with snow higher up at Solang, Sethan or through the Atal Tunnel at Sissu. See '+_l('where to find snow near Manali','blog-manali-snow-guide.html')+'.']),
 ('Do I need a permit for Rohtang Pass or the Atal Tunnel?',['For Rohtang Pass, yes. It is open '+ROHTANG_SEASON+' and '+ROHTANG_WEEKLY+'. For the Atal Tunnel, no permit is needed. '+_l('How to get the Rohtang permit','blog-rohtang-pass-permit.html')+'.']),
 ('Can I visit Jispa from Manali?',[f'Yes. Jispa is about {MANALI_JISPA_KM} away, {MANALI_JISPA_TIME} through the Atal Tunnel. Stay at least a night, as the drive there and back fills a day. '+_l('Read the Jispa guide','jispa.html')+'.']),
],
'kasol.html':[
 ('What is the best time to visit Kasol?',['March to May for blossom, 10–25°C days and the Kheerganga and Rasol treks. Autumn has clear skies, and snow comes from December. June to September is green and quiet, but heavy rain closes some treks.']),
 ('How do I reach Kasol from Delhi?',['Buses run from Delhi to Bhuntar or Kasol in about 13 hours. From Bhuntar it is 30 km up the Parvati Valley, about an hour by taxi. Bhuntar also has the nearest airport.']),
 ('Which treks and walks start near Kasol?',['Chalal is an easy 30-minute walk along the river. Rasol is a steep 3-hour climb to a hilltop village. Kheerganga is a 12 km trek through forest to hot springs at 2,960 m.']),
 ('Is Kasol good for a workation?',['Many remote workers come for the quiet and the riverside cafés. Before you book, ask your stay about Wi-Fi speed and power backup.','If you need a proper work room, '+_l('YOLO Social','social.html')+' in Old Manali has a co-working room with Wi-Fi and power backup.']),
 ('Can you swim in the Parvati River at Kasol?',['No. The currents are strong. Enjoy it from the bank.']),
]}
def guide_faq(fn):return sec(sh('Questions people ask',eb='FAQ')+faq(GUIDE_FAQ[fn]),cls='tight')
EXTRA_LD.update({fn:{'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':re.sub(r'<[^>]+>','',' '.join(a))}} for q,a in F]} for fn,F in GUIDE_FAQ.items()})
