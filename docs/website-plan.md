# Website plan: theyolocollective.com (from the 6 Dec 2026 audit)

Goal: double real traffic (engaged sessions, India users, Google clicks) on zero budget, and make the site the best source on Jispa, Lahaul and the Manali–Leh road.
Detailed reports: [docs/audit/](audit/) (technical, content, schema, performance, visual, plus screenshots). Analytics history: [docs/analytics/](analytics/README.md).

## Health score: 68 / 100

| Area | Weight | Score | Source |
|---|---|---|---|
| Technical SEO | 25% | 78 | audit/technical.md |
| Content quality | 25% | 58 | audit/content.md |
| On-page (titles, headings, links) | 20% | 70 | technical + content |
| Structured data | 10% | 50 | audit/schema.md |
| Speed (lab, mobile) | 10% | 85 | audit/performance.md |
| Images | 5% | 65 | performance |
| AI search readiness | 5% | 55 | content |

Visual / mobile UX scored 76 separately (audit/visual.md).

**What already works:** every page loads, nothing is broken, Google can crawl everything, booking and WhatsApp flows work (tested 6 Dec), all tracking fires, pages are fast in lab tests (mobile 85–100), and the three new journal posts are the right template to copy.

**What holds it back:** facts that disagree between pages, Google data that describes things that are not on the page (or no longer exist), 18 journal articles that have no page of their own, thin experience pages, and a homepage with no trust signals.

## Phase 1: fix accuracy and trust (week of 7 Dec)
Small, safe fixes; each one is a scheduled "improvement" run or can be done in one sitting.

| ID | Fix | Why |
|---|---|---|
| F1 ☑ part 1 (9 Dec) | **One facts sheet** (`tools/v2/facts.py`): heights, distances, times, seasons, check-in time, Instagram handles, map points. Every page reads from it | Gumbok Rangan is ~4,000, ~5,000 and 5,520 m on different pages; Suraj Tal is listed higher than Baralacha La; Jispa is "140 km" from Manali in one place and 92 in another. **Part 1 done 9 Dec:** `tools/v2/facts.py` exists and gen.py reads it; Suraj Tal, Jispa distance and Keylong distance fixed. **Remaining:** make the other pages read the sheet instead of typed numbers (92 km, 3,200 m, phone, handles on posts and road page) (Deepak Tal and Suraj Tal heights settled 10 Dec). **27 Dec:** remaining wrong figures corrected (Shinku La 5,091 m, Baralacha La 4,890 m, Manali to Jispa 92 km); pages still hold some typed numbers, but these figures now agree |
| F2 ☑ (16 Dec) | **Gumbok Rangan page**: correct itinerary (via Darcha and Shinku La, real drive times), a 50-word answer at the top, author and "updated" date, links from jispa, outdoors and the homepage | Biggest search page (6,468 impressions, position 11.5) |
| F3 ☑ (23 Dec) | **Remove hidden FAQ data** on jispa, manali and kasol, or show those FAQs on the page | Google's rules: data must match what visitors see; some answers are wrong |
| F4 ☑ (27 Dec) | **Remove leftover Kasol stay data** (kasol.html lodging markup, About text, old journal "crypto accepted at Kasol" post) | Kasol Homes is off the site |
| F5 ☑ (label added after the 6 Dec answer; checked 27 Dec) | **Homes Manali rating 4.9 · 87**: name the source or remove it | No source; Google listings only exist for Outdoors and Social |
| F6 ☑ (27 Dec) | **Outdoors map point** (32.53 → about 32.645 N) and one entity per property in the structured data | Duplicate and contradictory business data confuses Google |
| F7 ☑ (27 Dec, links only: no rating figure until the owner settles it) | **Homepage trust**: a "4.1 ★ on Google · 270 reviews" line below the hero (not in the booking bar), the full footer with phone, email and Google reviews | Visual audit: the homepage has no proof at all |
| F8 ☑ (reels are tap to play; clipping not tested with the live Instagram embed, 27 Dec) | **Outdoors reels**: clip them so they cannot widen the page on phones while loading | Page jumps to 1,372 px wide for 2–3 s |
| F9 ☑ (27 Dec) | **Booking button visible on phones** on Outdoors and Social (shrink the fact grid) | Button sits under the tab bar on a 375×812 screen |
| F10 ☑ (27 Dec) | Small bugs: Ladakh circuit WhatsApp text cut off by "&", "12 adventures" → 13, emoji and run-on bullets on experience pages, Instagram handle mismatch on contact.html, check-in time 12:00 vs 14:00 | Polish |

## Phase 2: speed and structure (weeks of 14 and 21 Dec)

