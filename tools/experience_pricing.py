"""Price model for YOLO experiences (Dec 2026 draft). Run: python3 tools/experience_pricing.py
Every price is computed per person, twin sharing:  (standard stay + lunches + vehicle/ops + guide + permits) x (1 + MARGIN), rounded up to the next ₹x,999. A glass dome is an add-on per night.
Inputs marked WEBSITE come from the live site; everything else is an ASSUMPTION to replace with real costs."""
import math,json,sys
# ---- WEBSITE (outdoors.html, 9 Dec 2026): dome "from ₹10,000 a night" (Riverside Vista ₹10,500), 2 guests per dome, + taxes
DOME_NIGHT=10000; DOME_PP=DOME_NIGHT/2
# ---- ASSUMPTIONS (not on the website)
MARGIN=0.20
HOME_NIGHT_PP=1800        # partner homestay/camp incl. breakfast + dinner, per person per night (summer)
HOME_NIGHT_PP_WINTER=2200 # same, winter
LUNCH=300                 # lunch on the road, per person
SUV_DAY=6500+1500         # 4x4 SUV + driver-guide per day (4 guests)
SUV_KM=10                 # fuel per km
TT_DAY=8000               # Tempo Traveller per day (8 guests), driver included
TT_KM=14
GUIDE_DAY=1500            # trip guide per day
LEAD_OWN_GUESTS=15        # own-car trips: lead vehicle and guide cost shared by ~15 guests (6 cars)
def up(x):return int(math.ceil(x*(1+MARGIN)/1000.0)*1000-1)
# Base trips use a standard partner stay (homestay/guesthouse, breakfast + dinner included). A glass dome replaces it for the difference.
DOME_ADD=up(DOME_PP-HOME_NIGHT_PP)   # per person, per night, twin sharing (website dome rate minus the standard stay)
def own_ops(days,km):return ((SUV_DAY)*days+SUV_KM*km+GUIDE_DAY*days)/LEAD_OWN_GUESTS
def our_suv(days,km):return (SUV_DAY*days+SUV_KM*km)/4
def jispa_trip(nights,days,km,own,home):
    base=home*nights+LUNCH*days
    return up(base+(own_ops(days,km) if own else our_suv(days,km)))
def tt_trip(days,km,guests,home_nights,permits=0,home=HOME_NIGHT_PP):
    veh=(TT_DAY*days+TT_KM*km)/guests; guide=GUIDE_DAY*days/guests
    return up(home*home_nights+LUNCH*days+veh+guide+permits)
def day_trip(km):  # from Jispa, our 4x4, 4 guests, lunch + guide
    return up((SUV_DAY+SUV_KM*km)/4+400)
P={}
# Dome to Dome (all season): summer homestay rate
for k,(n,d,km) in {'2d':(1,2,280),'3d':(2,3,370),'4d':(3,4,470)}.items():
    P['d2d_%s_own'%k]=jispa_trip(n,d,km,True,HOME_NIGHT_PP);P['d2d_%s_our'%k]=jispa_trip(n,d,km,False,HOME_NIGHT_PP)
    P['lw_%s_own'%k]=jispa_trip(n,d,km,True,HOME_NIGHT_PP_WINTER);P['lw_%s_our'%k]=jispa_trip(n,d,km,False,HOME_NIGHT_PP_WINTER)
# Zanskar: 7D/6N in our 4x4s (4 guests each), 6 partner nights (Jispa x3, Purne, Padum x2)
P['zanskar']=up(HOME_NIGHT_PP*6+LUNCH*7+(SUV_DAY*7+SUV_KM*800)/4+1000)
P['ladakh_9d']=tt_trip(9,1700,8,8,1000,home=2500)
P['ladakh_10d']=tt_trip(10,2000,8,9,1000,home=2500)
P['spiti_circuit']=tt_trip(8,850,8,7,800)
# winter Spiti 4x4 (partner stays, 8 days from Shimla)
lead=(10000*8+SUV_KM*900)/12; stays=HOME_NIGHT_PP_WINTER*7+LUNCH*8+800
P['wspiti_own']=up(stays+lead)
P['wspiti_our']=up(stays+(SUV_DAY*8+SUV_KM*900)/4+GUIDE_DAY*8/12)
P['gumbok_day']=day_trip(130); P['shinku_day']=day_trip(100); P['twin_day']=day_trip(120)
P['dome_add']=DOME_ADD
if __name__=='__main__':
    for k,v in P.items():print(f'{k:16s} ₹{v:,}')
