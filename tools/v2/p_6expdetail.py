# ---------------- the 12 experience detail pages, converted from the live markup ----------------
def tx(x):return html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',x or ''))).strip().replace(' ,',',').replace(' .','.')
def one(pat,s):
    m=re.search(pat,s,re.S);return tx(m.group(1)) if m else ''
EXBY={e['link']:e for e in EXD}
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
        se=one(r'mj-eyebrow">(.*?)</p>',sx);sh2=one(r'mj-heading">(.*?)</h2>',sx)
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
    ctah=one(r'(?s)mj-final-cta.*?mj-heading">(.*?)</h2>',s) or 'Plan it with us'
    wa=WA+'?text='+re.sub(r'\s','%20',E(f"Hi YOLO, I'd like to plan: {title}").replace('&#x27;','%27'))
    out+=cta(E(ctah),'Tell us your dates and group size. We arrange the guide, the transport and the plan, and reply on WhatsApp within the day.',btn('Plan on WhatsApp',wa,False,True)+btn('Where to stay',dest_u if dest_u!='experience.html' else 'index.html#stays',True))
    desc=re.search(r'<meta\s+name="description"\s+content="([^"]*)"',s)
    page(fn,title,desc.group(1) if desc else sub,'experience',out,'index.html#book')
    return True
EXDONE=[]
for e in EXD:
    fn=e['link']
    if 'stargazing' in fn:continue
    if PROD or True:
        if exp_detail(fn):EXDONE.append(fn)
