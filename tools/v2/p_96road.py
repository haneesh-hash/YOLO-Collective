# ---------------- ATAL TUNNEL ROAD STATUS + LIVE WEATHER (atal-tunnel-road-status.html) ----------------
# Road status comes from data/road-status.json, which the team updates from a message (tools/road_status.py, how-to in
# docs/road-status.md). It is baked into the HTML at build time for Google and fetched again in the browser so a visitor
# always sees the newest file. Weather is fetched live in the browser from Open-Meteo (no key, no server).
# Page order, simplest first: 1) three tiles answering "can I get through?", 2) "check your trip", 3) the road stop by stop
# (status of each stretch and weather at each stop in one list), 4) passes beyond Jispa, 5) tips, 6) FAQ.
RS_FN='atal-tunnel-road-status.html'
RS=json.load(open(R+'/data/road-status.json'))
RS_LBL={'open':'Open','4x4':'4x4 only','closed':'Closed','unknown':'Not confirmed'}
RS_RANK={'open':0,'unknown':1,'4x4':2,'closed':3}
# stops on the main road: id, name, altitude m, lat, lon, line under the name
RS_STOP=[('manali','Manali',2050,32.2432,77.1892,'Start'),('solang','Solang',2480,32.3166,77.1569,'About 14 km from Manali'),
 ('south','South portal',3060,32.3690,77.1660,'Tunnel entrance, Manali side · about 25 km'),
 ('sissu','North portal and Sissu',3130,32.4800,77.1250,'Tunnel exit, Lahaul side'),
 ('keylong','Keylong',3080,32.5715,77.0320,'About 71 km from Manali · last fuel at Tandi'),
 ('jispa','Jispa',3200,32.6400,77.1800,'About 92 km from Manali'),
 ('darcha','Darcha',3360,32.6750,77.2050,'About 7 km past Jispa · last village before the passes')]
# stretch between stop i and i+1: id, name, line
RS_ROAD=[('manali-solang','Manali to Solang','Through Palchan'),('solang-south','Solang to the tunnel','Dhundi side, where queues build after snow'),
 ('tunnel','Atal Tunnel','9.02 km, about 10 minutes inside'),('north-keylong','Sissu to Keylong','Along the Chandra, through Tandi'),
 ('keylong-jispa','Keylong to Jispa','Along the Bhaga river'),('jispa-darcha','Jispa to Darcha','Short stretch to the checkpost')]
# passes and side roads: id, name, line, weather stop or None
RS_PASS=[('darcha-shinku','Shinku La, to Zanskar','From Darcha · 5,091 m','shinku'),('darcha-sarchu','Baralacha La, to Leh','From Darcha · Manali to Leh highway',None),
 ('rohtang','Rohtang Pass','The old road over the top, not the tunnel',None),('kunzum','Kunzum La, to Spiti','From Gramphu, north of the tunnel',None)]
RS_WX=[s[:5] for s in RS_STOP]+[('shinku','Shinku La',5091,32.8300,77.2600)]  # weather points
RS_NAME={**{r[0]:r[1] for r in RS_ROAD},**{p[0]:p[1].split(',')[0] for p in RS_PASS}}
# the three tiles at the top
RS_TILE=[('Manali to the tunnel',['manali-solang','solang-south']),('Atal Tunnel',['tunnel']),('Tunnel to Jispa',['north-keylong','keylong-jispa'])]
RS_DEST=[('solang','Solang',['manali-solang'],'solang'),
 ('sissu','Sissu',['manali-solang','solang-south','tunnel'],'sissu'),
 ('keylong','Keylong',['manali-solang','solang-south','tunnel','north-keylong'],'keylong'),
 ('jispa','Jispa',['manali-solang','solang-south','tunnel','north-keylong','keylong-jispa'],'jispa'),
 ('shinku','Shinku La',['manali-solang','solang-south','tunnel','north-keylong','keylong-jispa','jispa-darcha','darcha-shinku'],'shinku'),
 ('leh','Leh',['manali-solang','solang-south','tunnel','north-keylong','keylong-jispa','jispa-darcha','darcha-sarchu'],'darcha'),
 ('spiti','Spiti',['manali-solang','solang-south','tunnel','kunzum'],'sissu'),
 ('rohtang','Rohtang Pass',['rohtang'],None)]
def rs_st(i):
    s=RS['segments'].get(i,{}).get('status','unknown');return s if s in RS_LBL else 'unknown'
def rs_note(i):return E(RS['segments'].get(i,{}).get('note',''))
def rs_perm(i):return rs_st(i)=='closed' and 'season' in RS['segments'].get(i,{}).get('note','').lower()
def rs_worst(ids):return max((rs_st(i) for i in ids),key=lambda s:RS_RANK[s])
def rs_cls(s):return 's-'+('x4' if s=='4x4' else s)
def rs_pill(s):return f'<span class="pill {rs_cls(s)}"><i></i><span>{RS_LBL[s]}</span></span>'
from datetime import datetime as _dt
RS_T=_dt.fromisoformat(RS['updated'])
RS_TS=RS_T.strftime('%-d %b, %-I:%M %p').replace('AM','am').replace('PM','pm')