| ID | Fix | Why |
|---|---|---|
| S1 ☑ | Fonts: one `@font-face` per family | ~112 KB downloaded twice on every page |
| S2 ☑ (27 Dec) | Image sizes: correct `sizes` in `img()`, srcsets on the homepage carousel, lazy thumbnails in the stays sheet | ~2.4 MB extra on blog.html desktop |
| S3 ☑ (27 Dec) | Homepage layout shift (0.078 on desktop) | Close to Google's 0.1 limit |
| S4 ☑ | Load GA4 after the page is idle; Instagram reels click-to-load | Fewer long tasks on phones |
| S5 ☑ (27 Dec) | Logo and nav link to `/` and 301 `/index.html` to `/` | Splits signals between two homepage URLs |
| S6 ☑ (27 Dec) | Breadcrumb and trip markup on all 13 experience pages; one Organization entity linked by `@id` | 11 of 13 have none |
| S7 ☑ (27 Dec) | Auto-generate `sitemap.xml` from the generator with real dates; add `llms.txt` | Hand-kept sitemap with identical dates |
| S8 ☑ (27 Dec: videos, logo_v*.svg, properties.json) | Delete public leftovers: old hero videos (14–15 MB each), logo_v*.svg, old data/*.json, config.js | Clutter and wasted bandwidth |

## Phase 3: content (from mid-December, two posts a week)

Rules for every post: at-a-glance table, first-hand detail from the team (a photo or line from you each week), visible FAQ, "updated" date, author, facts from F1, links to the matching stay and experience pages.

**First, give the 18 old journal articles their own pages** (they only exist inside blog.html now). Keep the best 6 (Himachal guide, dark-sky, Jispa After Dark, digital nomad, Spiti, Malana), delete the stubs and the crypto and "coming soon" posts.

Then new posts in this order (target search in brackets):

| Week | Posts |
|---|---|
| 1 | ~~Atal Tunnel guide (atal tunnel timing/permit)~~ done 14 Dec · ~~Manali in January (manali in january)~~ done 10 Dec |

Note (6 Dec 2026): atal-tunnel-road-status.html is live with road status, live weather and an FAQ on permit, distance and winter. The week 1 Atal Tunnel guide must link to it and cover what it does not (history, timings, what to see at each portal), not repeat it.
| 2 | ~~Lungnak Valley (lungnak valley), moved up on GSC demand~~ done 17 Dec · ~~Rohtang Pass permit 2027 (rohtang pass permit)~~ done 21 Dec · ~~Sissu travel guide (sissu)~~ done 24 Dec |
| 3 | ~~Glass domes and glamping near Manali~~ done 27 Dec · ~~Manali–Leh road status 2027~~ done 28 Dec (**update monthly**, next end of January; weekly from March) |
| 4 | Rebuild the Manali guide (now position 22, 0 clicks): retitle as a travel guide, 1,500+ words · Rebuild jispa.html as the Jispa travel guide |
| 5–8 | Lahaul cluster: places to visit in Lahaul · Suraj Tal and Deepak Tal · Baralacha La · altitude sickness on the Leh road · Manali to Zanskar via Shinku La · Phugtal |
| 9–12 | Manali itinerary 3/5/7 days · workation in Manali · Old Manali guide · Malana · Kheerganga · Himachal stargazing calendar · Solang in winter |
| Later | Manali to Leh by road · Manali to Chandratal · Hampta Pass full guide · Delhi to Manali · Lahaul in winter |

Full list with target searches and which page each links to: audit/content.md section 4.

Also, on each experience page with under 600 words: add an FAQ, practical facts (distance, time, altitude, season, cost) and a date; merge the two near-duplicate Ladakh pages.

## Weekly routine (scheduled runs on this Mac)

| Day | Run | Ends with |
|---|---|---|
| Monday | Journal post: next topic from Phase 3 | Built and checked; waits for your "push live" |
| Wednesday | Improvement: next open item from Phase 1, then Phase 2 | Waits for your "push live" |
| Thursday | Second journal post | Waits for your "push live" |
| Friday | Analytics: new snapshot in docs/analytics/, KPI table updated, what moved and why, next week's topics | Report only, nothing goes live |

Each run logs what it did in docs/growth-log.md and ticks the item here.

## Owner answers (6 Dec 2026), now applied
- Gumbok Rangan: use the actual height, 5,520 m (18,110 ft; Wikipedia). Base about 4,500 m.
- Homes Manali 4.9 · 87 reviews: from Google and Booking.com; label it that way.
- Outdoors check-in: 1:00 PM. Check-out 11:00 AM.
- Journal byline: "By The YOLO Collective team, Jispa and Manali".
- Main Instagram: @the.yolo.collective (outdoors account: @yolo.outdoors).

## Still open
1. Account steps only you can do: tracking links in the Instagram bio and Google listings (steps sent on 4 Dec), Google profile for Homes Manali, fix the phone number on the Social listing.

## Targets and checkpoints
Baseline (28 days to 3 Dec): 260 engaged sessions, 283 India users, 288 key events, 311 Google clicks in 3 months.
Target: double each. Checkpoints: 18 Dec (first look at Gumbok Rangan clicks), 1 Jan, then monthly in docs/analytics/.
