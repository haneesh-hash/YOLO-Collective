# Visual audit: theyolocollective.com

Date: 6 Dec 2026. Live site, Playwright (Chromium headless shell 159) via a Node script.
Viewports: mobile 375x812 (isMobile, touch, DPR 2, iPhone UA), desktop 1440x900. I also took a 375x667 spot check, which is closer to the visible area in iPhone Safari with its toolbars.
Pages: index, outdoors, social, homes-manali, homes-hub, experience, experience-gompa, blog, blog-manali-snow-guide, contact.

Screenshots are in `docs/audit/screenshots/`. Each page has `<page>-<mobile|desktop>-fold.png`, `-full.png` (full page) and `-bottom.png` (footer with the tab bar). There are also `outdoors-mobile-reels.png`, `index-desktop-scroll-*.png` and `*-mobile-375x667-fold.png`. Note: in the full-page shots, the fixed header and tab bar sometimes appear halfway down the page. That is how Playwright captures full pages. It is not a bug on the site.

## Score: 76 / 100

| Area | Score | Notes |
|---|---|---|
| Above-the-fold clarity | 15/20 | Stay pages are excellent (what, where, price, rating, dates). The homepage on mobile hides the "what" line. On small phones the stay-page CTA falls below the fold. |
| Visual hierarchy and brand consistency | 16/20 | One design system on all 10 pages, and the type is strong. Some content-quality problems on the experience pages. |
| Mobile ergonomics (tap targets, tab bar) | 12/15 | The tab bar is well built and does not cover the footer. Footer links and filter chips are under 44px. Tab bar labels are 11px. |
| Layout stability and overflow | 10/15 | Instagram embeds briefly widen the page to 1046px (mobile) and 2594px (desktop). Homepage desktop CLS is 0.073. |
| Images and fonts | 12/15 | No images broken for good (one failed request, see L6). Self-hosted woff2 with swap, but nothing is preloaded. Some photos are reused or look upscaled. |
| Trust signals | 11/15 | Google ratings show on Outdoors and Social. The homepage has no rating, review or phone number. The Homes rating has no source. |

What works well: all pages share the same header, footer, hero and booking form. The stay heroes put altitude, a "From ₹" price, the season and the Google rating in a 2x2 fact grid right above the date picker. No real horizontal scroll was found anywhere after load. The tab bar has `env(safe-area-inset-bottom)` padding, and the 66px body padding stops it from covering the last footer row on any page (checked on every `-bottom.png`). It hides when the keyboard opens. Text contrast is fine: the secondary grey is white at 55% opacity on #000, about 6.4:1.

---

## Critical

None found. Booking works and every page renders.

## High

**H1. Instagram reel embeds widen the page for about 2–3 s (outdoors.html, both viewports; social and homes pages if they embed reels too)**
- Seen: I polled `scrollWidth` after scrolling to the "Seen on Instagram" rail. On mobile, `innerWidth` went 375 → 1046 → 1372 → 375. On desktop, `scrollWidth` went 1440 → 2236 → 2594 → 1440. Instagram's `embed.js` first inserts each iframe at full viewport width (375 or 1440 wide, 2px tall), outside the rail's scroll box. On a phone, that widens the layout viewport, so the page can zoom out or let you pan sideways. The first full-page capture came out 2092px wide because of this. When the embeds do render, each card is a mostly empty white 308x591 box with the avatar overlapping the "View profile" button (`outdoors-mobile-reels.png`). That bright white block clashes with the dark design.
- Fix: in `tools/v2/gen.py` CSS, add `.reel{position:relative;overflow:hidden;contain:layout paint;width:min(326px,80vw)}` and `.reel iframe{max-width:100%!important;min-width:0!important}`. Better still, replace the live embeds with a poster image plus a play icon that links to the reel. That is lighter and on-brand, and it removes about 1 MB of Instagram JS.

**H2. On real phones the stay-page "See rooms and prices" button is under the tab bar or below the fold (outdoors, social; homes-manali is borderline)**
- Seen: at 375x812 the Outdoors CTA starts at y=726 and the tab bar at y=746, so only a 20px blue strip shows (`outdoors-mobile-fold.png`). At 375x667 (Safari with toolbars) the CTA is at y=726–784 on Outdoors and 696–754 on Social, and the tab bar starts at y=601. The CTA is completely hidden. The homepage already handles this: it hides `.hero .sub` when `max-height:899px`, and the CTA sits at 555–613.
- Fix: on stay pages at `max-width:999px`, make the fact grid compact. Use one row of three cells (From / Rating / Season), drop "Altitude" or move it into the eyebrow, and shorten "₹10,000 a night" to "₹10,000/night" so it doesn't wrap to two lines. Alternatively, apply the homepage's `max-height` rule and hide `.ph .sub`. The goal is a CTA bottom at or below about 590px on a 667px-tall screen.

