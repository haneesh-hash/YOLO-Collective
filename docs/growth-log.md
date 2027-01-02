# Traffic growth log: goal is 2× real traffic, ₹0 budget

Every change goes in the log below with its date, so it can be matched to movement in GA4 and Search Console.
(.htaccess blocks .md files, so this file is not served publicly.)

## How to measure (read this first)

**About 57% of GA4 "users" are bots.** In the 28 days to 3 Dec 2026, Singapore (132 users), the US (97), Brazil, France, the UK, Vietnam and others had ~0% engagement and 0–5 s on the site. They inflate "Direct" (62% of sessions, 16% engagement). Doubling raw sessions would be meaningless, so track these instead:

| KPI (28 days) | Baseline (6 Nov – 3 Dec 2026) | Target |
|---|---|---|
| Engaged sessions (GA4) | 260 | 520 |
| Active users, Country = India (GA4) | 283 | 566 |
| Key events (bookings, WhatsApp, calls) | 288 | 576 |
| Google clicks (Search Console, 3 months) | 311 (2 Sep – 1 Dec) | 620 |

Where to read them: GA4 → Reports → Acquisition → Traffic acquisition, metric "Engaged sessions"; add a comparison "Country = India". Search Console → Performance → 3 months.

### Baseline by source (GA4, 6 Nov – 3 Dec 2026)

| Source / medium | Sessions | Engagement rate | Key events |
|---|---|---|---|
| (direct) / (none) | 503 | 16% | 58 |
| whatsapp / social | 132 | 42% | 46 |
| google / organic | 90 | 69% | 84 |
| ig / social | 57 | 84% | 74 |
| chatgpt.com / ai-assistant | 22 | 36% | 20 |

Google and Instagram visitors are the most valuable (42% and 72% of their sessions led to a key event).

### Search Console opportunities (2 Sep – 1 Dec 2026)

| Page / query | Impressions | Clicks | Position | Why it matters |
|---|---|---|---|---|
| experience-gompa.html | 9,122 | 12 | 10.8 | Biggest page by far, stuck at the bottom of page 1 |
| "gumbok rangan" (+ altitude, height, where is, distance) | 6,600+ | 4 | 9–11.5 | People want facts the page did not answer directly |
| experience-stargazing.html | 954 | 24 | 4.7 | |
| kasol.html ("kasol workation" variants) | 630 / ~320 | 14 / 5 | 9–14 | |
| manali.html | 92 | 0 | 22.3 | Page 3: needs real content, not a title tweak |
| "yolo backpackers manali" | 103 | 3 | 15.6 | Old brand name; social.html never mentions it |
| "hotels/hostels in jispa", "jispa stays" | ~110 | 0 | 1.5–4 | Already ranking but nobody clicks: Google Maps pack is taking these, so a Google Business Profile matters |

## UTM links (use these everywhere you post the site, so traffic stops landing in "Direct")

| Where | Link |
|---|---|
| Instagram bio | `https://theyolocollective.com/?utm_source=instagram&utm_medium=social&utm_campaign=bio_link` |
| Instagram story link sticker | Instagram adds `ig / social` itself; no change needed |
| WhatsApp broadcast / status | `https://theyolocollective.com/?utm_source=whatsapp&utm_medium=social&utm_campaign=broadcast_2026_12` (change the month) |
| Google Business Profile: Outdoors | `https://theyolocollective.com/outdoors.html?utm_source=google&utm_medium=organic&utm_campaign=gbp_outdoors` |
| Google Business Profile: Social | `https://theyolocollective.com/social.html?utm_source=google&utm_medium=organic&utm_campaign=gbp_social` |
| Google Business Profile: Homes Manali | `https://theyolocollective.com/homes-manali.html?utm_source=google&utm_medium=organic&utm_campaign=gbp_homes_manali` |
| Hostelworld / Booking.com / Airbnb "website" fields | `https://theyolocollective.com/?utm_source=<site>&utm_medium=referral&utm_campaign=listing` |

GA4 → Traffic acquisition → dimension "Session campaign" shows each one separately.

## Change log

### 2026-12-04: Search snippets, Gumbok Rangan FAQ, FAQ tracking
- experience-gompa.html: title and description now answer "height", "location" and "from Jispa"; new visible "Questions people ask" section (7 questions) plus FAQPage structured data.
  Check after 2–4 weeks: GSC clicks and CTR for the page and for "gumbok rangan" queries (baseline 12 clicks / 9,122 impressions / 0.13% CTR).
