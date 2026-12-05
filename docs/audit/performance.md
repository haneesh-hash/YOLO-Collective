# Performance audit: theyolocollective.com

Date: 6 Dec 2026. Tool: Lighthouse 13.7.0 (local headless Chrome, mobile = Moto G Power emulation with simulated slow 4G; desktop = `--preset=desktop`). Plus curl checks of headers, sizes and markup.

**Field data (CrUX): not available.** The keyless PageSpeed Insights API returned "Quota exceeded … Queries per day", so no CrUX numbers were collected. A site this size may also be under the CrUX traffic threshold. INP therefore cannot be measured here. TBT is used as the lab proxy. To get field INP, check CrUX Vis (cruxvis.withgoogle.com) for the origin, or add the `web-vitals` library to `v2-track.js` and send INP/LCP/CLS to GA4.

## Scores

LCP / TBT in seconds / ms, CLS unitless. Thresholds: LCP <= 2.5 s, CLS <= 0.1, TBT <= 200 ms (lab proxy for INP <= 200 ms).

| Page | Mobile score | LCP | TBT | CLS | Mobile weight | Desktop score | LCP | TBT | CLS | Desktop weight |
|---|---|---|---|---|---|---|---|---|---|---|
| `/` (3 runs: 60, 98, 97; median shown) | 97 | 1.90 | 192 | 0.000 | 1.3 MB | 97 | 0.60 | 0 | **0.078** | 2.3 MB |
| `/outdoors.html` (2 runs: 94, 96) | 94-96 | 1.47-2.86 | 95-219 | 0.029 | 1.2 MB | 85 | 1.94 | 0 | 0.001 | 1.9 MB |
| `/social.html` (2 runs: 89, 99) | 89-99 | 1.83-3.14 | 48-84 | 0.000 | 1.2 MB | 95 | 1.47 | 0 | 0.040 | 2.0 MB |
| `/homes-manali.html` (2 runs: 85, 99) | 85-99 | 1.44-1.88 | 58-486 | 0.002 | 0.9 MB | 100 | 0.73 | 0 | 0.036 | 1.9 MB |
| `/experience-gompa.html` | 100 | 1.33 | 54 | 0.004 | 0.5 MB | 100 | 0.60 | 0 | 0.000 | 0.6 MB |
| `/experience.html` | 100 | 1.25 | 45 | 0.000 | 1.0 MB | 100 | 0.62 | 0 | 0.031 | 2.7 MB |
| `/blog.html` | 99 | 1.62 | 110 | 0.000 | 0.9 MB | 94 | 1.46 | 1 | 0.005 | **3.3 MB** |
| `/blog-manali-snow-guide.html` | 99 | 1.94 | 62 | 0.000 | 0.6 MB | 95 | 0.61 | 180 | 0.000 | 0.6 MB |
| `/manali.html` | 99 | 1.84 | 86 | 0.000 | 0.8 MB | 99 | 0.94 | 0 | 0.001 | 2.0 MB |

Accessibility 98-100, Best Practices 96-100, SEO 100 on every page.

**Overall: in the lab, all pages pass Core Web Vitals on most runs.** The real problems are:
1. **Big swings between runs.** The first homepage run scored 60: LCP 4.5 s, TBT 448 ms, Speed Index 13.7 s. In that run the HTML document took 7.8 s to arrive, and the lab TTFB reached 1.5-1.7 s on `/` and `/homes-manali.html`. HTML is never cached at the edge (see M1).
2. **Page weight.** Images are too large, especially on desktop (2-3.3 MB). The same font files download several times, and cards and thumbnails get images that are much bigger than needed.

Note on the hero video: the live homepage does **not** load a video. The v2 hero is a responsive WebP (`home_hero-800.webp`, 50 KB on mobile). `assets/images/hero-v2.mp4` (4.6 MB) is still deployed and publicly reachable. Only the pre-redesign snapshot `tools/v2/src/main-pages/index.html` references it, and visitors never download it. If it comes back, use `preload="none"` + poster + a 720p ~1 MB encode, and serve it only on desktop.

---

## Critical

None. No page fails a Core Web Vital in a typical lab run, and there is no render-blocking third party.

## High

### H1. Each font file downloads 2-3 times (about 112 KB wasted on every page)
`inter-400-latin.woff2` and `inter-500-latin.woff2` are the **same file** (md5 `65850a37…`, 48 KB). `outfit-300/600/800-latin.woff2` are also one identical file (md5 `98ccc2b7…`, 32 KB). They are variable fonts. Because `tools/v2/site.css` (and the inline CSS on `/`) declares one `@font-face` per weight with a different URL, the browser fetches the same bytes up to 5 times at VeryHigh priority, competing with the LCP image. Every page fetched 4-5 font requests (176-192 KB). One Inter file plus one Outfit file is 80 KB.