# ---- altitude chart (desktop only; on phones the stop-by-stop list does the same job) ----
def rs_xy(i,n):return 60+i*(880/(n-1)),round(250-(RS_WX[i][2]-2000)/3300*190)
def rs_profile():
    n=len(RS_WX);pts=[rs_xy(i,n) for i in range(n)]
    area='M60,290 '+' '.join(f'L{x:.0f},{y}' for x,y in pts)+' L940,290 Z'
    s=['<svg viewBox="0 0 1000 300" class="rs-prof" aria-hidden="true">',
       '<defs><linearGradient id="rsA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="rgba(116,172,223,.28)"/><stop offset="1" stop-color="rgba(116,172,223,0)"/></linearGradient></defs>']
    (x2,y2),(x3,y3)=pts[2],pts[3];py=round(250-(3978-2000)/3300*190);mx=(x2+x3)/2
    s.append(f'<path class="ridge" d="M{x2-40:.0f},{y2+6} L{mx:.0f},{py} L{x3+40:.0f},{y3+6}"/><text class="rl" x="{mx:.0f}" y="{py-12}" text-anchor="middle">Rohtang ridge 3,978 m, the tunnel goes under it</text>')
    s.append(f'<path d="{area}" fill="url(#rsA)"/>')
    segs=[r[0] for r in RS_ROAD]+['darcha-shinku']
    for i,sid in enumerate(segs):
        (a,b),(c,d)=pts[i],pts[i+1]
        s.append(f'<path class="seg {rs_cls(rs_st(sid))}{" tun" if sid=="tunnel" else ""}" data-seg="{sid}" d="M{a:.0f},{b} L{c:.0f},{d}"/>')
    for i,(k,nm,alt,_,_) in enumerate(RS_WX):
        x,y=pts[i];short=nm.replace('North portal and ','')
        s.append(f'<g class="stop{" home" if k=="jispa" else ""}" data-stop="{k}" transform="translate({x:.0f},{y})"><circle class="hit" r="26"/><circle class="dot" r="7"/>'
                 f'<text class="t" y="-18" text-anchor="middle"></text><text class="sn" y="-36" text-anchor="middle"></text><text class="nm" y="{290-y}" text-anchor="middle">{short}</text></g>')
    s.append('</svg>')
    return ''.join(s)

def rs_route():
    out='<ol class="rt">'
    for i,(k,nm,alt,_,_,sub) in enumerate(RS_STOP):
        tag='<a class="tag" href="outdoors.html">Our domes are here</a>' if k=='jispa' else ''
        out+=(f'<li class="rt-stop{" home" if k=="jispa" else ""}" data-stop="{k}" id="stop-{k}"><details><summary>'
              f'<span class="nm"><b>{nm}</b><small>{alt:,} m · {sub}</small>{tag}</span>'
              f'<span class="w"><span class="ic"></span><span><b class="t num">--</b><small class="sn"></small></span></span></summary>'
              f'<div class="more"><p class="cd">Loading the forecast</p><div class="rs-days"></div><p class="rs-warn"></p></div></details></li>')
        if i<len(RS_ROAD):
            sid,rn,rsub=RS_ROAD[i];s=rs_st(sid);note=rs_note(sid)
            out+=(f'<li class="rt-road {rs_cls(s)}{" tun" if sid=="tunnel" else ""}" data-seg="{sid}"><span class="rd"><b>{rn}</b><small>{rsub}</small>'
                  f'<em class="nt">{note}</em></span>{rs_pill(s)}</li>')
    return out+'</ol>'
def rs_passes():
    return '<ul class="rs-pass">'+''.join(f'<li data-seg="{sid}" class="{"perm" if rs_perm(sid) else ""}"><span class="rd"><b>{n}</b><small>{sub}</small><em class="nt">{rs_note(sid)}</em></span>'
        +(f'<span class="pw" data-wx="{w}"></span>' if w else '')+rs_pill(rs_st(sid))+'</li>' for sid,n,sub,w in RS_PASS)+'</ul>'
def rs_tiles():
    t='<div class="rs-glance" id="rsGlance">'
    for lab,ids in RS_TILE:
        s=rs_worst(ids)
        t+=f'<div class="tile {rs_cls(s)}" data-segs="{",".join(ids)}"><small>{lab}</small><b><i></i><span>{RS_LBL[s]}</span></b><em></em></div>'
    return t+'</div>'
def rs_opts(name,opts,first):
    return '<div class="rs-opts">'+''.join(f'<label><input type="radio" name="{name}" value="{v}"{" checked" if v==first else ""}><span>{t}</span></label>' for v,t in opts)+'</div>'