- experience-stargazing.html: title/description target "jispa night sky" / "milky way" (baseline 24 clicks / 954 impressions, position 4.7).
- kasol.html: title/description lead with "Workation in Kasol" (baseline ~5 clicks / ~320 impressions on workation queries).
- New GA4 event `faq_open` (param `link_text` = the question opened) on every page with an FAQ or itinerary accordion. Shows whether the new answers are read.
- Assets bumped to ?v=3.
- Facts confirmed by the owner: Gumbok Rangan is around 5,000 m, about 63 km from Jispa.

### 2026-12-04 (same day, second round)
- experience-gompa.html: height corrected to ~5,000 m; new FAQ "How far is Gumbok Rangan from Jispa?" (63 km, ~3.5 h each way). Targets "jispa to gumbok rangan distance".
- social.html: title, description and a FAQ now say "formerly YOLO Backpackers"; schema alternateName "YOLO Backpackers Manali". Baseline: "yolo backpackers manali" 103 impressions, 3 clicks, position 15.6.
- outdoors.html: "Seen on Instagram" rail with 4 @yolo.outdoors reels (DbFVqB2RkSY, DfBhu3jR49C, DegVGLopRDT, DTs-6JCE7Dn). Instagram's script loads only when the rail scrolls near view, so page speed is unchanged for people who never reach it.
- Google Maps listings linked: "Read our reviews on Google" on outdoors.html and social.html, a "Reviews on Google" footer column on every page (except the homepage, which has its own footer), and sameAs in the LodgingBusiness/Campground/Hostel schema.
- New GA4 events: `reels_view` (list = yolo.outdoors) and `map_click` (link_url = the full Maps link, so each listing is separate).
- **Live 2026-12-04** (commit adb73f1, assets ?v=7; both rounds went live together). GA4 annotation "Traffic growth round 1+2 live" marks the day. First check: 18 Dec 2026, full check: 1 Jan 2027.

### 2026-12-04 (third round): YOLO Homes Kasol removed for now
- The owner asked to take YOLO Homes Kasol off the site for now; only YOLO Homes Manali stays.
- homes.html is no longer built; .htaccess sends it to homes-manali.html with a 302 (temporary) and it is out of sitemap.xml.
- Kasol removed from the Stays menu, booking dropdowns, homes hub, About page, homepage tile and three journal posts.
- kasol.html stays as a destination guide (it gets search traffic) but no longer offers a stay there: new title "Kasol Travel Guide: Parvati Valley, Kheerganga Trek & Best Time to Visit". Expect "kasol workation" clicks to drop.
- To bring Kasol back: see the comment above the commented-out page('homes.html', ...) in tools/v2/p_7kasolmanali.py.

### 2026-12-04 (fourth round): ratings match Google
- Outdoors now shows 4.1 · 270 Google reviews (was 4.9 · 64) and Social 4.3 · 367 (was 4.7 · 312), on the pages, the homepage, the Jispa guide and in the schema. About shows the combined Google rating, 4.2 from 637 reviews.
- The numbers live in GRATE in tools/v2/gen.py (the homepage chips are in tools/v2/src/hp/t7.html). Update both when Google's numbers move.
- Homes Manali still shows 4.9 · 87: it has no Google listing, so the source of that figure is unknown.

