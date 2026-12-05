# Content Quality Audit: theyolocollective.com

- Audited: 6 Dec 2026, live site, all 31 URLs in sitemap.xml (each returned 200). Fetched with curl and parsed offline.
- Method: Google QRG (Sept 2025) E-E-A-T lens, word counts (main content, nav and footer excluded), 6-gram boilerplate overlap across pages, Flesch Reading Ease, JSON-LD inspection, contextual internal-link graph, and fact checks between pages.
- Context: GSC 2 Sep to 1 Dec 2026. `experience-gompa.html` 9.1k impressions at about position 11. `manali.html` at about 22 with 0 clicks. `kasol.html` ranks for Kasol queries. Stargazing at about 4.7.

---

## 1. Scores

| Metric | Score | Notes |
|---|---|---|
| **Overall content quality** | **58 / 100** | Three new journal posts are strong (68–75). Most experience pages and the Manali page are thin, contain factual errors and use templates. |
| E-E-A-T: Experience (20%) | 62 | Real first-hand voice in the 3 new posts ("our rule for guests", "the figures below are the ones we drive"). Experience pages are mostly generic brochure copy. |
| E-E-A-T: Expertise (25%) | 50 | No named people anywhere. Facts conflict between pages (altitudes, directions, timings). |
| E-E-A-T: Authoritativeness (25%) | 42 | Google ratings are shown (good). There are no press mentions, no cited sources outside the Shinku La post, and the founder is unnamed. |
| E-E-A-T: Trustworthiness (30%) | 55 | Phone, email and WhatsApp appear on every page (good). Against that: stale and false claims (Kasol lodging schema, a crypto post, "operates through winter", women-only dorms with no dorms listed), FAQ schema that doesn't match the visible page, and anonymous testimonials. |
| **Weighted E-E-A-T** | **52 / 100** | 0.2×62 + 0.25×50 + 0.25×42 + 0.3×55 |
| **AI-citation readiness** | **54 / 100** | Blog posts have good "at a glance" tables and FAQs. Elsewhere the same fact has several values (Shinku La 5,091 vs 5,100 vs 5,090 m; Gonbo Rangjon ~4,000 vs ~5,000 vs 5,520 m; Suraj Tal 4,950 m higher than Baralacha La 4,890 m). LLMs avoid sources that contradict themselves. No `llms.txt` (404). |
| Readability | Good | Flesch 50–64 on most pages, written in plain English. Blog index (27) and careers (29) score low only because of card and list formatting, not prose. |

---

## 2. Page-by-page table

Words = main-content words (nav and footer stripped). Unique = words not shared with 4 or more other pages. Floors: homepage 500, service or stay page 800, location page 500–600, blog 1,500.