RS_CSS='''<style>
:root{--ok:#6FCF97;--x4:#F4A85E;--no:#FF6B6B;--unk:rgba(255,255,255,.42)}
.s-open{--c:var(--ok)}.s-x4{--c:var(--x4)}.s-closed{--c:var(--no)}.s-unknown{--c:var(--unk)}
.rs-hero .sub{max-width:30em}
.rs-glance{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:24px;max-width:720px}
.rs-glance .tile{padding:14px 14px 12px;background:rgba(0,0,0,.55);box-shadow:inset 0 0 0 1px var(--line2),inset 0 3px 0 var(--c);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}
.rs-glance small{display:block;font:400 12.5px/1.3 Inter,"Inter fb",sans-serif;color:var(--faint);min-height:2.6em}
.rs-glance b{display:flex;align-items:center;gap:8px;margin-top:6px;font-size:clamp(16px,2vw,21px);line-height:1.15;color:var(--c)}
.rs-glance b i{width:10px;height:10px;border-radius:50%;background:var(--c);flex:none;animation:rsP 2.2s ease-out infinite}
.rs-glance em{display:block;font:400 12px Inter,"Inter fb",sans-serif;font-style:normal;color:var(--faint);margin-top:4px}.rs-glance em:empty{display:none}
@keyframes rsP{0%{box-shadow:0 0 0 0 color-mix(in srgb,var(--c) 70%,transparent)}100%{box-shadow:0 0 0 10px transparent}}
@media (prefers-reduced-motion:reduce){.rs-glance b i{animation:none}}
.rs-upd{margin-top:14px;font:400 14px/1.5 Inter,"Inter fb",sans-serif;color:var(--dim);max-width:720px}
.rs-upd.warn{color:var(--warm-l)}.rs-upd.warn b{color:var(--warm)}
.rs-acts{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}.rs-acts .btn{min-height:46px;font-size:15px;padding:0 18px}
.pill{display:inline-flex;align-items:center;gap:8px;flex:none;padding:7px 12px;font:500 13px Inter,"Inter fb",sans-serif;color:var(--c);box-shadow:inset 0 0 0 1px var(--c);background:color-mix(in srgb,var(--c) 12%,transparent);white-space:nowrap}
.pill i{width:8px;height:8px;border-radius:50%;background:var(--c)}
.old .rt-road .pill,.old .rs-pass li:not(.perm) .pill,.old .rs-prof .seg{opacity:.5}
.old .rt-road .pill span:after,.old .rs-pass li:not(.perm) .pill span:after{content:" (last update)";font-weight:400}
.rs-chk{display:grid;gap:26px;margin-top:30px}
@media(min-width:900px){.rs-chk{grid-template-columns:1.2fr 1fr;gap:56px;align-items:start}}
.rs-chk fieldset{border:0;padding:0;min-width:0}.rs-chk fieldset+fieldset{margin-top:22px}
.rs-chk legend{font:500 12.5px Inter,"Inter fb",sans-serif;letter-spacing:.09em;text-transform:uppercase;color:var(--warm-l);margin-bottom:12px}
.rs-opts{display:flex;flex-wrap:wrap;gap:8px}.rs-opts label{position:relative}
.rs-opts input{position:absolute;opacity:0;inset:0;cursor:pointer;margin:0}
.rs-opts span{display:inline-flex;align-items:center;min-height:46px;padding:0 18px;box-shadow:inset 0 0 0 1px var(--line2);font-size:16px;transition:box-shadow .2s,background .2s,color .2s}
.rs-opts input:checked+span{background:var(--sky);color:#000;box-shadow:inset 0 0 0 1px var(--sky);font-weight:500}
.rs-opts input:focus-visible+span{outline:2px solid var(--sky);outline-offset:3px}
.rs-res{padding:clamp(22px,3vw,34px);box-shadow:inset 0 0 0 1px var(--c),0 18px 60px -30px var(--c);background:color-mix(in srgb,var(--c) 8%,transparent);transition:box-shadow .3s,background .3s}
.rs-res .v{display:flex;align-items:center;gap:12px;font:600 clamp(28px,3vw,38px)/1.1 Outfit,"Outfit fb",sans-serif;letter-spacing:-.02em;color:#fff}
.rs-res .v i{width:14px;height:14px;border-radius:50%;background:var(--c);flex:none}
.rs-res .vp{color:var(--dim);margin-top:12px;font-size:17px}
.rs-res .btn{margin-top:20px}
.rs-prof-wrap{display:none}
@media(min-width:900px){.rs-prof-wrap{display:block;margin-top:34px}}
.rs-prof{display:block;width:100%;height:auto;overflow:visible}
.rs-prof .ridge{fill:none;stroke:rgba(255,255,255,.22);stroke-width:1.5;stroke-dasharray:4 5}
.rs-prof .rl{font:400 12px Inter,"Inter fb",sans-serif;fill:var(--faint)}
.rs-prof .seg{fill:none;stroke:var(--c);stroke-width:5;stroke-linecap:round}
.rs-prof .seg.tun{stroke-dasharray:2 9}
.rs-prof .stop{cursor:pointer}.rs-prof .hit{fill:transparent}
.rs-prof .dot{fill:#000;stroke:#fff;stroke-width:2.5;transition:fill .2s}
.rs-prof .stop:hover .dot{fill:var(--sky)}.rs-prof .stop.home .dot{stroke:var(--warm);fill:var(--warm)}
.rs-prof .t{font:600 15px Outfit,"Outfit fb",sans-serif;fill:#fff}.rs-prof .sn{font:500 12px Inter,"Inter fb",sans-serif;fill:var(--sky-l)}
.rs-prof .nm{font:400 13px Inter,"Inter fb",sans-serif;fill:var(--dim)}.rs-prof .home .nm{fill:var(--warm-l);font-weight:500}
.rs-key{display:flex;flex-wrap:wrap;gap:8px 18px;margin-top:22px;font:400 13px Inter,"Inter fb",sans-serif;color:var(--faint)}
.rs-key span{display:inline-flex;align-items:center;gap:7px}.rs-key i{width:10px;height:10px;border-radius:50%;background:var(--c)}
.rt{list-style:none;padding:0;margin-top:22px;max-width:860px}
.rt-stop summary{position:relative;display:flex;align-items:center;gap:14px;padding:16px 34px 16px 46px;list-style:none;cursor:pointer;min-height:68px}
.rt-stop summary::-webkit-details-marker{display:none}
.rt-stop summary:before{content:"";position:absolute;left:10px;top:50%;width:18px;height:18px;margin-top:-9px;border-radius:50%;background:#000;box-shadow:inset 0 0 0 3px #fff}
.rt-stop.home summary:before{background:var(--warm);box-shadow:inset 0 0 0 3px var(--warm-l),0 0 18px var(--warm)}
.rt-stop summary:after{content:"+";position:absolute;right:4px;top:50%;transform:translateY(-50%);font-size:24px;font-weight:300;color:var(--sky);transition:transform .3s var(--ease)}
.rt-stop details[open] summary:after{transform:translateY(-50%) rotate(45deg)}
.rt-stop summary:hover{background:var(--glass)}
.rt-stop .nm{flex:1;min-width:0}.rt-stop .nm b{display:block;font-size:21px;line-height:1.2}
.rt-stop .nm small{display:block;color:var(--faint);font-size:14px;line-height:1.4}
.rt-stop .tag{display:inline-block;margin-top:6px;font:500 12px Inter,"Inter fb",sans-serif;color:var(--warm-l);text-decoration:none;box-shadow:inset 0 -1px 0 var(--warm)}
.rt-stop .w{display:flex;align-items:center;gap:8px;text-align:right;flex:none}
.rt-stop .w svg{width:30px;height:30px;stroke:var(--sky-l);fill:none;stroke-width:1.6;stroke-linecap:round}
.rt-stop .w .t{display:block;font-size:23px;font-weight:600;line-height:1.1}.rt-stop .w .sn{display:block;font:500 12.5px Inter,"Inter fb",sans-serif;color:var(--sky-l);white-space:nowrap}
.rt-stop .more{padding:4px 0 22px 46px}
.rt-stop .cd{color:var(--dim);font-size:16px;margin-bottom:12px}
.rt-road{position:relative;display:flex;align-items:center;justify-content:space-between;gap:14px;padding:12px 0 12px 46px;min-height:62px}
.rt-road:before{content:"";position:absolute;left:17px;top:-8px;bottom:-8px;width:4px;background:var(--c);border-radius:2px;opacity:.9}
.rt-road.tun:before{background:repeating-linear-gradient(var(--c) 0 5px,transparent 5px 11px)}
.rt-road .rd b,.rs-pass .rd b{display:block;font-size:17px;font-weight:500;line-height:1.3}
.rt-road .rd small,.rs-pass .rd small{display:block;color:var(--faint);font-size:14px;line-height:1.4}
.nt{display:block;font-style:normal;color:var(--dim);font-size:14px;margin-top:3px}.nt:empty{display:none}
.rs-pass{list-style:none;padding:0;margin-top:24px;max-width:860px;border-top:1px solid var(--line)}
.rs-pass li{display:flex;align-items:center;gap:14px;padding:16px 0;border-bottom:1px solid var(--line)}
.rs-pass .rd{flex:1;min-width:0}.rs-pass .pw{font:500 14px Inter,"Inter fb",sans-serif;color:var(--sky-l);white-space:nowrap}
.rs-days{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;max-width:460px}
.rs-days div{padding:12px 8px;box-shadow:inset 0 0 0 1px var(--line);text-align:center}
.rs-days b{display:block;font:500 13px Inter,"Inter fb",sans-serif;color:var(--faint)}
.rs-days svg{width:30px;height:30px;margin:6px auto;stroke:var(--sky-l);fill:none;stroke-width:1.6;stroke-linecap:round}
.rs-days span{display:block;font-size:16px}.rs-days small{display:block;color:var(--sky-l);font:500 12.5px Inter,"Inter fb",sans-serif;min-height:17px}
.rs-warn{margin-top:12px;font-size:15px;color:var(--warm-l);max-width:36em}.rs-warn:empty{display:none}
.rs-src{margin-top:18px;font:400 12.5px/1.5 Inter,"Inter fb",sans-serif;color:var(--faint)}.rs-src a{color:var(--faint)}
.rs-tips{display:grid;gap:18px;margin-top:30px;counter-reset:t}
@media(min-width:760px){.rs-tips{grid-template-columns:repeat(2,1fr)}}@media(min-width:1100px){.rs-tips{grid-template-columns:repeat(3,1fr)}}
.rs-tips div{padding:24px;box-shadow:inset 0 0 0 1px var(--line)}
.rs-tips div:before{counter-increment:t;content:"0" counter(t);display:block;font:500 13px Inter,"Inter fb",sans-serif;color:var(--warm-l);margin-bottom:10px}
.rs-tips h3{font-size:21px}.rs-tips p{color:var(--dim);font-size:16px;margin-top:8px}
@media(max-width:520px){.rs-glance{gap:6px}.rs-glance .tile{padding:12px 10px 10px}.rs-glance small{font-size:11.5px}
 .rt-stop summary{padding-right:28px}.rt-stop .nm b{font-size:19px}.rt-stop .w svg{display:none}
 .rt-road{flex-wrap:wrap;gap:8px}.rs-pass li{flex-wrap:wrap;gap:8px}.rs-pass .rd{flex-basis:100%}}
</style>'''