**H3. The homepage has no trust signals (index.html)**
- Seen: the homepage has no star rating, review count, review quote or Google link (`grep` for "review" and "★" in index.html finds nothing; the ratings were removed from the booking bar in ad5ea84). The homepage footer also differs from the other 9 pages. It has only Stays/Explore/Company and is missing the "Talk to us" column (phone, email) and the "Reviews on Google" column (`index-mobile-bottom.png` vs `blog-mobile-bottom.png`).
- Fix: put one quiet line under the booking bar, for example "Google: Outdoors 4.1 (270) · Social 4.3 (367)", linking to the Maps CIDs. Copy the standard footer into index.html, either through the generator or by hand, since index is hand-copied.

## Medium

**M1. The mobile homepage hero doesn't say what you're booking (index.html, mobile)**
- Seen: at mobile heights `.hero .sub` ("Heated glass domes on the river in Jispa, a social house in Old Manali…") is hidden. The fold shows only "Boutique stays in Himachal Pradesh" / "Live your adventure" / the winter code / the booking form. The price line "Domes from ₹10,000 a night" sits under the tab bar. Desktop is clear: sub-line, a "Riverside domes from ₹10,000" callout and the price under the form.
- Fix: keep a one-line sub on mobile, for example "Glass domes in Jispa · Social stay in Old Manali", and move "from ₹10,000" into the "Where" field's helper text so it's always visible.

**M2. Experience pages have broken list formatting and stray emoji (experience-gompa.html, also experience-rafting.html)**
- Seen: bullets read as one run-on sentence, for example "Standalone Spire Unlike ridge mountains, Gumbok Rangan rises…", with no bold title or separator. Grey emoji glyphs end each item (🏛 🌏 👀 📷 🚀 ◼; 10 on gompa, 1+ on rafting: 🏔 ⛳ ❄). This clashes with the clean editorial style on all other pages (see `experience-gompa-mobile-full.png`).
- Fix: in the generator's data, split each item into `<b>Title</b> text`, as the snow guide does, and remove the emoji.

**M3. Gumbok Rangan altitude is inconsistent, and photos are reused (experience.html vs experience-gompa.html)**
- Seen: the card on experience.html says "~4,000m", but the detail page hero says "Peak Altitude ~5,000m". The Gumbok Rangan photo is the hero for both the experience hub and the Gumbok page, so the two heroes look identical. Shinku La and Rohtang cards share the same snowy-ridge photo. The Gumbok hero also looks upscaled and soft on desktop (`experience-gompa-desktop-fold.png`).
- Fix: pick one altitude figure, give the hub its own hero (for example the Ladakh camels or the dome at dusk), and use a higher-resolution Gumbok source or stop it at 1200w.

**M4. Experience and blog pages have no CTA above the fold (experience, experience-gompa, blog, blog-manali-snow-guide)**
- Seen: on both viewports the fold has only the H1 and a fact grid. The only CTA is the header "Book a stay" (desktop) or the tab bar (mobile). The snow guide is the timely December traffic page and has no stay link until the callout deep in the article.
- Fix: put a slim inline CTA under the fact grid. For gompa: "Stay at YOLO Outdoors, from ₹10,000 · Plan on WhatsApp". For the snow guide: "See snow from a heated dome in Jispa →", linking to outdoors.html#book.

**M5. The tab bar changes between pages (sitewide, mobile)**
- Seen: on stay, home, blog and contact pages the middle tab is "Book" and the last is "Chat". On experience pages it becomes "Plan" (WhatsApp) and "Call". "Book" goes to `index.html#book` on blog/contact but to `homes-manali.html#book` on homes-hub, which ends in WhatsApp, not Stayflexi. On index, "Home" (active) and the blue "Book" pill both look selected.
- Fix: keep the five slots fixed (Home, Stays, Book, Explore, Chat) and only change where Book goes. Give the Book pill a distinct "primary" style that doesn't look like an active tab, for example an outline, or keep the fill but never also highlight another tab.

**M6. Homepage desktop layout shift (CLS 0.073)**
- Seen: at about 650 ms, `DIV.copy` in the hero moves from y=427 to y=274 (153px) after first paint. Mobile CLS is 0.0003.
- Fix: give `.hero .copy` its final position in CSS before JS runs. Don't toggle between `position:absolute; bottom:0` and `position:relative; margin-top:-150px` after load. Or reserve the offer strip and price line height up front.