Fix (in `tools/v2/site.css` lines 2-6 and the homepage inline CSS source):
```css
@font-face{font-family:Inter;font-weight:300 800;font-display:swap;src:url(fonts/inter-400-latin.woff2) format('woff2')}
@font-face{font-family:Outfit;font-weight:100 900;font-display:swap;src:url(fonts/outfit-300-latin.woff2) format('woff2')}
```
Optionally add `<link rel="preload" as="font" type="font/woff2" crossorigin>` for the Outfit file used by the hero h1.

### H2. Below-the-fold images are not responsive and get the wrong `sizes`
- **Blog, experience and homes card grids use `sizes="100vw"`** because `img()` in `tools/v2/gen.py` defaults to `100vw` and most call sites don't override it. The counts are: `/blog.html` 22 of 25 images, `/experience.html` 14, `/homes-manali.html` 9. On desktop the browser picks the full 1400-2200 px master for a ~390 px card. Lighthouse estimates **2.4 MB of image savings on `/blog.html` desktop** (for example `dusk.webp` is 272 KB for a 388x291 slot, and `blog_hero.webp` is 705 KB).
  Fix: pass real sizes at each call site, e.g. `img(k,alt,sizes='(min-width:900px) 33vw, (min-width:600px) 50vw, 100vw')` in `p_4exp.py` lines 8/45/48, `p_3homesjispa.py` line 20, `p_2social.py` lines 42/44, `p_5about.py` line 30, and `p_7kasolmanali.py` line 32. Consider changing the default so it no longer assumes 100vw.
- **The homepage dome carousel ignores srcset.** `p_9home.py` lines 16-17 and 63 inject `src="${IMG[d[2]]}"` with the full master (`j_loft.webp` is 1692x1500 and 193 KB for a 297 px card; `d_vista/d_couples/d_family` are about 846 px and 82-99 KB each). That adds about 500 KB on mobile `/`. Fix: emit `srcset="${SS[d[2]]}" sizes="(min-width:900px) 30vw, 75vw"` from the existing `srcset()` output.
- **"Choose a stay" bottom-sheet thumbnails** (`dusk`, `social_hero`, `homes_chairs`, `sizes="88px"`) are in the closed `#ssheet` dialog on every page. They still load at **High** priority on page load, and because the smallest candidate is 480w they download 22 + 54 + 28 = **104 KB on every page view**. Fix: add a 176w (2x of 88) variant to `srcset()` for these keys, or a `thumb()` helper that writes `{k}-176.webp`. Also hide the sheet with `display:none`/`hidden` until it opens, so `loading="lazy"` actually defers them.

### H3. Homepage desktop CLS 0.078, close to the 0.1 limit
On `/` at desktop size, `section#sec0 > div.copy` (the hero copy block) shifts by 0.078. Smaller shifts on `a.btn.mag`, `#wcBtn` and `.proof .pr` are attributed to "Web font loaded" (Outfit/Inter swap). Other desktop pages show 0.03-0.04 from the same font swap. Real users on slower connections will see larger swaps.
Fix: (a) H1 cuts font bytes, so the swap happens sooner. (b) Add metric-matched fallbacks so the swap doesn't reflow, e.g. `@font-face{font-family:'Outfit fb';src:local('Arial');size-adjust:…;ascent-override:…}` and `font-family:Outfit,'Outfit fb',sans-serif`. (c) Give the hero `.copy` / `#wc` coupon row a fixed min-height so text or coupon changes can't move it.

## Medium

### M1. HTML is never cached at the edge, and TTFB swings widely
Every HTML response has `x-hcdn-cache-status: DYNAMIC` and no `Cache-Control`. Each page view therefore goes back to the Hostinger origin. Origin time is fast (`x-hcdn-upstream-rt` about 0.07-0.09 s), but TTFB measured with curl ranged 0.36-0.83 s, lab TTFB ranged 0.33-1.74 s, and one run took 7.8 s for the homepage document. That run alone made `/` score 60.
Fix: in hPanel → CDN, enable caching for HTML (the site is fully static), or add to `.htaccess`:
```apache
<FilesMatch "\.html$">Header set Cache-Control "public, max-age=300, s-maxage=86400"</FilesMatch>
```
If you do this, purge the CDN cache as part of the deploy step (push to main), so new pages show up immediately.

### M2. GA4 (gtag.js) is the largest script and the main cause of long tasks
`gtag/js` is 185 KB transferred and loads on every page. It produces 2-3 long tasks of 80-170 ms each on mobile (it is the top long-task source on `/`, `/social`, `/homes-manali` and `/blog`). It also adds `stats.g.doubleclick.net` and `google.co.in/ads/ga-audiences` beacons, so Google Signals / ads personalization is on. Inline page scripts add one 300-370 ms task on `/experience-gompa.html` and `/homes-manali.html` (TBT up to 486 ms in one run).
Fix: load gtag after `load` + idle (`addEventListener('load',()=>requestIdleCallback(()=>{…inject gtag…}))`), keeping the `dataLayer` stub inline so early `yoloTrack` events are queued. Turn off Google Signals in GA4 admin if ads audiences aren't used. Split heavy inline init on gompa/homes-manali (gallery/booking setup) into smaller chunks, or run it after first paint.