RS_JS=r'''<script>
(function(){
var D=__DATA__,NAME=__NAME__,STOP=__STOP__,DEST=__DEST__,WA='https://wa.me/919816152788?text=';
var L={'open':'Open','4x4':'4x4 only','closed':'Closed','unknown':'Not confirmed'},RANK={'open':0,'unknown':1,'4x4':2,'closed':3};
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
var WX=null;
function cls(s){return 's-'+(s==='4x4'?'x4':s)}
function st(id){var s=(D.segments[id]||{}).status;return L[s]?s:'unknown'}
function worst(ids){return ids.map(st).sort(function(a,b){return RANK[b]-RANK[a]})[0]}
function perm(id){return st(id)==='closed'&&/season/i.test(D.segments[id].note||'')}
function stale(){return Date.now()-new Date(D.updated).getTime()>(D.fresh_hours||12)*36e5}
function setC(el,s){[].slice.call(el.classList).forEach(function(c){if(c.indexOf('s-')===0)el.classList.remove(c)});el.classList.add(cls(s))}
function when(){return new Date(D.updated).toLocaleString('en-IN',{timeZone:'Asia/Kolkata',day:'numeric',month:'short',hour:'numeric',minute:'2-digit'})}
function ago(){var m=Math.round((Date.now()-new Date(D.updated))/6e4);if(m<1)return 'just now';if(m<60)return m+' min ago';var h=Math.floor(m/60);if(h<48)return h+(h>1?' hours ago':' hour ago');return Math.floor(h/24)+' days ago'}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function track(n,p){try{if(window.yoloTrack)window.yoloTrack(n,p||{})}catch(e){}}
function renderTime(){var old=stale(),u=$('#rsUpd');document.body.classList.toggle('old',old);u.classList.toggle('warn',old);
  u.innerHTML=old?'<b>Not confirmed since '+when()+'.</b> Roads here change within hours. Message us before you leave.':'Checked by our team '+ago()+' ('+when()+')'+(D.note?'. '+esc(D.note):'');
  $$('#rsGlance .tile').forEach(function(t){var w=worst(t.getAttribute('data-segs').split(','));setC(t,old?'unknown':w);$('span',t).textContent=old?'Not confirmed':L[w];$('em',t).textContent=old?'Last update: '+L[w].toLowerCase():''});
  check()}
function render(){
  $$('[data-seg]').forEach(function(el){var id=el.getAttribute('data-seg'),s=st(id),p=$('.pill',el);
    if(el.tagName.toLowerCase()==='path'||el.classList.contains('rt-road'))setC(el,s);
    el.classList.toggle('perm',perm(id));if(p){setC(p,s);$('span',p).textContent=L[s]}var n=$('.nt',el);if(n)n.textContent=(D.segments[id]||{}).note||''});
  $('#rsSrc').textContent='Road status: '+(D.source||'our team')+'.';renderTime()}
var IC={clear:'<circle cx="16" cy="16" r="6"/><path d="M16 3v3M16 26v3M3 16h3M26 16h3M6.8 6.8l2.1 2.1M23.1 23.1l2.1 2.1M6.8 25.2l2.1-2.1M23.1 8.9l2.1-2.1"/>',
 cloud:'<path d="M9 24h14a5 5 0 0 0 .6-10A8 8 0 0 0 8.2 15.5 4.3 4.3 0 0 0 9 24z"/>',fog:'<path d="M6 12h20M4 17h24M7 22h18"/>',
 rain:'<path d="M9 19h14a5 5 0 0 0 .6-10A8 8 0 0 0 8.2 10.5 4.3 4.3 0 0 0 9 19z"/><path d="M11 23l-1.5 4M17 23l-1.5 4M23 23l-1.5 4"/>',
 snow:'<path d="M9 18h14a5 5 0 0 0 .6-10A8 8 0 0 0 8.2 9.5 4.3 4.3 0 0 0 9 18z"/><path d="M11 23v.1M16 26v.1M21 23v.1M13.5 29v.1M18.5 29v.1" stroke-width="3"/>',
 storm:'<path d="M9 18h14a5 5 0 0 0 .6-10A8 8 0 0 0 8.2 9.5 4.3 4.3 0 0 0 9 18z"/><path d="M17 20l-3 5h4l-3 5"/>'};
function kind(c){return c<=1?'clear':c<=3?'cloud':c<=48?'fog':(c>=71&&c<=77)||c==85||c==86?'snow':c>=95?'storm':'rain'}
function cond(c){return c==0?'Clear sky':c==1?'Mostly clear':c==2?'Partly cloudy':c==3?'Cloudy':c<=48?'Fog':c<=57?'Drizzle':c<=67?'Rain':c<=77?'Snow':c<=82?'Rain showers':c<=86?'Snow showers':'Thunderstorm'}
function svg(k){return '<svg viewBox="0 0 32 32" aria-hidden="true">'+IC[k]+'</svg>'}
function deg(t){return (Math.round(t)<0?'−':'')+Math.abs(Math.round(t))+'°'}
function snow24(w){var h=w.hourly,i=h.time.indexOf(w.current.time.slice(0,13)+':00'),s=0;if(i<0)i=0;for(var j=i;j<i+24&&j<h.snowfall.length;j++)s+=h.snowfall[j]||0;return s}
function cm(s){return s<1?Math.round(s*10)/10:Math.round(s)}
function wx(id){if(!WX)return null;var i=STOP.map(function(s){return s[0]}).indexOf(id);return i<0?null:WX[i]}
function paint(){
  $$('.rt-stop').forEach(function(li){var w=wx(li.getAttribute('data-stop'));if(!w)return;var c=w.current,d=w.daily,h='',dn=['Today','Tomorrow'],sn=snow24(w),m='';
    $('.ic',li).innerHTML=svg(kind(c.weather_code));$('.t',li).textContent=deg(c.temperature_2m);$('.sn',li).textContent=sn>=.5?'❄ '+cm(sn)+' cm in 24 h':cond(c.weather_code);
    $('.cd',li).textContent=cond(c.weather_code)+' now. Feels like '+deg(c.apparent_temperature)+', wind '+Math.round(c.wind_speed_10m)+' km/h.';
    for(var k=0;k<3;k++){var lab=dn[k]||new Date(d.time[k]+'T12:00').toLocaleDateString('en-IN',{weekday:'long'});
      h+='<div><b>'+lab+'</b>'+svg(kind(d.weather_code[k]))+'<span>'+deg(d.temperature_2m_min[k])+' to '+deg(d.temperature_2m_max[k])+'</span><small>'+(d.snowfall_sum[k]>=.5?cm(d.snowfall_sum[k])+' cm snow':'')+'</small></div>'}
    $('.rs-days',li).innerHTML=h;
    if(sn>=5)m='Heavy snow is forecast here. After this much snow the police often allow only 4x4 vehicles until the road is cleared.';
    else if(sn>=.5)m='Some snow is forecast here. Start early and carry chains.';
    else if(c.temperature_2m<=0)m='Below freezing. Watch for black ice in the shade and on bridges, especially in the morning.';
    $('.rs-warn',li).textContent=m});
  $$('.rs-prof .stop').forEach(function(g){var w=wx(g.getAttribute('data-stop'));if(!w)return;$('.t',g).textContent=deg(w.current.temperature_2m);var s=snow24(w);$('.sn',g).textContent=s>=.5?'❄ '+cm(s)+' cm':''});
  $$('.rs-pass .pw').forEach(function(p){var w=wx(p.getAttribute('data-wx'));if(w)p.textContent=deg(w.current.temperature_2m)+' now'})}
function loadWx(){var key='rsWx3',now=Date.now();
  try{var c=JSON.parse(sessionStorage.getItem(key)||'null');if(c&&now-c.t<9e5){WX=c.d;paint();check();return}}catch(e){}
  var u='https://api.open-meteo.com/v1/forecast?latitude='+STOP.map(function(s){return s[3]}).join(',')+'&longitude='+STOP.map(function(s){return s[4]}).join(',')+'&elevation='+STOP.map(function(s){return s[2]}).join(',')+
   '&current=temperature_2m,apparent_temperature,weather_code,wind_speed_10m&hourly=snowfall&daily=weather_code,temperature_2m_max,temperature_2m_min,snowfall_sum&timezone=Asia%2FKolkata&forecast_days=3';
  fetch(u).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){WX=Array.isArray(d)?d:[d];try{sessionStorage.setItem(key,JSON.stringify({t:now,d:WX}))}catch(e){}paint();check()})
  .catch(function(e){if(window.console)console.warn('weather',e);if(!WX)$$('.rt-stop .cd').forEach(function(p){p.textContent='Weather could not load right now. Try again in a minute.'})})}
function check(){var dv=$('input[name=rsDest]:checked'),cv=$('input[name=rsCar]:checked');if(!dv||!cv)return;
  var d=DEST.filter(function(x){return x[0]===dv.value})[0],car=cv.value,old=stale(),by={open:[],'4x4':[],closed:[],unknown:[]};
  d[2].forEach(function(id){by[old&&!perm(id)?'unknown':st(id)].push(NAME[id])});
  var season=d[2].every(function(id){return st(id)!=='closed'||perm(id)});
  var r=$('#rsRes'),s,v,p,list=function(a){return a.length>1?a.slice(0,-1).join(', ')+' and '+a[a.length-1]:a[0]},isare=function(a){return a.length>1?' are ':' is '};
  if(by.closed.length){s='closed';v=season?'Closed for the season':'Not today';p=list(by.closed)+isare(by.closed)+(season?'closed for the rest of the season.':'closed right now.')}
  else if(by['4x4'].length&&car==='2wd'){s='4x4';v='Only with a 4x4';p=list(by['4x4'])+isare(by['4x4'])+'open for 4x4 vehicles only. Local 4x4 taxis run from Manali.'}
  else if(old){s='unknown';v='Not confirmed';p='We have not checked the road in the last '+(D.fresh_hours||12)+' hours. Message us and we will tell you what we know.'}
  else if(by.unknown.length){s='unknown';v='Not confirmed yet';p='We have not confirmed '+list(by.unknown)+' yet. Message us before you leave.'}
  else{s='open';v='Yes, the road is open';p='Every stretch to '+d[1]+' is open'+(by['4x4'].length?', some for 4x4 only, which you have':'')+'. Start early'+(d[2].indexOf('tunnel')>=0?' and keep moving at the tunnel.':'.')}
  if(!old&&s!=='closed'&&d[2].some(function(id){var n=(D.segments[id]||{}).note||'';return /chain/i.test(n)&&(car==='2wd'||!/2wd|regular/i.test(n))}))p+=car==='2wd'?' Your car needs snow chains on the way.':' You need snow chains on the way.';
  var w=d[3]&&wx(d[3]);if(w&&s!=='closed'){var sn=snow24(w);if(sn>=.5)p+=' Snow is forecast at '+d[1]+' in the next 24 hours ('+cm(sn)+' cm).'}
  setC(r,s);$('.vt',r).textContent=v;$('.vp',r).textContent=p;$('a',r).href=WA+encodeURIComponent('Hi YOLO, is the road to '+d[1]+' open today?')}
$$('.rs-chk input').forEach(function(i){i.addEventListener('change',function(){check();track('road_check',{dest:$('input[name=rsDest]:checked').value,car:$('input[name=rsCar]:checked').value})})});
$$('.rs-prof .stop').forEach(function(g){g.addEventListener('click',function(){var k=g.getAttribute('data-stop'),li=$('#stop-'+k);track('road_stop',{stop:k,from:'chart'});
  if(li){$('details',li).open=true;li.scrollIntoView({behavior:'smooth',block:'center'})}else{var p=$('.rs-pass');if(p)p.scrollIntoView({behavior:'smooth',block:'center'})}})});
$$('.rt-stop details').forEach(function(d){d.addEventListener('toggle',function(){if(d.open)track('road_stop',{stop:d.parentNode.getAttribute('data-stop'),from:'list'})})});
$('#rsShare').addEventListener('click',function(){var t=(stale()?'Atal Tunnel road status':'Atal Tunnel road status, '+when()+': tunnel '+L[st('tunnel')].toLowerCase())+'. Live weather and road status from Manali to Jispa:',u=location.href.split('#')[0],b=this;track('road_share',{});
  if(navigator.share){navigator.share({title:document.title,text:t,url:u}).catch(function(){})}
  else if(navigator.clipboard){navigator.clipboard.writeText(t+' '+u).then(function(){b.textContent='Link copied'})}
  else{location.href='https://wa.me/?text='+encodeURIComponent(t+' '+u)}});
render();loadWx();setInterval(renderTime,6e4);
fetch('data/road-status.json?t='+Math.floor(Date.now()/6e4),{cache:'no-store'}).then(function(r){return r.ok?r.json():null}).then(function(j){if(j&&new Date(j.updated)>=new Date(D.updated)){D=j;render()}}).catch(function(){});
})();
</script>'''