### 2026-12-04 (fifth round): three journal posts with their own URLs
- Until now every journal post lived inside blog.html as JSON and opened in an overlay (#story-N), so Google could not rank any single post. New posts are now standalone pages built by tools/v2/p_95posts.py (BlogPosting + FAQPage + BreadcrumbList schema, canonical, og tags). Any blogs.json entry with a "page" field links to its page from the journal.
- **blog-manali-to-shinku-la.html**: Manali to Shinku La road guide. Chosen because GSC shows "gumbok rangan" at 6,600 impressions (position 11.5) plus Lungnak valley, Deepak Tal, Darcha stays and "jispa to gumbok rangan distance", all on this road. Links to experience-gompa and experience-shinku-la, which now link back.
- **blog-manali-snow-guide.html**: where to see snow near Manali this winter (Solang, Sethan, Gulaba, Atal Tunnel, Sissu). Seasonal: snow searches peak Dec to Feb.
- **blog-offbeat-places-near-manali.html**: offbeat places near Manali, ending in Lahaul and Jispa.
- All three added to sitemap.xml. **Live 2026-12-04** (commit c39dc26); indexing requested for all three in GSC URL Inspection the same day.
- What to watch (from 1 Jan 2027): GSC impressions for "manali to shinku la", "shinkula pass", "snow in manali", "offbeat places near manali"; whether "gumbok rangan" moves from position ~11 onto page one.

### 2026-12-06: facts confirmed by the owner
- Gumbok Rangan height 5,520 m everywhere (was ~5,000 m on the page, ~4,000 m on the experiences hub card, 5,000–5,500 m in the Shinku La post).
- Outdoors check-in 1:00 PM in the FAQ and schema (was 12:00 noon in the FAQ, 14:00 in the schema).
- Homes Manali rating labelled "on Google and Booking.com".
- All Instagram links point to @the.yolo.collective (was instagram.com/theyolocollective on 32 links).
- Audit and plan: docs/website-plan.md, docs/audit/, analytics record in docs/analytics/.

### 2026-12-06: Atal Tunnel road status page

- New page **atal-tunnel-road-status.html** (in sitemap, linked from every footer and from the snow guide FAQ). Reels from the Atal Tunnel are going viral and nobody has a clear live status page, so this targets "atal tunnel road status today", "is atal tunnel open", "manali to keylong road status", "rohtang / shinku la / kunzum open".
- Road board (10 stretches, Jispa its own stop) from data/road-status.json, updated from staff messages with tools/road_status.py (how-to: docs/road-status.md). If not updated for 12 hours, the page says "not confirmed" instead of showing an old status.
- Live weather from Open-Meteo for 9 stops on an altitude profile, a "Should I drive today?" checker, share button, FAQ / WebPage / Breadcrumb schema.
- New GA4 events: road_check (dest, car), road_stop (stop), road_share. Also watch whatsapp_click from this page.
- Measure: GSC impressions and clicks for queries containing "atal tunnel" (baseline 0 for this URL); engaged sessions landing on this page; whether status updates on days of heavy snow bring spikes. Post the page link in IG stories on snow days with a UTM.

### 2026-12-06 (second round): Atal Tunnel page indexing and SEO

- Search Console: indexing requested for atal-tunnel-road-status.html (it was "URL is unknown to Google") and sitemap.xml resubmitted.
- Title shortened to "Atal Tunnel Road Status Today: Open or Closed? | YOLO", description cut to snippet length.
- Getting-there sections of outdoors.html, jispa.html and manali.html, and the Shinku La post FAQ, now link to the status page.
- tools/road_status.py now sets the page's sitemap lastmod on every road update.
- Measure: URL Inspection status in a few days; GSC queries containing "atal tunnel".

## Google Business Profiles (checked 2026-12-04)

| Property | Listing | Rating | Notes |
|---|---|---|---|
| YOLO Outdoors, Jispa | https://maps.google.com/?cid=3920631386342378305 | 4.1 (270) | Website field is http://www.theyolocollective.com/ with no UTM |
| YOLO Social, Old Manali | https://maps.google.com/?cid=14817072646108475311 | 4.3 (367) | Shows phone 070185 91758. A second, room-only listing "… Double Room, 1 Double Bed" also exists (likely created by an OTA) |
| YOLO Homes Manali | none found | | Needs a profile |
| YOLO Homes Kasol | none found | | Off the site for now (Dec 2026); not needed |

"YOLO Backpackers – Parvati Valley" (Pulga, 4.9, 58 reviews, phone 063932 53662) is a different business.

### 2026-12-09: facts sheet, part 1 (plan item F1)

- New **tools/v2/facts.py**: one place for the contact details, Jispa and road distances, pass and lake heights, and check-in times. gen.py loads it before building, and a list of exact text corrections (FIXES) is applied to the old page snapshots and the experience data, so a figure fixed once is fixed on every page.
- Fixed with it: Suraj Tal 4,950 m (listed higher than Baralacha La, 4,890 m) is now 4,880 m (owner confirmed 10 Dec) on the Twin Lakes page and the experiences hub card; the old "Jispa is 140 km from Manali" in the Jispa page's structured data now says about 92 km, matching the page; Keylong to Jispa is 21 km everywhere (was 20 on Outdoors and Jispa, 21 on the journal and road status page); a 12:00 check-in in Outdoors structured data would now read 13:00.
- Pages changed: experience-twin-lakes.html, experience.html, jispa.html, outdoors.html. Checked on desktop and 375 px: no console errors, no sideways scroll, structured data parses, booking and WhatsApp links present.
- Still to do in F1: make the journal posts, road status page and footer read the sheet instead of typed numbers. Deepak Tal was 4,270 m on the Jispa page; on the owner's word (10 Dec) it now says around 4,000 m.
- Measure: nothing directly; this protects trust and AI-search quoting. Check the Twin Lakes page for Suraj Tal queries in GSC from 1 Jan.

### 2026-12-10: journal post "Manali in January"

- New **blog-manali-in-january.html** (about 1,700 words, FAQ of 7, BlogPosting + FAQPage + Breadcrumb schema, in sitemap and blog.html). Target search: "manali in january" and "manali weather in january" (audit item #11, week 1). Chosen as the week 1 second post because neither the Atal Tunnel guide nor any other Monday post was on any branch; the Atal Tunnel guide is left for the next run.
- Links in: related cards on the snow guide, a line under "Getting there" on manali.html. Links out to social, homes-manali, outdoors, experience-lahaul-winter, experience-solang, the snow and offbeat posts and the road status page.
- Climate figures are deliberately rounded and hedged (days roughly 5 to 10 C, nights around freezing): two public sources disagreed, see the owner questions.
- Measure (from 1 Jan): GSC impressions and clicks for "manali in january", "manali weather january", "snow in manali january"; engaged sessions on this page; clicks from it to social.html and homes-manali.html.


### 2026-12-14: journal post "Atal Tunnel guide"

- New **blog-atal-tunnel-guide.html** (about 2,050 words, FAQ of 6, BlogPosting + FAQPage + Breadcrumb schema, in sitemap, llms.txt and blog.html). Target search: "atal tunnel", "atal tunnel timing", "atal tunnel permit", "atal tunnel length" (audit item #1). Covers rules, history, construction and both sides; live status stays on the road status page.
- Links in: road status page FAQ, the Beyond the Tunnel experience page, the snow guide. Cover photo atal.jpg is CC BY-SA 4.0 (Jagseer S Sidhu), credited at the foot of the post.
- Sources: Wikipedia "Atal Tunnel" and "Sissu"; The Tribune, 3 April 2026 (north portal restricted zone). No official timings or police speed notice was found, so the post prints no timetable and says roughly 40 to 60 km/h.
- Checked in headless Chrome at 375 and 1280 px (the preview server was declined in this unattended run): no sideways scroll, no broken images, no console errors.
- Found, not fixed: experience-manali-jispa FAQ still says Manali to Jispa is "About 140 km, 4 to 5 hours" (should be about 92 km, 3 to 4 hours; plan item F1).
- Measure (from 1 Jan): GSC impressions and clicks for queries containing "atal tunnel"; engaged sessions on this page; clicks from it to outdoors.html and experience-manali-jispa.html.

### 2026-12-16: Gumbok Rangan page (plan item F2)

- **experience-gompa.html** corrected: the route now goes Jispa, Darcha, Shinku La (5,091 m), Lungnak valley (it never mentioned crossing the pass, and gave two hours for the 7 km to Darcha). 63 km, not 65. Altitude warning names the pass. Overclaims and stray emojis removed. Added a short answer under the title, "Updated 16 December 2026" byline, a distance table, FAQs on Manali distance and "is it the same as Shinku La", spellings Gonbo Rangjon / Gombo Rangjon, and dateModified data.
- New links to it from jispa, outdoors, homepage footer, experience-shinku-la and experience-zanskar.
- Bullet lists on all experience pages now show the bold heading properly, without the emojis run into the text (part of F10).
- F1 still has its remainder open (other pages reading the facts sheet); F2 was taken first as F1 already had part 1 ticked.
- Checked: build, JSON-LD parses, local links exist, booking and WhatsApp links present. Browser preview done the same day at 375 px and desktop: no console errors, no horizontal scroll, JSON-LD parses, links present.
- Still wanted from the owner: 3 to 5 own photos of the peak with dates.
- Measure: GSC clicks and position for "gumbok rangan" / "gonbo rangjon" (baseline 6,468 impressions, position 11.5); first look 1 Jan.

### 2026-12-17: journal post "Lungnak Valley"

- New **blog-lungnak-valley.html** (about 2,100 words, FAQ of 6, BlogPosting + FAQPage + Breadcrumb schema, in sitemap, llms.txt and blog.html). Target search: "lungnak valley" (101 impressions, position 9.8, no page of its own; 13 Dec snapshot). It jumped ahead of Rohtang permit and Sissu for that reason.
- Links in: Gumbok Rangan page (replaces its Shinku La guide card), Zanskar Expedition page, Shinku La post.
- Distances and prices are the site's own figures. Village altitudes, rivers, Phugtal walk time and the 2026 Zanskar district come from Wikipedia (Kargyak, Testa, Purne, Phugtal Monastery, Zanskar).
- Checked at 375 and 1280 px in headless Chrome (preview server declined): no sideways scroll, no broken images, no console errors, JSON-LD parses, local links exist.
- Open for the owner: Phugtal walk (Zanskar page says "Trek 12 km"; the post says 2 to 3 hours each way from Purne) and the Zanskar page calling Phugtal "12th-century" (sources disagree; the post gives no date); own photos of Lungnak (the cover is the existing Zanskar valley photo).
- Measure (from 1 Jan): GSC impressions, clicks and position for "lungnak valley", "lungnak", "phugtal"; clicks from this page to experience-gompa and experience-zanskar.

### 2026-12-17 (second round): Phugtal walk corrected

- Owner: a road was built almost to Phugtal last year, so only about 1.5 km is left on foot. Updated the Lungnak post, the Zanskar Expedition page (was "Trek 12 km") and the experiences data. The post was pushed live on 17 Dec before this fix.
- "12th-century" removed from the Zanskar page and experiences data (sources disagree; owner agreed). Indexing of the Lungnak post requested in Search Console on 17 Dec. Owner to send photos of the valley.

### 2026-12-21: journal post "Rohtang Pass permit"

- New **blog-rohtang-pass-permit.html** (about 2,400 words with FAQ, FAQ of 6, BlogPosting + FAQPage + Breadcrumb schema, in sitemap, llms.txt and blog.html). Target search: "rohtang pass permit", "rohtang permit online", "rohtang pass open", "rohtang pass closed on tuesday" (audit item #10, week 2).
- Links in: guide card on experience-rohtang.html, a line in the Atal Tunnel guide (permit paragraph) and in the snow guide ("What is closed in winter"). Links out to experience-rohtang, the Atal Tunnel guide, the snow guide, road status, experience-hampta, social, homes-manali, outdoors.
- Sources: the official portal rohtangpermits.hp.gov.in, read 21 Dec 2026 (fees ₹500 + ₹50 congestion, ₹100 for buses/HMV; 800 petrol + 400 diesel a day, released at 10:00 and 16:00; next 2 days only; 3 permits a week per vehicle; vehicle max 10 years; PUC and ID; printout compulsory; no refunds; special permit 60 petrol + 40 diesel, once a season; weekly closure day "NONE"); Wikipedia "Rohtang Pass" (51 km, 3,978 m, open May to November) and "Marhi" (3,360 m). Gulaba 20 km and the ₹1,200 shared-car price are the site's own figures.
- Cover photo is the existing Lahaul winter photo (winter.jpg), captioned as Lahaul; there is no real photo of Rohtang on the site (rohtang.jpg is a dome interior).
- Phase 1 conflict found, not fixed: experience-rohtang.html still says "closed every Tuesday" (twice) and "Snowfields year-round at summit"; the portal now lists no closure day, and the post says so. Fix in the next improvement run (F10 style), after the owner confirms.
- Checked at 375 and 1280 px in headless Chrome (preview server needed an approval nobody could give in this unattended run): no sideways scroll, no broken images, no console errors except the local-only favicon 404, JSON-LD parses, local links exist. Also checked blog.html, experience-rohtang.html and the Atal Tunnel guide at 375 px.
- Measure (from 1 Jan, mostly from May when the pass opens): GSC impressions and clicks for queries containing "rohtang"; clicks from this page to social.html, homes-manali.html and experience-rohtang.html.

### 2026-12-21 (second round): Rohtang post, owner answers

- Pushed live on 21 Dec (f06b36a); live files matched the commit.
- Owner confirmed: ₹1,200 per person stays; driving over the pass into Lahaul needs a permit (added to the post and FAQ, no fee given as the portal does not list it); snow activities and adventure rides are on offer at the top (added: sledging, snow scooters, ski hire).
- New cover photo: "Rohtand So Much Snow" by Anshul24Sharma, CC BY-SA 4.0, Wikimedia Commons (credited at the foot of the post), as tools/v2/src/pv/rohtang_top.jpg. Also used on the journal card.
- Rechecked at 375 and 1280 px in headless Chrome: no sideways scroll, no broken images, JSON-LD parses.

### 2026-12-23: visible FAQs on the Jispa, Manali and Kasol guides (plan item F3)

- The three guides carried FAQPage data for 15 questions no visitor could see. Some answers were wrong: heated domes "year-round" (they close mid-January to end of February) and a YOLO Homes stay in Kasol (off the site). That data is gone.
- Each guide now has a visible "Questions people ask" section: Jispa 7, Manali 6, Kasol 5. The FAQPage data is made from the same text in tools/v2/p_0guidefaq.py, so they cannot drift apart. Google no longer shows FAQ rich results for sites like ours; the gain is useful text and honest data.
- New links from the guides to the road status page, stargazing, snow guide, Rohtang permit post, Social, Homes Manali and the Jispa guide. Sitemap dates updated for the three pages.
- Every figure was already on the site; nothing new was researched.
- Checked in headless Chrome at 375 and 1280 px, opened from disk (the preview server needed an approval nobody could give): no sideways scroll, no broken images, no script errors, FAQs open and close, JSON-LD parses, all 18 questions and answers match the visible text, booking and WhatsApp links present.
- Still there: the LodgingBusiness data on these three guides. Kasol is F4, Jispa and Manali are F6.
- Measure (from 1 Jan): GSC position and clicks for jispa.html (18.4), manali.html (33.4) and kasol.html (23.1), baseline 28 days in the 18 Dec snapshot; faq_open events on these pages.

### 2026-12-23 (second round): Rohtang season and Tuesday rule, owner's answer

- Owner: Rohtang is open from about 15 May to 10 December and is closed on Tuesdays. Pages disagreed before (June to October, May to October, May to November; Tuesday "used to be").
- Corrected on manali.html, experience-rohtang.html, the experiences hub card, the Rohtang permit, January and snow posts, and three old journal stories. The season and Tuesday rule are in tools/v2/facts.py.
- The permit post keeps one line saying the official portal listed no weekly closure day on 21 Dec 2026, after the season ended, and tells readers to check again. Recheck the portal in May.

### 2026-12-24: journal post "Sissu travel guide"

- New **blog-sissu-travel-guide.html** (about 2,300 words with FAQ, FAQ of 6, BlogPosting + FAQPage + Breadcrumb schema, in sitemap, llms.txt and blog.html). Target search: "sissu", "sissu in winter", "sissu manali distance" (audit item #4, week 2).
- Why this topic: it was the next open item in Phase 3. The 18 Dec snapshot suggested Jispa night sky, but its queries are small (24 and 21 impressions) and experience-stargazing.html already answers them, so it did not jump the queue.
- Links in: Atal Tunnel guide, snow guide, offbeat places post, Beyond the Tunnel and Lahaul in Winter pages. Links out to the same pages plus outdoors, social, homes-manali, jispa, road status, Rohtang permit and January posts.
- Sources: the site's own distances and times (Sissu to Keylong 31 km and to Jispa 52 km are subtractions); Wikipedia "Sissu" (3,120 m, Palden Lhamo Dhar, Labrang Gompa, Gyephang Goh 5,870 m); The Tribune, 3 and 19 Jan 2025 (2025 closure); Outlook Traveller, 14 Jan 2026 (2026 closure, 20 Jan to 28 Feb).
- **Conflict found, not fixed:** the snow guide (twice), January post and Atal Tunnel guide say a closure from "20 January to 28 February 2027 has been reported". The only source found for those dates is about 2026; no 2027 notice was found. The new post says 2027 is not confirmed. Waiting for the owner before changing the other three.
- Left out as uncertain: activity prices, bus times, length of the walk to the waterfall, whether visitors may enter the Raja Ghepan temple, mobile coverage.
- No photo of Sissu itself on the site: the cover is the existing Lahaul winter photo.
- Checked at 375 and 1280 px in headless Chrome, opened from disk (the preview server needed an approval nobody could give): this post, blog.html and the five pages that link to it. No sideways scroll, no broken images, no script errors, JSON-LD parses. Fonts and the manifest are blocked when opened from disk, so those two were not checked.
- Measure (from 8 Jan): GSC impressions, clicks and position for queries containing "sissu"; clicks from this page to outdoors.html and experience-manali-jispa.html. Update the closure table as soon as the 2027 dates are announced.

### 2026-12-24 (second round): Sissu closure dates corrected

- The Sissu post went live on 24 Dec (9691259); live files matched the commit.
- Owner confirmed on 24 Dec that Sissu closes to tourists from 20 January 2027. The Sissu guide, snow guide (text and FAQ), January post and Atal Tunnel guide now say so. The earlier "20 January to 28 February 2027 has been reported" is gone: the reopening date is not confirmed, so the posts say that and give 28 February as the end of the 2025 and 2026 closures.
- When the reopening date is known, update these four posts together.

### 2026-12-24 (from the office): Clearer photo descriptions on room and stay cards

- New photo descriptions (the hidden text read aloud to visitors using screen readers) are now on five room cards: the Rooftop and Shared Washroom rooms on the Homes Manali page, and the Couples' Retreat, Riverside Vista and Dome Loft on the Outdoors page. They use your exact words.
- On the Manali guide page, the YOLO Social card now describes its photo using your words. The Homes card there is unchanged.
- I left the Family & Friends dome as it is. The new text says "King bed", but the website says this room has a double and a single bed, and the photo can't show the bed size.
- I left the Cottage as it is. The new text says the window looks onto a snowy valley, but the photo shows a rocky slope and parked cars, not snow.
- Pages: homes-manali.html, manali.html, outdoors.html.

### 2026-12-27: the open Phase 1 fixes in one batch (F1 figures, F4, F6, F7, F9, F10)

- **Booking button on phones (F9):** on Outdoors, Social and Homes Manali it sat under the tab bar. Phones under 900 px tall now get a tighter fact grid without the sub-line; the homepage photo is 24 px shorter. At 375x667 and 375x812 the whole button is above the tab bar.
- **Homepage (F7):** "Google reviews: Outdoors · Social" links under the booking form, and the same footer as every other page (phone, email, reviews). No rating figure: the owner has not settled which Outdoors rating to quote.
- **Structured data (F6, F4):** one entry per stay, on its own page, instead of two; the extra stay entries on the homepage, Jispa, Manali and Kasol pages are gone. Outdoors map point is 32.64, 77.18 (was 32.53, 77.16). Social check-in is 1 PM, as its FAQ says (was 14:00).
- **Kasol (F4):** About no longer says we have homes in the Parvati Valley (the 2019 timeline entry stays). The journal story on paying with cryptocurrency is removed, as the plan says.
- **Figures (F1, F10):** Shinku La 5,091 m, Baralacha La 4,890 m, Manali to Jispa 92 km (one FAQ said 140).
- Checked in headless Chrome, all sitemap pages and the 404 page at 375 and 1280 px, outside services blocked: no sideways scroll, broken images, script errors or invalid JSON-LD. Not checked: a real iPhone, a live Stayflexi booking, Instagram embeds.
- Measure (from 8 Jan): booking_click from phones on outdoors.html, social.html and the homepage; baseline 177 booking clicks in the 28 days to 26 Dec.

### 2026-12-27 (second batch): one homepage address, new search titles, glass domes post

- **S5, S6 (site fixer's draft):** every link to the homepage now goes to `/`, and `/index.html` redirects there (301, tracking tags kept; tested on a local Apache). Every page points to one Organization entry, which lives on the homepage. S1 and S4 were already done.
- **Search titles and descriptions (SEO desk, from the 27 Dec snapshot):** atal-tunnel-road-status.html ("is atal tunnel open today": 438 impressions, position 9.1, 3 clicks), outdoors.html (most key events per view), blog-manali-in-january.html (564 impressions, position 8.7, 1 click).
- **New post blog-glass-domes-near-manali.html** (journal desk's draft, with the dome details already on outdoors.html added). Linked from outdoors.html, experience-stargazing.html and blog.html; in sitemap and llms.txt. This was Monday 28 December's topic: the Monday run should take the next one.
- **After 15 January 2027:** remove "Last night before the winter break: 15 January" from the outdoors.html description in gen.py and update the dates in the new post.
- Checked: all sitemap pages and the 404 page at 375 and 1280 px in headless Chrome, outside services blocked; all 30 links on the new post work.
- Measure (from 8 Jan): clicks for "is atal tunnel open today", outdoors.html and the January post; impressions for "glass dome manali" and "glamping near manali"; "/" and "/index.html" should merge in GA4.

### 2026-12-27 (third batch): lighter photos, steadier homepage, automatic sitemap

- **S2:** photo cards now tell the browser their real size (CARD, FEATC, ROOMC, PH3 in gen.py). All photos on a page, before and after: homepage on a 1440 px laptop 1,067 to 505 KB; experience.html on a 3x phone 1,939 to 1,182 KB; blog.html on a 3x phone 2,094 to 1,336 KB. Outdoors, Social and Homes Manali are unchanged on phones. The first journal card on a 1x laptop is slightly heavier (it was blurry before).
- **S3:** homepage layout shift on a slow connection at 1350 px: 0.155 to under 0.001. The booking block grew upwards while the page was still arriving.
- **S7:** sitemap.xml is written by the build. A page gets a new date only when its words change (tools/v2/sitemap-dates.json). New pages are added by themselves.
- Checked: all sitemap pages and the 404 page at 375 and 1280 px in headless Chrome, outside services blocked. Not checked: a real iPhone.
- **S8:** removed 11 unused files: hero.mp4, hero_original.mp4, hero_compressed_720p.mp4, hero_compressed_medium.mp4 (four copies of one clip), logo_v1.svg to logo_v6.svg, data/properties.json. Copies are in the project files. config.js stays: the admin page uses it and visitors cannot open it.

### 2026-12-28: journal post "Manali to Leh road status 2027"

- New **blog-manali-leh-road-status.html** (about 2,300 words with FAQ, FAQ of 6, BlogPosting + FAQPage + Breadcrumb schema, in sitemap, llms.txt and blog.html). Target search: "manali leh road status", "manali leh highway open", "manali leh highway opening date 2027" (audit item #2, week 3).
- Why this topic: next open item in Phase 3. The 27 Dec snapshot suggested "Jispa in winter" for today (about 21 impressions in 28 days); it stays the best candidate for Thursday 31 December, as the glass domes post is already done.
- **Update once a month** (next: end of January; every week from March). What to change is listed in the comment above the post in tools/v2/p_95posts.py.
- Links in: Ladakh trip, Twin Lakes trip, Shinku La post, snow guide. Not yet linked from the road status page: another run has unfinished edits to tools/v2/p_96road.py. Add a line there when that work lands.
- Sources: The Tribune (27 Mar, 25 and 26 Apr 2022; 26 Mar and 16 May 2023; 24 Apr and 19 Nov and 7 Dec 2024; 12 and 13 May, 21 and 30 Nov 2025; 12, 13 and 16 May and 9 Dec 2026); Outlook Traveller 24 Nov 2023; Himachal Guardian (PTI) 15 Oct 2026; Wikipedia "Leh-Manali Highway" (Nakee La, Lachulung La, fuel gap between Tandi and Karu); eaagman.hp.gov.in. Drive times are the site's own. "Plan for June" is our reading of past dates, and the post says so.
- **Conflict found, not fixed:** eaagman.hp.gov.in says vehicles entering Lahaul and Spiti must apply for an e-pass. Our Atal Tunnel, Sissu and road status pages say no permit is needed. The new post tells readers to check the portal. Waiting for the owner.
- Also found, not fixed: experience-twin-lakes.html puts Patseo before Deepak Tal; the order on the road looks to be the other way round.
- Left out as uncertain: when civilians were first allowed in 2024, distances between stops beyond Baralacha La, the fuel pump at Keylong, police phone numbers from third-party sites.
- Journal page: six cards, this one included, had no photo mapping in tools/v2/p_4exp.py, so five live cards showed a stand-in photo (the glass domes card had a light show). All now show the post's own cover.
- Checked at 375 and 1280 px in headless Chrome from a local server (the preview pane needs an entry in the main checkout's launch file), outside services blocked: this post, blog.html and the four pages that link to it. No sideways scroll, no broken images, no script errors, JSON-LD parses, local links exist.
- Measure (from 11 Jan, mostly from March): GSC impressions, clicks and position for queries containing "manali leh"; clicks from this page to outdoors.html and experience-ladakh.html.

### 2026-12-28 (second round): owner's answers on the Leh road post

- The post went live on 28 Dec (7dd1b18); live files matched the commit.
- **E-pass:** owner says none is needed for Lahaul. The line about the e-Aagman portal is out of the post; the other pages already said no permit. (The portal's own text still asks vehicles entering the district to apply, so recheck it before the season.)
- **Fuel:** owner says the Keylong pump is reliable. "Last fuel at Tandi" is now "Tandi or Keylong" on the Leh, Shinku La, Lungnak, Sissu and Atal Tunnel posts, the road status page and Beyond the Tunnel. Outdoors already said so.
- **Order of stops:** Patseo, then Deepak Tal. The Twin Lakes page was right; the Leh post is corrected.
- Still open: when tourists were first allowed to drive to Leh in spring 2024.

### 2026-12-29 (from the office): New rooftop photo on the YOLO Social page

- On the YOLO Social page, the painted-wall photo in the "Old Manali on your doorstep" section is now the rooftop terrace photo with trees in blossom and the valley behind.
- I opened the rooftop photo first, and it shows what the new description says.
- I didn't change any other photos, including the building photo at the top and the "Old Manali houses" photo you plan to swap next.
- The painted-wall photo still appears on the Experiences page, because the draft only asked for the change on the Social page.
- Pages: social.html.

### 2027-01-02 (from the office): New journal post: Is Jispa open in winter

- I added a new journal post, "Is Jispa open in winter?" It covers what is open this December and January, says the domes' last night is 15 January 2027 and that they stay closed to the end of February, and says the Swiss camps are closed until 15 May 2027. It also explains the snow line on the road status page and has six common questions with answers.
- I took "updated by our team in Manali and Jispa" out everywhere it appeared. Wherever the post mentions the road, it now only says the road status page has the latest. The snow line part and the snow line question now point to "the coloured road and the tiles at the top of the page", without saying who sets them.
- The post has its own new page and now shows on the journal page. It is also listed for search engines and AI assistants.
- The reopening date after February is left as "reopening dates to follow" because it isn't confirmed yet. I checked the winter riverbank photo, and it matches its description.
- Pages: blog-jispa-in-winter.html, blog.html.