| Page | Type | Words | Unique | Dated / author | FAQ (visible) | Schema | Verdict and main issue |
|---|---|---|---|---|---|---|---|
| `/` (index) | Home | 442 | 371 | No | No | LodgingBusiness, Org | Below the 500 floor. H1 "Live your adventure" has no keyword. Doesn't link to the gompa page, the journal posts or `manali.html`. |
| about | About | 517 | 458 | No | No | none | Founder quote is unattributed ("Founder, The YOLO Collective"). Still says "homes in … the Parvati Valley" and "2019 Kasol". No team names or photos. |
| manali | Location guide | 508 | 447 | No | **Schema only (5 Qs not visible)** | LodgingBusiness, FAQPage | **Intent mismatch.** Title targets "Manali Hostels & Homestays" (an OTA-dominated SERP) but the body is a thin guide. "When to go" leaves out Sep–Nov. No links to Solang, Rohtang, the snow guide or the offbeat post. |
| kasol | Location guide | 456 | 397 | No | **Schema only** | **LodgingBusiness "The YOLO Collective Kasol"** (closed) | Ranks, but thin. The schema claims a Kasol property that no longer exists. Almost no internal links in or out. |
| jispa | Location guide | 513 | 448 | No | **Schema only** | LodgingBusiness, FAQPage | Title "Jispa Glamping, Luxury Domes" competes with `outdoors.html`. Deepak Tal is given as 4,270 m (commonly cited as about 3,750 m). "Things to do" doesn't link to the twin-lakes, Shinku La or gompa pages. |
| jispamenu | Menu | 912 | 862 | No | n/a | none | Fine as a utility page. Low SEO value. |
| social | Stay | 693 | 626 | No | Yes (6) | Hostel, AggregateRating | Under 800. FAQ promises "women-only dorms" but only private rooms are listed. Good rename FAQ (Backpackers → Social). |
| homes-manali | Stay | 548 | 481 | No | Yes (5) | LodgingBusiness, AggregateRating 4.9 (87) | Under 800. The source of the 4.9 rating isn't stated. No address or area name ("above Old Manali" only). |
| homes-hub | Hub | 307 | 248 | No | No | WebPage | Thin. **Cannibalises `homes-manali`**: same title target, only one home. Consider a 301 to homes-manali or noindex. |
| outdoors | Stay | 1,147 | 1,074 | No | Yes | Campground, LodgingBusiness, AggregateRating | Best stay page. Airport "Bhuntar, about 190 km" is wrong (about 140 km). "Fill up at Tandi or Keylong" conflicts with the blog ("no reliable fuel after Tandi"). Testimonials are anonymous. No links to experience pages. |
| experience (hub) | Hub | 764 | 698 | No | No | TouristAttraction | Title says "12 adventures", the stat says 13. Gompa card says "~4,000m". |
| experience-gompa | Experience | 2,011 | 1,910 | No | Yes (8) | TouristAttraction, FAQPage | **Highest-value page, with factual errors.** See C1. |
| experience-stargazing | Experience | 452 | 391 | No | No | TouristAttraction | Already at position 4.7. Thin, with no FAQ. "Bortle 1–2" is an unmeasured claim. |
| experience-shinku-la | Experience | 385 | 281 | No | No | none | "Drive **south** to Darcha" (it is north). "Snow year-round" contradicts the blog. 5,100 m vs 5,091 m. Season May–Oct vs the blog's Jun–Oct. |
| experience-twin-lakes | Experience | 400 | 300 | No | No | none | Suraj Tal "4,950 m" sits **above** the Baralacha La "summit (4,890 m)", which is impossible. "Best time" section is empty. |
| experience-manali-jispa | Experience | 367 | 257 | No | No | none | Thin (29% boilerplate). Season "Mar–Jan" conflicts with the dome closure. Unclear ATM note. |
| experience-rohtang | Experience | 339 | 239 | No | No | none | Thin. "Snowfields year-round at summit" is overstated. Permit steps are vague. |
| experience-solang | Experience | 338 | 228 | No | No | none | Thinnest experience page (32% boilerplate). |
| experience-rafting | Experience | 589 | 485 | No | No | none | OK. No prices. |
| experience-bhrigu | Experience | 534 | 430 | No | No | none | OK. Says "1 day hike" with no distance or trailhead detail. |
| experience-hampta | Experience | 498 | 388 | No | No | none | High search volume but thin compared with competitors (Indiahikes and others run 2–4k words). |
| experience-ladakh | Experience | 533 | 423 | No | No | none | **Near-duplicate** of the ladakh-circuit page (Days 1–7 identical). "Tanglang La second highest motorable pass" is a myth. |
| experience-ladakh-circuit | Experience | 413 | 303 | No | No | none | Duplicate. Merge into one page. |
| experience-zanskar | Experience | 458 | 348 | No | No | none | "Day 6 Rangdum → Jispa 7–8 hrs" isn't feasible (about 250 km of rough road via Padum). "Drang Drung largest in Ladakh" is wrong (Siachen). |
| blog (index) | Hub | 1,164 | 1,104 | Yes (cards) | No | none | 18 legacy posts exist only as JSON inside this page and open in `#story-N` modals. **None are indexable URLs.** See H3. |
| blog-manali-to-shinku-la | Blog | 2,627 | 2,559 | **Yes** (team, 4 Dec 2026) | Yes (10) | BlogPosting, FAQPage, Breadcrumb | **Model page.** First-hand, sourced (Wikipedia, the 2025 restoration date), clear tables. |
| blog-manali-snow-guide | Blog | 1,595 | 1,515 | Yes | Yes | BlogPosting, FAQPage | Good. Month table is very citable. |
| blog-offbeat-places-near-manali | Blog | 1,128 | 1,060 | Yes | Yes | BlogPosting, FAQPage | Under 1,500. Needs distances and times for every place, plus maps. |
| contact | Utility | 170 | 120 | n/a | No | none | Fine. Add an address and map per property (NAP). |
| franchise | Utility | 310 | 260 | n/a | No | none | Fine. Low priority. |
| work-with-us | Utility | 1,191 | 1,141 | n/a | No | none | Fine. |