def rs_page():
    wa=WA+'?text='+quote('Hi YOLO, how is the road through the Atal Tunnel today?')
    note=E(RS.get('note',''))
    extra=(rs_tiles()+f'<p class="rs-upd" id="rsUpd">Checked by our team on {RS_TS}{". "+note if note else ""}</p>'
           f'<div class="rs-acts"><a class="btn" href="#check">Check your trip</a><button type="button" class="btn ghost" id="rsShare">Share</button>{btn("WhatsApp us",wa,g=True,blank=True)}</div>')
    b=RS_CSS+hero('atal','The Atal Tunnel north portal building and the road into Lahaul','Live road status · Manali to Jispa','Atal Tunnel road status today',
        'Is the road open from Manali through the tunnel to Jispa? Our team checks it, and the weather at every stop is live.',extra,True,crumb(('Home','index.html'),('Atal Tunnel road status',None)))
    b=b.replace('<section class="ph short"','<section class="ph short rs-hero"',1)
    D=[(k,n) for k,n,_,_ in RS_DEST]
    chk=('<div id="check"></div>'+sh('Check your trip','Choose where you are going and what you drive. We check every stretch of road on the way.',eb='Step 1')+
         '<div class="rs-chk rv"><div><fieldset><legend>Where are you going?</legend>'+rs_opts('rsDest',D,'sissu')+'</fieldset>'
         '<fieldset><legend>What are you driving?</legend>'+rs_opts('rsCar',[('2wd','Regular car'),('4x4','4x4 / SUV with 4WD')],'2wd')+'</fieldset></div>'
         f'<div class="rs-res s-unknown" id="rsRes" aria-live="polite"><p class="v"><i aria-hidden="true"></i><span class="vt">Checking</span></p><p class="vp"></p>{btn("Ask us about this road",wa,blank=True)}</div></div>')
    b+=sec(chk)
    key='<div class="rs-key">'+''.join(f'<span class="{c}"><i></i>{t}</span>' for c,t in [('s-open','Open'),('s-x4','4x4 only'),('s-closed','Closed'),('s-unknown','Not confirmed')])+'</div>'
    route=(sh('The road, stop by stop','Manali to Darcha in order. The coloured line is the road between two places. Tap a place for its weather today and the next two days.',eb='Step 2')
           +key+f'<div class="rs-prof-wrap rv">{rs_profile()}</div>'+rs_route()
           +'<h3 style="margin-top:clamp(56px,7vw,90px)">Passes beyond Jispa</h3><p class="lede" style="font-size:17px">These close first in winter and open last in summer.</p>'+rs_passes()
           +'<p class="rs-src"><span id="rsSrc"></span> Weather: <a href="https://open-meteo.com/" target="_blank" rel="noopener">Open-Meteo</a> forecast for each place and its altitude, updated every 15 minutes. It is a forecast, not a weather station. Cover photo: <a href="https://commons.wikimedia.org/wiki/File:Atal_Tunnel_01_(cropped).jpg" target="_blank" rel="noopener">Atal Tunnel</a> by Jagseer S Sidhu, <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>, via Wikimedia Commons.</p>')
    b+=sec(route,cls='tight')
    T=[('Leave Manali early','The queue at the south portal builds from late morning, and the road is firmer before the sun is high. Aim to reach Solang by 8 or 9 am.'),
       ('Do not stop at the portals','Stopping inside the tunnel is not allowed, and cars stopping at the portals for photos and reels cause most of the jams. Park only where the police allow it.'),
       ('After fresh snow, think 4x4','After heavy snow the police often let only 4x4 vehicles go beyond Solang until the road is cleared. Local 4x4 taxis run from Manali.'),
       ('Fill up in Tandi','Tandi, just before Keylong, has the last reliable fuel on this route. Keylong has ATMs, pharmacies and the last proper market.'),
       ('Carry warm layers and water','If the road shuts behind you, you can wait for hours. Keep a jacket, water and something to eat in the car, and charge your phone.'),
       ('Check before you come back','Most people get stuck on the way back. Check this page again or message us before you start back to Manali.')]
    b+=sec(sh('Before you drive',eb='Good to know')+'<div class="rs-tips rv">'+''.join(f'<div><h3>{h}</h3><p>{p}</p></div>' for h,p in T)+'</div>',cls='tight')
    ts=rs_st('tunnel')
    F=[('Is the Atal Tunnel open today?',[f'See the top of this page. When we last checked ({RS_TS} IST) the tunnel was {RS_LBL[ts].lower()}. We update it from police and district updates and what our team sees on the road. If we have not checked for {RS.get("fresh_hours",12)} hours, the page says "not confirmed".']),
       ('Is the road from Manali to Jispa open?',['Look at the tile "Tunnel to Jispa" at the top, or choose Jispa under "Check your trip". Jispa is about 92 km from Manali, 3 to 4 hours through the tunnel, and usually stays reachable in winter until mid-January.']),
       ('Do I need a permit for the Atal Tunnel?',['No. No permit is needed for the Atal Tunnel. The Rohtang permit only applies if you drive over Rohtang Pass itself. More in our <a href="blog-atal-tunnel-guide.html">Atal Tunnel guide</a>.']),
       ('How far is the Atal Tunnel from Manali?',['The south portal is about 25 km from Manali, past Palchan and Solang. The tunnel is 9.02 km long and takes about ten minutes. Keylong is about 71 km from Manali and Jispa about 92 km.']),
       ('Is the Atal Tunnel open in winter?',['The tunnel stays open through most of the winter, but the roads on either side close after heavy snow, sometimes for a day or more. After fresh snow the police often allow only 4x4 vehicles until the road is cleared.']),
       ('Where does the weather on this page come from?',['From the Open-Meteo forecast model, run for each place and its altitude. It is a forecast, not a reading from a weather station on the road, so use it together with the road status.']),
       ('What should I do if I get stuck near the tunnel?',['Stay in your vehicle, keep warm and follow what the police tell you. In an emergency call 112. You can also call or WhatsApp us on +91 98161 52788 and we will tell you what we know.'])]
    b+=sec(sh('Questions people ask',eb='FAQ')+faq(F),cls='tight')
    b+=cta('Stay a night on either side','If the road closes, you will want a warm bed close by. YOLO Social and YOLO Homes are in Manali, and our domes are in Jispa, 92 km on through the tunnel.',
           btn('YOLO Outdoors, Jispa','outdoors.html')+btn('YOLO Social, Old Manali','social.html',g=True)+btn('YOLO Homes, Manali','homes-manali.html',g=True)+btn('Lahaul in Winter trip','experience-lahaul-winter.html',g=True))
    js=(RS_JS.replace('__DATA__',json.dumps(RS,ensure_ascii=False)).replace('__NAME__',json.dumps(RS_NAME))
        .replace('__STOP__',json.dumps([list(s) for s in RS_WX])).replace('__DEST__',json.dumps([[k,n,s,w] for k,n,s,w in RS_DEST])))
    b+=js
    title='Atal Tunnel Road Status Today: Open or Closed? | YOLO'
    desc='Is the Atal Tunnel open today? Live road status from Manali to Sissu, Keylong and Jispa, checked by our team in Lahaul, with snow and weather at every stop.'
    strip=lambda s:re.sub(r'<[^>]+>','',s)
    EXTRA_LD[RS_FN]=[
     {'@context':'https://schema.org','@type':'WebPage','name':'Atal Tunnel road status today','description':desc,'url':SITE+RS_FN,'inLanguage':'en-IN',
      'dateModified':RS['updated'],'about':{'@type':'Place','name':'Atal Tunnel','address':{'@type':'PostalAddress','addressRegion':'Himachal Pradesh','addressCountry':'IN'}},
      'publisher':{'@type':'Organization','name':'The YOLO Collective','url':SITE,'logo':{'@type':'ImageObject','url':SITE+'assets/images/v2/icon-180.png'}}},
     {'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':strip(' '.join(a))}} for q,a in F]},
     {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':SITE},{'@type':'ListItem','position':2,'name':'Atal Tunnel road status','item':SITE+RS_FN}]}]
    page(RS_FN,title,desc,'road',b)
    p=f'{O}/{RS_FN}';s=open(p).read();te,de=E(title),E(desc);k='atal'
    extra=(f'<link rel="canonical" href="{SITE}{RS_FN}"><meta property="og:type" content="website"><meta property="og:title" content="{te}"><meta property="og:description" content="{de}">'
           f'<meta property="og:url" content="{SITE}{RS_FN}"><meta property="og:image" content="{SITE}assets/images/v2/{k}.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{te}"><meta name="twitter:description" content="{de}"><meta name="twitter:image" content="{SITE}assets/images/v2/{k}.jpg">'
           '<link rel="preconnect" href="https://api.open-meteo.com" crossorigin>')
    if PROD and 'rel="canonical"' not in s:s=s.replace(f'<meta name="description" content="{de}">',f'<meta name="description" content="{de}">'+extra,1)
    if PROD and '"FAQPage"' not in s:s=s.replace('</head>',''.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in EXTRA_LD[RS_FN])+'</head>',1)
    open(p,'w').write(s)
rs_page()