**M7. Homes Manali rating has no source, and the "Best" season is off-season now (homes-manali.html, homes-hub.html)**
- Seen: "★ 4.9 · 87 reviews" has no platform, while Outdoors and Social say "Google reviews". The footer's "Reviews on Google" lists only Outdoors and Social. The fact cell says "Best: Mar–Jun, Sep–Nov", which tells a December visitor it's the wrong time.
- Fix: label the source ("Airbnb", "Google" or wherever it comes from) and link it. Change the cell to "Open: All year · warm rooms" or "Winter: heated rooms", since homes-manali sells heating in its FAQ.

**M8. The snow-guide comparison table gets cut off on mobile (blog-manali-snow-guide.html)**
- Seen: the table is 540px wide in a 335px column. The third column ("Snow in Sethan…") is cut mid-word, with nothing to show it scrolls sideways.
- Fix: on mobile, show each month as a stacked card. Or keep the scroll wrapper, add a right-edge fade and a "Swipe →" hint, and pin the first column.

## Low

- **L1. Tap targets under 44px (sitewide, mobile).** Footer links are 34px tall, filter chips on blog and experience are 42px, homepage "Check dates" text links are 81x36, and the header logo link is 61x32. Fix: `footer .cols a{padding:7px 0;min-height:44px;display:flex;align-items:center}`, chips `min-height:44px`, and logo link padding to 44px.
- **L2. Tab bar labels are 11px at 60% white (sitewide, mobile).** Readable, but under the 12px minimum. Fix: 12px, and 72% opacity for inactive tabs.
- **L3. Big empty gaps after heroes (blog, snow guide, contact, homes-hub, experience; mobile).** About 100–120px of plain black between the hero fade and the first content (`blog-mobile-fold.png` shows the filter chips pushed to y≈580). Fix: reduce the bottom padding of `.ph` heroes that have no booking form.
- **L4. Inconsistent Instagram handle (contact.html vs footer).** Contact shows "@the.yolo.collective" (instagram.com/the.yolo.collective). The footer links instagram.com/theyolocollective. One of them is probably wrong. Fix: use the same handle everywhere.
- **L5. Fonts are not preloaded (sitewide).** Outfit 300/600 and Inter 400/500 are self-hosted woff2 with `font-display:swap`, but there's no `<link rel=preload>`, so the 106px H1 can visibly swap from system-ui on slow 4G. Fix: preload `outfit-600-latin.woff2` and `outfit-300-latin.woff2`. Outfit 800 is declared but never used, so remove the `@font-face`.
- **L6. One image request failed once.** On homes-manali desktop, `homes_chairs.webp` failed with ERR_CONNECTION_CLOSED, and the "Private Room with Rooftop" card showed alt text over an empty box. It loaded on 3 retries, and curl returns 200 (223 KB), so this looks like Hostinger dropping parallel connections. Fix: give room-card `.im` a dark background and `aspect-ratio` so a failed image looks intentional, and keep image counts per page down.
- **L7. Old or off-brand blog posts get prominent cards (blog.html).** "We've Accepted Cryptocurrency Since 2020" (Jan 2024), a "Kasol Diaries" filter while Kasol is off the site, and reused photos (the Gumbok photo on "Travel Smarter: Technology…", the Hampta wildflowers on "Exploring Malana"). Fix: hide the Kasol and crypto categories and give each post a matching photo.
- **L8. Outdoors facts don't match each other (outdoors.html).** The schema `checkinTime` is 14:00, but the FAQ says "Check in from 12:00 noon". The footer coordinates are 32.64° N, 77.18° E, but the schema geo is 32.53, 77.16. Not visual, but users and Google both see them.
- **L9. The cottage card has no price (outdoors and the homepage dome carousel).** "Friends & Family Cottage" shows "Heated · river side" where the other cards show "From ₹…". Its "Check dates" link also sits at a different height. Fix: add a "From" price, or "Price on request" in the same `.rp` style.
- **L10. Body links in the snow guide use browser-default blue underline** ("Jispa", table-of-contents links), unlike the site's `.tl` link style. Fix: style `article a` to match.

## Per-page fold summary (mobile 375x812)

| Page | What/where | Price | Rating | CTA visible |
|---|---|---|---|---|
| index | Eyebrow only; sub hidden | Under tab bar | none | Yes, bottom cut by tab bar |
| outdoors | Yes | ₹10,000 | 4.1 · 270 Google | 20px strip only |
| social | Yes | ₹799 | 4.3 · 367 Google | Yes (bottom 754) |
| homes-manali | Yes | ₹3,500 | 4.9 · 87 (no source) | Yes, "Ask on WhatsApp" |
| homes-hub | Yes | none | none | Yes, Explore / Ask |
| experience | Yes | none | none | No |
| experience-gompa | Yes | none | none | No |
| blog | n/a | n/a | n/a | No |
| snow guide | Yes | n/a | n/a | No |
| contact | Yes | n/a | n/a | WhatsApp / Call |