Pattern: the 12 experience pages share one template ("Packing checklist / Best time to go / Plan on WhatsApp"). 8 of the 12 are 340–590 words with 20–32% boilerplate, no FAQ, no schema, no dates and no author. That matches the "repetitive structure across pages, generic phrasing" marker in the Sept 2025 QRG.

---

## 3. Findings

### Critical

**C1. The Gumbok Rangan / Gonbo Rangjon page (9.1k impressions, position about 11) has factual errors and contradicts the site's own Shinku La guide.**
- The itinerary never says you cross **Shinku La (5,091 m)**. It says "cross the Shinku La approach road" and "At Palamo, the route veers off the main highway", yet the Shinku La post says the turn is just before Darcha, and that Palamo is on the Shinku La road itself.
- "6:00–8:00 AM Jispa to Darcha". Darcha is 7 km and 15 minutes away (the site's own table).
- Height is given as "~5,000 m" (page and FAQ) and "~4,000 m" (hub card). The Shinku La post says the base is about 4,500 m and the summit 5,000–5,500 m (Wikipedia 5,520 m).
- Difficulty "Easy" and "Lungnak Valley … no permit". It should state the 5,091 m pass crossing and the AMS risk plainly.
- Overclaims: "No other peak in the Himalayas has this geometry" and "no insects, no water, no wind" (next to a river).
- Emojis are used as bullets (🏛 🌎 📷 🚀) and render as noise in snippets.
- **Fix (owner action, highest ROI on the site):**
  - Add a 50-word answer block under the H1 that covers: location (Kurgiakh/Lungnak valley, Zanskar, Ladakh), summit height with source, base height, distance from Jispa (about 63 km), from Shinku La (about 18 km) and from Manali (about 155 km), the season and the permit rule.
  - Rewrite the itinerary with realistic times: Jispa → Darcha turn → Shinku La → Gonbo Rangjon.
  - Use one canonical altitude everywhere.
  - Add "Updated [date] · By [named guide/owner]" and 3–5 of your own captioned photos (date taken, guests at the base).
  - Add a distance table and a "Gonbo Rangjon vs Shinku La" FAQ.
  - Cover spelling variants in copy and FAQ: Gonbo Rangjon, Gumbok Rangan, Gombo Rangjon, Gonbo Rangjon peak.
  - Link to it from `jispa.html`, `outdoors.html`, the homepage experiences block, `experience-shinku-la.html` and `experience-zanskar.html`. Today it has only 2 contextual inbound links.
  - Moving from position 11 to 3–5 on 9k impressions is worth roughly 300–700 extra clicks per quarter.

**C2. FAQPage schema on `jispa.html`, `manali.html` and `kasol.html` marks up 5 questions each that are not visible on the page.** This is a structured-data guideline violation and could lead to a manual action or loss of rich results. **Fix:** render the Q&As visibly (this also adds about 300 useful words per page) or remove the schema.

**C3. Stale or false business claims (Trust).**
- (a) `kasol.html` JSON-LD declares a `LodgingBusiness` "The YOLO Collective Kasol" (closed 4 Dec). Remove it and keep only Article/WebPage + Breadcrumb.
- (b) The About timeline and body still describe Kasol/Parvati homes.
- (c) The legacy post "We've Accepted Cryptocurrency Since 2020" says crypto is accepted "for all stays … YOLO Homes in Kasol … at checkout". Unless that is true today on Stayflexi, delete it. It is a trust and regulatory risk.
- (d) The legacy post "Winter in Lahaul" says Outdoors "operates through winter", but the domes close mid-Jan to end-Feb.
- (e) The Social FAQ mentions "women-only dorms" but no dorms are listed.
- (f) A legacy post "Storm the Peaks" has the body "Coming soon."

**C4. Altitude, distance and direction figures conflict across pages.** AI engines and Google's systems both discount sources that contradict themselves.

| Fact | Values on the site | Use |
|---|---|---|
| Shinku La | 5,091 / 5,100 / 5,090 m | 5,091 m (16,703 ft) |
| Suraj Tal | 4,950 m (higher than Baralacha La 4,890 m) | about 4,880 m, check your source |
| Deepak Tal | 4,270 m | about 3,750 m, check your source |
| Gonbo Rangjon | ~4,000 / ~5,000 / 5,520 m | one figure, with base vs summit stated |
| Bhuntar → Jispa | 190 km | about 140 km |
| Darcha direction | "drive south to Darcha" | north |
| Rangdum → Jispa | 7–8 h | not feasible |
| Last fuel | Tandi or Keylong / Tandi | Tandi |

**Fix:** keep one facts table (e.g. `docs/facts.md`) and correct every page against it.

### High

**H1. `manali.html` intent mismatch (position about 22, 0 clicks).** The title "Manali Hostels & Homestays" targets a transactional SERP that Booking, Hostelworld and Zostel dominate. The page is a 508-word guide with hidden FAQs. Kasol ranks because its title is guide-intent ("Kasol Travel Guide…").
- **Fix:** retitle to "Manali Travel Guide (2027): Best Time, How to Reach, Old Manali & Things to Do". Expand to 1,500+ words: month table, Delhi/Chandigarh transport with times and fares, Old vs New Manali, a 3-day plan, and visible FAQs.
- Link it to the Solang, Rohtang, rafting, Hampta and Bhrigu pages, the snow guide, the offbeat post, `social.html` and `homes-manali.html`.
- Let `social.html` own "hostel in Old Manali / backpacker hostel Manali" and add those phrases to its H1/H2.

**H2. Experience pages are thin, templated and undated.** Solang (338), Rohtang (339), Manali-Jispa (367), Shinku La (385), Twin Lakes (400) and Ladakh Circuit (413) are all under 450 words with up to 32% boilerplate. **Fix:** add four blocks to each page (about 600 words):
1. An "at a glance" fact table (distance from Jispa and Manali, altitude, drive time, permit, season, price or "from ₹").
2. A "what we've seen" paragraph with a real guest story or guide note, the date and a named guide.
3. 5–8 visible FAQs with FAQPage schema.
4. Links to the matching journal guide and to the stay.

Also add `TouristTrip` or `Product` schema with an offer where you sell it.

**H3. 18 legacy journal posts are not indexable.** They sit in a `<script type="application/json" id="posts">` on `blog.html` and open as `#story-N` modals. Some have real value: "Himachal Pradesh Travel Guide" (2,250 words), "Dark Sky Index: stargazing in Jispa" (554), "Jispa After Dark" (551), "Old Manali digital nomad review" (449), "Spiti slow guide" (478), "Malana" (424). Six are 128–145-word stubs.
- **Fix:** promote the 5–6 good ones to standalone `blog-*.html` pages using the same template as the three new posts (expand, date, FAQ, schema).
- Delete the stubs, the crypto post and "Coming soon".
- Change the blog meta description, which promises "Spiti and Lahaul, digital nomad guides" that you can't currently crawl.

**H4. Internal linking runs one way.** `jispa.html` is linked sitewide, but `jispa.html` and `outdoors.html` link to **no** experience pages. Gompa, stargazing and the twin-lakes pages get 0–2 contextual inbound links. The homepage has no contextual links to any guide.
- **Fix:** add a hub-and-spoke pattern:
  - Each stay links to its 4–6 nearby experiences and 2–3 journal posts.
  - Each experience links to its stay and its journal guide.
  - Each journal post links to 2 experiences and 1 stay. The three new posts already do most of this.
  - Add a "From the journal" strip on the homepage.

**H5. No named people anywhere (Expertise and Experience).** Every page says "the YOLO team" or "Founder". **Fix:**
- Name the founder and 2–3 guides or managers on `about.html`, with photo, years in Lahaul/Manali and a short bio.
- Use real bylines on posts ("By [Name], who runs YOLO Outdoors in Jispa"), with `Person` schema linked from BlogPosting `author`.
- This is the cheapest E-E-A-T gain available.

### Medium

**M1. Duplicate pages.**
- `experience-ladakh` and `experience-ladakh-circuit` share Days 1–7. Merge them into one "Manali–Leh–Ladakh road trip from Jispa" page with a Tso Moriri add-on, and 301 the other.
- `homes-hub` vs `homes-manali`: one property, two pages. 301 the hub or noindex it.

**M2. `jispa.html` vs `outdoors.html` cannibalise each other** on "Jispa glamping/domes". Make `jispa.html` a pure destination guide, titled "Jispa, Lahaul: Altitude, How to Reach, Best Time & Things to Do" (the Kasol model). Leave "glamping/domes" to `outdoors.html`.

**M3. Stargazing (position 4.7) is one push from the top 3.**
- Add a visible FAQ ("best time to see the Milky Way in Himachal", "is Jispa a dark sky site", "new moon dates 2027").
- Add a 2027 new-moon calendar table, your own Milky Way photos with EXIF and dates, and a measured SQM reading (an SQM costs about ₹0 if a guest brings one; otherwise drop "Bortle 1–2" or say "estimated").
- Link the promoted "Dark Sky Index" post.

**M4. Testimonials are anonymous** (all ★★★★★, no names or dates) on the outdoors, social and homes pages. Quote real Google reviews with first name and month, and link each to the review. The `AggregateRating` for Homes (4.9 · 87) needs a stated source.

**M5. No visible "last updated" dates on stay, experience or location pages.** Also, all sitemap `lastmod` values are the same day (3 Dec), which looks auto-stamped. Show "Updated Month YYYY" on guides and keep `lastmod` truthful.

**M6. Overclaims and puffery** weaken trust and AI quotability. Examples: "the world's highest motorable pass" (Khardung La), "No other peak in the Himalayas…", "most cinematic 92 km you will ever drive", "Snow year-round". Replace them with measurable facts.

### Low

- **L1.** Emojis used as list icons on the gompa page. Replace with CSS icons.
- **L2.** About page stat "Experiences 13" vs hub title "12". Pick one.
- **L3.** Homepage H1 "Live your adventure". Change it to something descriptive, such as "Glass domes in Jispa and stays in Old Manali", and keep the slogan as the eyebrow.
- **L4.** Add `llms.txt` with a short factual summary: properties, altitudes, distances, seasons, prices, phone.
- **L5.** Location pages have about 8 images each with 3 missing alt text, and the journal posts have 6 of 8–9 missing alt (likely decorative). Check that content images carry descriptive alt with the place name.
- **L6.** `contact.html` has no addresses. Add the full address and map link for each property (local SEO, NAP consistency).

---

## 4. Content gap list (prioritised)

Scoring: **Traffic** is my estimate of the query family's demand in India, not GSC data. **Effort**: L = under 1 day, M = 1–2 days, H = photos or research needed. Every piece should use the Shinku La post template: at-a-glance table, first-hand notes, distance and time table, month table, visible FAQ, BlogPosting + FAQPage schema, named author, updated date.

| # | Working title | Target query (cluster) | Traffic | Effort | Why it fits YOLO | Link to |
|---|---|---|---|---|---|---|
| 1 | Atal Tunnel guide: timings, permit, distance, winter closures | atal tunnel / atal tunnel timing / atal tunnel permit / atal tunnel length | Very high | L | You drive it every day. Gateway to Jispa. Live closure updates from Lahaul are hard for competitors to copy. | experience-manali-jispa, outdoors, blog-manali-snow-guide |
| 2 | Manali to Leh road status 2027 + opening date | manali leh highway open / manali leh road status | Very high (seasonal) | L to start, then monthly updates | Jispa is on the highway. You hear from drivers daily. A recurring update page earns fresh links. | experience-ladakh, jispa, outdoors |
| 3 | Manali to Leh by road: distance, stops, where to stay night 1 | manali to leh distance / manali leh itinerary | Very high | M | Positions Jispa as the ideal acclimatisation night. | outdoors, experience-ladakh, experience-twin-lakes |
| 4 | Sissu travel guide: waterfall, lake, snow and the winter closure | sissu / sissu in winter / sissu manali distance | High | L | Already partly covered in the snow guide. 30 minutes from the domes. | blog-manali-snow-guide, experience-manali-jispa, outdoors |
| 5 | Manali itinerary: 3, 5 and 7 days (with a Lahaul extension) | manali itinerary 3 days / 5 days | Very high | M | Converts to multi-night stays across Social and Outdoors. | manali, social, homes-manali, experience-solang, outdoors |
| 6 | Glass domes and glamping near Manali: what a night in Lahaul is really like | glamping in manali / glass igloo manali / dome stay manali | High (commercial) | L | Directly commercial. Your product is the answer. Promote and expand the 2023 dome post. | outdoors, experience-stargazing |
| 7 | Jispa travel guide (rebuild `jispa.html`) | jispa / jispa altitude / places to visit in jispa | Medium | L | You are the local authority. Fixes M2 cannibalisation. Promote the "Jispa After Dark" post. | outdoors, experience-twin-lakes, experience-shinku-la, experience-gompa |
| 8 | Places to visit in Lahaul valley (Keylong, Kardang, Sissu, Trilokinath, Udaipur, Jispa) | lahaul valley places to visit / lahaul tourist places | High | M | No major hotel in Lahaul owns this. | jispa, outdoors, experience-manali-jispa |
| 9 | Manali to Chandratal via the Atal Tunnel and Kunzum La (+ Spiti loop) | manali to chandratal distance / chandratal road open | High | M | Same tunnel route. Ties to the Hampta extension and the Spiti post. | experience-hampta, outdoors, promoted Spiti post |
| 10 | Rohtang Pass permit 2027: how to apply, fees, Tuesday closure, Rohtang vs Atal Tunnel | rohtang pass permit / rohtang pass open | Very high (seasonal) | L | Rohtang page exists but is thin. A permit how-to wins snippets. | experience-rohtang, manali, blog-manali-snow-guide |
| 11 | Manali in January / December / February (3 month pages or one hub) | manali in january / manali weather in december | Very high | L each | Snow guide covers part of this. Month pages match the exact queries. | blog-manali-snow-guide, social, homes-manali, outdoors |
| 12 | Altitude sickness on the Manali–Leh / Shinku La route: an acclimatisation plan | AMS manali leh / acclimatization for ladakh by road | Medium | L | Your "never same-day to Shinku La" rule is strong first-hand E-E-A-T. Supports a 2-night Jispa stay. | outdoors, blog-manali-to-shinku-la, experience-ladakh |
| 13 | Deepak Tal and Suraj Tal: altitude, distance from Jispa, best time | suraj tal / deepak tal / suraj tal altitude | Medium | L | Fixes the twin-lakes altitude errors. 1 hour from the domes. | experience-twin-lakes, jispa |
| 14 | Baralacha La: height, road status, Manali/Jispa distance | baralacha la / baralacha la height | Medium | L | Next pass north of the domes. Pairs with #13. | experience-twin-lakes, experience-ladakh |
| 15 | Phugtal Monastery: how to reach from Manali via Shinku La (2027 road update) | phugtal monastery / how to reach phugtal | Medium | M | New road makes this a rising query. Jispa is the natural base. | experience-zanskar, blog-manali-to-shinku-la, experience-gompa |
| 16 | Manali to Zanskar / Padum by road via Shinku La | manali to zanskar / manali to padum distance | Medium, rising | L | Extends the existing Shinku La post (already 2.6k words). Very little competition. | experience-zanskar, blog-manali-to-shinku-la |
| 17 | Workation in Manali: Old Manali cafés with Wi-Fi, SIM coverage, monthly rates | workation in manali / digital nomad manali | Medium-high | L | Promote and update the 2023 nomad post. Social has a co-working room, Homes has weekly rates. | social, homes-manali |
| 18 | Old Manali guide: cafés, where to stay, what's changed in 2027 | old manali / old manali cafes | High | L | Promote the 2023 neighbourhood stub (currently 128 words). Social is 2 minutes from the market. | social, manali, homes-manali |
| 19 | Hampta Pass trek: difficulty, cost, itinerary, best month (full guide) | hampta pass trek | High (competitive) | M | Experience page exists but has 498 words. Win on first-hand Lahaul-side detail. | experience-hampta, social, manali |
| 20 | Kheerganga trek guide (+ Kasol itinerary) | kheerganga trek / kasol itinerary | High | M | `kasol.html` already ranks. Feeds topical authority. Promote the 2023 Kasol stub. | kasol, social (stay in Manali en route) |
| 21 | Malana village: rules, how to reach, what not to do | malana village | Medium-high | L | A 424-word legacy post already exists. Promote and expand. | kasol |
| 22 | Best places for stargazing in Himachal + Milky Way calendar 2027 | stargazing in himachal / milky way india best time | Medium | L | Builds on position 4.7. Promote the "Dark Sky Index" post. | experience-stargazing, outdoors |
| 23 | Delhi to Manali by bus, car and flight (fares, times, best overnight buses) | delhi to manali by road / delhi to manali bus | Very high (competitive) | M | Top-of-funnel. Ranking is harder, but it feeds the whole Manali cluster. | manali, social |
| 24 | Solang Valley in winter: skiing for beginners, prices, ropeway | solang valley skiing / solang valley in winter | High | L | Solang page is the thinnest (338 words). | experience-solang, blog-manali-snow-guide |
| 25 | Lahaul in winter: what is open, road, how cold Jispa gets | lahaul in winter / jispa in winter | Low-medium | L | Real winter-ops knowledge. Correct the domes' mid-Jan closure here. | outdoors, blog-manali-snow-guide |

### Suggested order (traffic vs effort)

- **Weeks 1–2, fix before you publish:** C1 (gompa), C2 (hidden FAQ schema), C3 (stale claims), C4 (facts table), H1 (Manali retitle and expansion).
- **Weeks 2–4, cheap high-volume posts:** #1 Atal Tunnel, #10 Rohtang permit, #4 Sissu, #11 Manali in January, #6 glamping near Manali, #2 Leh road status.
- **Month 2, Lahaul cluster for topical authority:** #7, #8, #13, #14, #12, #16, #15.
- **Month 3, Manali and Kasol cluster plus legacy promotions:** #5, #17, #18, #21, #20, #22, #24.
- **Later, competitive:** #3, #9, #19, #23, #25.
