# ---------------- 404 ----------------
# Served by Apache for any missing URL (ErrorDocument in .htaccess). Not in the sitemap, not indexable.
b=hero('j_campus_sun','YOLO Outdoors domes in fresh snow with the sun over the valley, Jispa','Page not found','This trail has gone quiet.',
 'The page you are looking for has moved or never existed. Pick up the route from here.',
 '<div class="acts">'+btn('Back to home','index.html')+btn('See our stays','index.html#book',True)+btn('Experiences','experience.html',True)+btn('WhatsApp us',WA,True,True)+'</div>',short=True)
page('404.html','Page not found | The YOLO Collective','This page could not be found. Head back to The YOLO Collective home page, our stays or experiences.','',b)
if PROD:
    _p=O+'/404.html';_h=open(_p).read()
    _h=_h.replace('<head>','<head><base href="/"><meta name="robots" content="noindex">',1)
    open(_p,'w').write(_h)