### M3. Instagram reels on `/outdoors.html` (8 embeds)
The reels are already lazy: `embed.js` is injected by an IntersectionObserver with `rootMargin:'400px'`, so they don't affect LCP or TBT in the lab. When a visitor scrolls near the section, however, `embed.js` plus 8 Instagram iframes load several MB and run long main-thread tasks. That is the most likely source of poor field INP on this page. Fix: use a facade. Show 8 static poster thumbnails (self-hosted WebP through `srcset()`) with a play button, and load `embed.js` / the single iframe only on click. As a smaller step, cut to 3-4 reels.

### M4. Booking.com images hotlinked on `/social.html`
The three room cards use `cf.bstatic.com/…/max1024x768/*.jpg` (219 KB + 134 KB + 83 KB JPEG, 1024x768 for a ~606 px slot). They download on mobile at page load (lazy, but within Chrome's lazy-load distance). Fix: download them into `assets/images`, add them to `IM` in `gen.py`, and render with `img(k,alt,sizes=…)`. They then become 30-60 KB WebPs and no longer need another origin connection.

### M5. Image compression and full-size masters
With WebP q=74 and `method=6`, Lighthouse still flags most `-800.webp` files as compressible (e.g. `home_social-800.webp` 136 KB, `social_hero-800.webp` 141 KB, `j_terrace-800.webp` 93 KB). Desktop `/` downloads `home_social.webp` (427 KB) and `home_homes.webp` (295 KB), because the jump from the 1200w step to the full master is large.
Fix in `srcset()`: add a 1600w step, cap the master at 1920-2000 px, and use q≈65 for widths >= 1200. Consider also emitting AVIF via `<picture>` (Pillow 11+ / pillow-avif-plugin). AVIF is typically 30-50 % smaller than WebP for these photos.

## Low

- **L1. Two render-blocking stylesheets.** Inner pages block on `v2.css` (7.4 KB br) and `v2-app.css` (1.8 KB br). Lighthouse estimates 80-150 ms. Concatenate `app.css` into `v2.css` in `gen.py` (one request), or inline `v2-app.css`.
- **L2. Cache lifetimes.** Static assets get `max-age=604800` (7 days). Everything is versioned (`?v=7`) or rarely changed, so fonts, `/assets/images/v2/*` and `?v=` CSS/JS can use `max-age=31536000, immutable` via `.htaccess` `<FilesMatch "\.(woff2|webp|jpg|png|svg)$">`. Some responses also carry a past `Expires` (e.g. fonts: `Expires: 26 Nov 2026`) alongside `max-age`. It is harmless, but setting headers explicitly makes it consistent.
- **L3. Redundant `src` swap on `/`.** The homepage inline script runs `$$('[data-i]').forEach(e=>e.src=IMG[e.dataset.i])`, which rewrites `src` on the hero and section images to the full `.jpg`. With `srcset` present the browser keeps the WebP, but the swap re-runs image selection on the LCP element. Remove it from the `p_9home.py` template.
- **L4. Infinite animations.** The marquee (`animation: mq 60s linear infinite`) and pulse dots keep the page visually changing. Together with the parallax rAF loop and the 2.6 s hero scale-in, this inflates Speed Index (13.7 s in the bad run, about 2 s normally). Pause them until after load, and respect `prefers-reduced-motion` for the marquee too.
- **L5. Missing `width`/`height` on most `<img>`.** `img()` never emits dimensions. Current CLS is low because the containers have CSS sizes, but adding `width`/`height` (known from Pillow in `srcset()`) is a cheap safeguard.
- **L6. Dead video files deployed.** `assets/images/hero.mp4` (14.7 MB), `hero_original.mp4` / `hero_compressed_720p.mp4` (15.4 MB each) and `hero-v2.mp4` (4.6 MB) are public but unused. They don't affect page speed, but they waste deploy and storage space. Leave them out of the deploy, or add them to the `.htaccess` 404 list.

## What is already good
- Brotli on HTML/CSS/JS, HTTP/2 + HTTP/3 (`alt-svc h3`), Mumbai edge (`mum-edge`).
- Every LCP image is a responsive WebP with `fetchpriority="high"`, discoverable in the HTML, not lazy. LCP resource load delay is under 80 ms on every page.
- `font-display: swap`, self-hosted fonts, no Google Fonts.
- Stayflexi is a plain link (no widget script). The Instagram script is lazy. Lab main-thread work is small (DOM about 530 elements on `/`).
- Single-hop redirects: http → https, www → apex, `homes.html` → `homes-manali.html` (302).

## Suggested order
H1 (fonts, 10 min) → H2 (sizes + carousel srcset + 176w thumbs) → M1 (HTML edge cache) → H3 (font fallback metrics) → M2 (defer gtag) → M3/M4/M5 → Lows. Bump `VER` in `gen.py` after CSS/JS changes (7-day cache).

Raw Lighthouse JSON for this run: `/private/tmp/claude-501/s/091114337029/scratchpad/lh/` (temporary).
