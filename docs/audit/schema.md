# Structured data (JSON-LD) audit: theyolocollective.com

- Audited: 2026-12-06, live site, all 31 URLs in https://theyolocollective.com/sitemap.xml (all returned HTTP 200)
- Method: `curl` each URL, extract every `<script type="application/ld+json">`, parse with Python `json`, compare against schema.org, Google Search structured-data policies and the page's visible text
- Where the markup comes from in the repo: the old `<head>` of each page in `tools/v2/src/main-pages/*.html` (copied by `oldhead()` in `tools/v2/gen.py`). `gen.py` then patches it with `LD_PATCH` (sameAs, alternateName, aggregateRating), `HEADFIX` and `EXTRA_LD`. Experience FAQs come from `tools/v2/p_6expdetail.py`. Journal posts come from `tools/v2/p_95posts.py`. Fix everything in the generator; don't hand-edit the built HTML.

## Score: 50 / 100

| Area | Weight | Score | Why |
|---|---|---|---|
| Syntax and format | 15 | 15 | All 27 blocks parse. All use `https://schema.org`, absolute URLs, ISO 8601 dates and no placeholder text. No Microdata or RDFa. |
| Coverage | 20 | 8 | Only 14 of 31 pages have markup. 11 of the 13 experience detail pages, plus about, contact, blog, careers, franchise and menu, have none. |
| Accuracy against visible content | 20 | 6 | One lodging (Kasol) has been taken off the site but is still marked up. One rating (4.9 from 87) has no known source. Three FAQ blocks aren't shown on their pages and contain wrong facts. One geo point is wrong. |
| Entity consistency and duplicates | 15 | 6 | Social, Homes Manali and Outdoors each appear as 2 to 3 separate entities with different names, prices and images. Nothing is linked with `@id`. Two different Instagram handles are used. |
| Rich-result eligibility and policy | 20 | 10 | Breadcrumbs and BlogPosting are eligible. The AggregateRatings go against Google's review policy. The FAQ markup can't produce FAQ rich results. The WebSite `name` is not a clean site name. |
| Property completeness | 10 | 5 | No street address or postal code. `priceRange` uses `$` symbols for INR stays. The logo is an SVG. Some properties are invalid for their type. |

## 1. Detection results

| # | Page | Blocks | Types found |
|---|---|---|---|
| 1 | `/` | 1 | `@graph`: Organization, WebSite, BreadcrumbList (1 item), LodgingBusiness "The YOLO Collective" |
| 2 | about.html | 0 | none |
| 3 | manali.html | 2 | [LodgingBusiness "The YOLO Collective Manali", BreadcrumbList], FAQPage (5 Q) |
| 4 | kasol.html | 2 | [LodgingBusiness "The YOLO Collective Kasol", BreadcrumbList], FAQPage (5 Q) |
| 5 | jispa.html | 2 | [LodgingBusiness "YOLO Outdoors Jispa", BreadcrumbList], FAQPage (5 Q) |
| 6 | jispamenu.html | 0 | none |
| 7 | social.html | 2 | LodgingBusiness "YOLO Social Old Manali" (+AggregateRating 4.3/367), Hostel "YOLO Social" |
| 8 | homes-manali.html | 2 | LodgingBusiness "YOLO Homes Manali" (+AggregateRating 4.9/87), LodgingBusiness "YOLO Homes Manali" (second copy) |
| 9 | homes-hub.html | 1 | WebPage (with invalid `organization` property) |
| 10 | outdoors.html | 2 | LodgingBusiness "YOLO Outdoors Jispa" (+AggregateRating 4.1/270), Campground "YOLO Outdoors Jispa" |
| 11 | experience.html | 1 | TouristAttraction (name and provider only) |
| 12 | experience-gompa.html | 2 | TouristAttraction, FAQPage (8 Q) |
| 13 | experience-stargazing.html | 1 | TouristAttraction |
| 14-24 | experience-bhrigu, -hampta, -ladakh, -ladakh-circuit, -manali-jispa, -rafting, -rohtang, -shinku-la, -solang, -twin-lakes, -zanskar | 0 | none |
| 25 | blog.html | 0 | none |
| 26 | contact.html | 0 | none |
| 27 | franchise.html | 0 | none |
| 28 | work-with-us.html | 0 | none (the page lists 6 open roles) |
| 29-31 | blog-manali-to-shinku-la, blog-manali-snow-guide, blog-offbeat-places-near-manali | 3 each | BlogPosting, FAQPage (10/7/5 Q), BreadcrumbList (3 levels) |

Totals: 27 blocks on 14 pages. 0 parse errors. All 12 image/logo URLs used in the schema return 200.

## 2. Validation per block

| Page / block | Result | Notes |
|---|---|---|
| `/` Organization | Pass, with warnings | Uses SVG logo. `sameAs` has only `instagram.com/theyolocollective`. No `@id` links to the properties, and no email or foundingDate. |
| `/` WebSite | Warning | `name` is "The YOLO Collective \| Curated Stays and Experiences". Google's site-name feature wants the bare brand name. |
| `/` BreadcrumbList | Pass, but pointless | A single "Home" item gives no benefit. |
| `/` LodgingBusiness | **Fail (content)** | The umbrella brand isn't a single lodging. The description still promises "riverside retreats in Kasol". |
| manali LodgingBusiness | **Fail (content)** | No business called "The YOLO Collective Manali" exists. This is a destination guide page. |
| manali / kasol / jispa FAQPage | **Fail (policy)** | Not one of the 15 questions or answers appears on the page (checked against the visible text). |
| kasol LodgingBusiness | **Fail (Critical)** | Marks up a stay that was taken off the site on 4 Dec 2026. |
| jispa LodgingBusiness | Fail (duplicate) | Second "YOLO Outdoors Jispa" entity, with url jispa.html instead of outdoors.html. |
| social LodgingBusiness + Hostel | Fail (duplicate) | Two entities for one hostel. They disagree on name ("YOLO Social Old Manali" vs "YOLO Social"), `priceRange` ("$" vs "$$") and image. |
| homes-manali LodgingBusiness x2 | Fail (duplicate + rating) | Two copies of the same business with different descriptions and images. The 4.9 (87) rating has no known source. |
| homes-hub WebPage | Warning | `organization` isn't a schema.org property. Use `publisher` or `about`. |
| outdoors LodgingBusiness + Campground | Fail (duplicate + geo) | Two entities. The Campground geo (32.53, 77.16) is about 12 km off. The site footer says 32.64° N, 77.18° E. |
| experience TouristAttraction | Warning | Wrong type for a listing page. `provider` isn't valid on Place types. No url, image or description. |
| gompa TouristAttraction | Warning | `provider` isn't valid on TouristAttraction. Lat/long are strings (accepted, but numbers are preferred). |
| gompa FAQPage | Pass (syntax, matches visible text) | Not eligible for FAQ rich results (see H-4). |
| stargazing TouristAttraction | Warning | Same `provider` issue. The visible season (May to November) doesn't match the Outdoors season (March to mid-January). |
| 3 x BlogPosting | Pass, with warnings | Eligible as Article. The author is an Organization; Google prefers a Person. Dates have no time or timezone. There's only one image. The publisher logo (icon-180.png) differs from the Organization logo (logo.svg). No `@id` link to the Organization. |
| 3 x journal FAQPage | Pass (syntax, matches visible text) | Not eligible for FAQ rich results. |
| 3 x journal BreadcrumbList | Pass | Matches the visible "Home / Journal / ..." trail. |

## 3. Findings

### Critical

**C-1. kasol.html marks up a closed, de-listed stay.** The page has LodgingBusiness "The YOLO Collective Kasol" ("Riverside retreat in Kasol... fast WiFi, farm-to-table food"). Its FAQ also says "YOLO Homes provides private rooms..." in Kasol. YOLO Homes Kasol was removed on 4 Dec 2026, and the visible page is now a plain destination guide. This is markup for a business guests can't book. It goes against Google's rule that markup must describe the page's visible main content, and it could feed a wrong local or knowledge entity.
Fix: in `tools/v2/src/main-pages/kasol.html`, delete the LodgingBusiness and the FAQPage. Keep a BreadcrumbList. Optionally add `WebPage` + `about: TouristDestination` (example E-9).

**C-2. homes-manali.html: AggregateRating 4.9 / 87 has no verifiable source.** It came from the old page head (`tools/v2/src/main-pages/homes-manali.html` line ~998). The same figure is hard-coded on screen in `p_3homesjispa.py` and `p_2social.py` (homes-hub card). `gen.py` notes that "Neither YOLO Homes had a listing" on Google Maps on 2026-12-04, so the reviews aren't on Google. Marking up a rating you can't trace to real collected reviews is the clearest case of misleading review markup, and it carries the highest risk of a manual action.
Fix: remove `aggregateRating` from both homes-manali blocks now. Also remove the visible "★ 4.9 · 87 reviews" text until you can name the source (for example Booking.com or Airbnb) and show it on the page.

### High

**H-1. AggregateRating on Outdoors (4.1/270) and Social (4.3/367) won't produce review stars and goes against review-snippet policy.** The figures are accurate and visible ("★ 4.1 · 270 Google reviews"). But Google (a) doesn't show star snippets for LocalBusiness or Organization markup about the site owner's own business (the self-serving reviews rule, Sept 2019), and (b) forbids aggregating ratings collected on other sites such as Google Maps. The markup can't win stars and is technically non-compliant. The risk is low because the figures are true and visible, but there's no benefit.
Fix: remove `**_agg(...)` from `LD_PATCH` in `tools/v2/gen.py` (lines ~200-206), and remove `aggregateRating` from the old heads. Keep the visible text and the `sameAs` / `hasMap` links to the Google listings, which are what actually tie the pages to the Google profiles.

**H-2. Three FAQPage blocks mark up content that isn't on the page (manali, kasol, jispa).** None of the 15 questions appears in the visible text. They are left over from the pre-v2 pages. Google treats markup of hidden content as spammy structured data. Some of the answers are also wrong now:
- jispa: "approximately **140 km** from Manali". The visible page and the journal say **92 km**.
- jispa: "accessible year-round... Winter (November–March)... heated domes at YOLO Outdoors keeping you comfortable". The domes are **closed mid-January to end of February**.
- kasol: "YOLO Homes provides private rooms..." in Kasol. That stay is off the site (C-1).

Fix: delete all three FAQPage blocks from the old heads. If you want an FAQ on these guides, put the questions and answers on the page first, then mark up exactly that text.

**H-3. The same property is marked up as several different entities.** Google can't tell which is canonical:
- YOLO Social: LodgingBusiness "YOLO Social Old Manali" ($, IMG_3221) and Hostel "YOLO Social" ($$, manalisocialhero.JPG)
- YOLO Outdoors: LodgingBusiness + Campground on outdoors.html, plus a third LodgingBusiness on jispa.html with `url` jispa.html
- YOLO Homes Manali: two LodgingBusiness blocks on homes-manali.html
- "The YOLO Collective" LodgingBusiness on `/` and "The YOLO Collective Manali" on manali.html are entities that don't exist

Fix: give each real stay one node with a stable `@id` (`https://theyolocollective.com/outdoors.html#lodging`, and so on) on its own page: Hostel for Social, Campground for Outdoors (Campground is already a LodgingBusiness subtype), LodgingBusiness for Homes. On destination guides (manali, jispa, kasol) and the homepage, refer to the stays by `@id` instead of redeclaring them. Examples E-1 to E-4.

**H-4. 17 of 31 sitemap pages have no structured data, including 11 of the 13 experience detail pages.** Each experience page shows a "Home / Experiences / ..." trail but has no BreadcrumbList, which is the main rich result still open to them. Also missing: about, contact, blog, work-with-us, franchise, jispamenu. Fix: E-5 to E-8 and E-10 to E-12.

**H-5. Wrong geo on YOLO Outdoors (Campground).** `32.53, 77.16` is roughly 12 km from Jispa. The site footer, `jispa.html` copy and experience-stargazing (32.645, 77.157) all put it at about 32.64, 77.18. Fix: use the exact pin from the Google Business Profile (cid 3920631386342378305) and use the same value everywhere.

### Medium

**M-1. Two Instagram handles.** Every footer and the Organization `sameAs` use `instagram.com/theyolocollective`. contact.html shows **@the.yolo.collective** (`instagram.com/the.yolo.collective`). Both URLs returned HTTP 200, but Instagram returns 200 for logged-out requests anyway, so this doesn't prove both accounts are real. Pick the real brand account, use it everywhere, and list only verified profiles in `sameAs`. `@yolo.outdoors` is correctly on the Outdoors entity.

**M-2. The WebSite `name` isn't a clean site name.** "The YOLO Collective | Curated Stays and Experiences" weakens Google's site-name signal. Use `"name": "The YOLO Collective"` plus `alternateName`, and make the WebSite `url` the canonical homepage with a trailing slash (`https://theyolocollective.com/`), matching `<link rel=canonical>`.

**M-3. The Organization is thin and isn't linked to the stays.** It has no `@id` references from other pages, no `email`, `foundingDate` (2017 is on the about page), `subOrganization`, `address` or `description`. Its logo is `logo.svg`. Google accepts most image formats, but a raster PNG or JPG of at least 112x112 px is safest. Every `parentOrganization` on the site is an inline copy with no `@id`. Fix: E-1.

**M-4. `priceRange` doesn't match visible prices.** The schema uses "$", "$$" and "$$$". The pages show "From ₹799" (Social, but the Hostel block says "$$"), "From ₹3,500" (Homes) and "From ₹10,000" (Outdoors). Use the visible INR wording, for example `"priceRange": "From ₹799 per night"` (under 100 characters).

**M-5. Addresses are incomplete.** Every PostalAddress has only locality, region and country. LocalBusiness markup should give as much of the address as possible: `streetAddress` and `postalCode`. Copy them exactly from each Google Business Profile so the NAP (name, address, phone) matches. Homes Manali has no GBP listing, so use the address you'd give guests. Create a Google Business Profile for Homes Manali too. That would give a real, policy-safe source of reviews for it.

**M-6. Homes Manali geo contradicts the copy.** `32.2396, 77.1887` is in Manali town near Mall Road. The page says "apple orchards above Old Manali". Correct it, or remove `geo` until verified. Social's `32.2729, 77.1892` is also about 1.5 km north of the Old Manali market, while the copy says "2 minutes from the market". Check it against the GBP pin.

**M-7. Invalid properties.** `provider` on TouristAttraction (experience, gompa, stargazing) isn't defined for Place types. `organization` on WebPage (homes-hub) doesn't exist. Validators flag these. Fix: E-5 (TouristTrip supports `provider`) and E-10.

**M-8. Careers page: 6 roles with no JobPosting markup.** Google for Jobs works in India and is free traffic. Google requires each JobPosting to be on a page for **one** job, not a listing page. Today all 6 roles sit in an accordion on work-with-us.html. Give each role its own URL (for example `work-with-us-ops-01.html`) and add E-11. Also, the role text shows literal `\n\n` characters (a content bug in the source data, not schema).

**M-9. The experience hub is marked up as one TouristAttraction.** It's a listing of 13 experiences. The title says "12 Adventures" while the page and about page say 13. Use CollectionPage + ItemList (E-6) and make the count consistent.

### Low

**L-1. FAQ rich results are restricted.** Since August 2023 Google shows FAQ rich results only for well-known government and health sites, so none of the 4 valid FAQPage blocks (gompa + 3 journal posts) will show one. They match visible content and don't hurt, so keeping them is fine. Don't add new FAQPage markup expecting a rich result.

**L-2. The homepage BreadcrumbList has a single "Home" item.** It adds nothing. Remove it.

**L-3. BlogPosting could be stronger.** Add `@id`. Point `publisher` to `#organization`. Give `datePublished` / `dateModified` a time and timezone (`2026-12-04T09:00:00+05:30`). Provide 1:1, 4:3 and 16:9 images (each at least 1200 px wide). Use a named Person author with a profile URL if possible. The page titles say "(2027)" while `datePublished` is 2026-12-04, which is fine as long as `dateModified` is updated when content changes. Example E-7.

**L-4. blog.html, about.html, contact.html and franchise.html have no page-level markup.** Add Blog/CollectionPage, AboutPage and ContactPage (E-8, E-12). These give no rich results but help entity understanding and breadcrumbs.

**L-5. jispamenu.html has no markup.** Add `Menu` linked from the Outdoors entity with `hasMenu`. There's no rich result, but it helps "Jispa food" style queries and Maps.

**L-6. Visible facts conflict across pages.** Fix these before marking up trips:
- experience-shinku-la says "5,100 m, snow year-round, season May–Oct". The journal says 5,091 m and that the pass opens properly in June.
- Stargazing says "Season May to November". Outdoors is open March to mid-January.

**L-7. HowTo, Event and Product: don't add them.** HowTo is deprecated (Sept 2023). The experiences have no fixed dates, so Event markup would be invented. They also have no visible prices, so Product or Offer can't be used honestly. Use TouristTrip (no rich result, but the correct semantics) plus BreadcrumbList.

## 4. Rich-result eligibility summary

| Feature | Status today | After fixes |
|---|---|---|
| Breadcrumbs | 3 journal posts + 3 destination pages | All 30 non-home pages |
| Article (BlogPosting) | 3 posts, eligible | Same, with stronger signals |
| Organization logo / site name | Weak (SVG logo, tagline in name) | Clean |
| Review stars | Not eligible (self-serving / third-party), and policy risk | Removed, no risk |
| FAQ | Not eligible (restricted Aug 2023) | Unchanged; only visible FAQs kept |
| Job postings | None | Eligible once each role has its own URL |
| Local / knowledge panel | Muddled by duplicate entities | One clean entity per stay, linked to its GBP via `hasMap` / `sameAs` |
| Hotel prices in Search | Not driven by schema (Hotel Center / GBP) | Not applicable |

## 5. Ready-to-use JSON-LD

All examples use only facts already on the site. Before shipping, replace the address lines or geo with GBP values where the notes say so. Don't ship a value you haven't checked.

### E-1. Homepage: Organization + WebSite (replaces the current `@graph` on `/`)

Drop the LodgingBusiness and the 1-item BreadcrumbList. Use the Instagram handle you confirm in M-1.

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://theyolocollective.com/#organization",
      "name": "The YOLO Collective",
      "alternateName": "YOLO Collective",
      "url": "https://theyolocollective.com/",
      "logo": {
        "@type": "ImageObject",
        "url": "https://theyolocollective.com/assets/images/v2/icon-180.png",
        "width": 180,
        "height": 180
      },
      "description": "Experience-led hospitality collective in Himachal Pradesh: YOLO Social in Old Manali, YOLO Homes in Manali and YOLO Outdoors glass domes in Jispa, Lahaul.",
      "foundingDate": "2017",
      "email": "hello@theyolocollective.com",
      "telephone": "+919816152788",
      "contactPoint": {
        "@type": "ContactPoint",
        "telephone": "+919816152788",
        "contactType": "reservations",
        "areaServed": "IN",
        "availableLanguage": ["en", "hi"]
      },
      "sameAs": ["https://www.instagram.com/theyolocollective"],
      "subOrganization": [
        { "@id": "https://theyolocollective.com/outdoors.html#lodging" },
        { "@id": "https://theyolocollective.com/social.html#lodging" },
        { "@id": "https://theyolocollective.com/homes-manali.html#lodging" }
      ]
    },
    {
      "@type": "WebSite",
      "@id": "https://theyolocollective.com/#website",
      "url": "https://theyolocollective.com/",
      "name": "The YOLO Collective",
      "alternateName": ["YOLO Collective", "theyolocollective.com"],
      "inLanguage": "en-IN",
      "publisher": { "@id": "https://theyolocollective.com/#organization" }
    }
  ]
}
```

### E-2. outdoors.html: one Campground node + breadcrumb (replaces both current blocks)

Set `geo` from the GBP pin. 32.64 / 77.18 is the footer value.

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Campground",
      "@id": "https://theyolocollective.com/outdoors.html#lodging",
      "name": "YOLO Outdoors Jispa",
      "url": "https://theyolocollective.com/outdoors.html",
      "description": "Heated geodesic glass domes on a private stretch of the Bhaga riverbank at 3,200 m in Jispa, Lahaul. Stargazing included. Open March to mid-January.",
      "image": [
        "https://theyolocollective.com/assets/images/domecover.JPG",
        "https://theyolocollective.com/assets/images/IMG_3691.webp"
      ],
      "telephone": "+919816152788",
      "email": "hello@theyolocollective.com",
      "priceRange": "From ₹10,000 per night",
      "currenciesAccepted": "INR",
      "address": {
        "@type": "PostalAddress",
        "addressLocality": "Jispa",
        "addressRegion": "Himachal Pradesh",
        "addressCountry": "IN"
      },
      "geo": { "@type": "GeoCoordinates", "latitude": 32.64, "longitude": 77.18 },
      "hasMap": "https://maps.google.com/?cid=3920631386342378305",
      "sameAs": [
        "https://maps.google.com/?cid=3920631386342378305",
        "https://www.instagram.com/yolo.outdoors/"
      ],
      "checkinTime": "14:00",
      "checkoutTime": "11:00",
      "amenityFeature": [
        { "@type": "LocationFeatureSpecification", "name": "Heated domes", "value": true },
        { "@type": "LocationFeatureSpecification", "name": "Stargazing", "value": true },
        { "@type": "LocationFeatureSpecification", "name": "Riverside location", "value": true },
        { "@type": "LocationFeatureSpecification", "name": "Satellite internet", "value": true },
        { "@type": "LocationFeatureSpecification", "name": "Power backup", "value": true }
      ],
      "hasMenu": "https://theyolocollective.com/jispamenu.html",
      "parentOrganization": { "@id": "https://theyolocollective.com/#organization" }
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://theyolocollective.com/" },
        { "@type": "ListItem", "position": 2, "name": "YOLO Outdoors Jispa", "item": "https://theyolocollective.com/outdoors.html" }
      ]
    }
  ]
}
```

### E-3. social.html: one Hostel node (replaces both current blocks)

Add `streetAddress` from the GBP. 175131 is the Manali PIN code.

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Hostel",
      "@id": "https://theyolocollective.com/social.html#lodging",
      "name": "YOLO Social Old Manali",
      "alternateName": ["YOLO Backpackers Manali", "YOLO Backpackers"],
      "url": "https://theyolocollective.com/social.html",
      "description": "Social stay in Old Manali with balcony rooms, a café, a rooftop and a co-working room, two minutes from the old market.",
      "image": [
        "https://theyolocollective.com/assets/images/manalisocialhero.JPG",
        "https://theyolocollective.com/assets/images/IMG_3221.webp"
      ],
      "telephone": "+919816152788",
      "email": "hello@theyolocollective.com",
      "priceRange": "From ₹799 per night",
      "currenciesAccepted": "INR",
      "address": {
        "@type": "PostalAddress",
        "addressLocality": "Old Manali",
        "addressRegion": "Himachal Pradesh",
        "postalCode": "175131",
        "addressCountry": "IN"
      },
      "hasMap": "https://maps.google.com/?cid=14817072646108475311",
      "sameAs": ["https://maps.google.com/?cid=14817072646108475311"],
      "checkinTime": "14:00",
      "checkoutTime": "11:00",
      "amenityFeature": [
        { "@type": "LocationFeatureSpecification", "name": "Free WiFi", "value": true },
        { "@type": "LocationFeatureSpecification", "name": "Co-working space", "value": true },
        { "@type": "LocationFeatureSpecification", "name": "Rooftop terrace", "value": true },
        { "@type": "LocationFeatureSpecification", "name": "Café", "value": true }
      ],
      "parentOrganization": { "@id": "https://theyolocollective.com/#organization" }
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://theyolocollective.com/" },
        { "@type": "ListItem", "position": 2, "name": "YOLO Social Old Manali", "item": "https://theyolocollective.com/social.html" }
      ]
    }
  ]
}
```

(Add `geo` back once it's checked against the GBP pin; see M-6.)

### E-4. homes-manali.html: one LodgingBusiness, no rating (replaces both current blocks)

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "LodgingBusiness",
      "@id": "https://theyolocollective.com/homes-manali.html#lodging",
      "name": "YOLO Homes Manali",
      "url": "https://theyolocollective.com/homes-manali.html",
      "description": "Private, warm rooms in the apple orchards above Old Manali for couples and families. No noise after 10 PM.",
      "image": [
        "https://theyolocollective.com/assets/images/manali/manali.JPG",
        "https://theyolocollective.com/assets/images/IMG_3686.webp"
      ],
      "telephone": "+919816152788",
      "email": "hello@theyolocollective.com",
      "priceRange": "From ₹3,500 per night",
      "currenciesAccepted": "INR",
      "address": {
        "@type": "PostalAddress",
        "addressLocality": "Manali",
        "addressRegion": "Himachal Pradesh",
        "postalCode": "175131",
        "addressCountry": "IN"
      },
      "checkinTime": "14:00",
      "checkoutTime": "11:00",
      "amenityFeature": [
        { "@type": "LocationFeatureSpecification", "name": "Free WiFi", "value": true },
        { "@type": "LocationFeatureSpecification", "name": "Orchard setting", "value": true },
        { "@type": "LocationFeatureSpecification", "name": "Mountain views", "value": true },
        { "@type": "LocationFeatureSpecification", "name": "Daily housekeeping", "value": true }
      ],
      "parentOrganization": { "@id": "https://theyolocollective.com/#organization" }
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://theyolocollective.com/" },
        { "@type": "ListItem", "position": 2, "name": "Homes", "item": "https://theyolocollective.com/homes-hub.html" },
        { "@type": "ListItem", "position": 3, "name": "Manali", "item": "https://theyolocollective.com/homes-manali.html" }
      ]
    }
  ]
}
```

### E-5. Experience detail pages: TouristTrip + BreadcrumbList (all 13; example for Shinku La)

Generate this from the facts block in `p_6expdetail.py`. Keep `description` in line with the visible copy, and fix the 5,100 vs 5,091 m and May vs June mismatch first (L-6). Add `offers` only if a price is shown on the page.

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "TouristTrip",
      "@id": "https://theyolocollective.com/experience-shinku-la.html#trip",
      "name": "Shinku La Pass day trip from Jispa",
      "url": "https://theyolocollective.com/experience-shinku-la.html",
      "description": "A one-day, non-technical drive from YOLO Outdoors in Jispa to Shinku La, the snow pass between Lahaul and Zanskar. Easy difficulty, best June to October.",
      "image": "https://theyolocollective.com/assets/images/v2/blog_hero.jpg",
      "touristType": ["Road trippers", "Couples", "Families"],
      "provider": { "@id": "https://theyolocollective.com/#organization" },
      "itinerary": {
        "@type": "ItemList",
        "itemListElement": [
          { "@type": "ListItem", "position": 1, "item": { "@type": "Place", "name": "Jispa" } },
          { "@type": "ListItem", "position": 2, "item": { "@type": "Place", "name": "Darcha" } },
          { "@type": "ListItem", "position": 3, "item": { "@type": "Place", "name": "Shinku La" } }
        ]
      }
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://theyolocollective.com/" },
        { "@type": "ListItem", "position": 2, "name": "Experiences", "item": "https://theyolocollective.com/experience.html" },
        { "@type": "ListItem", "position": 3, "name": "Shinku La Pass", "item": "https://theyolocollective.com/experience-shinku-la.html" }
      ]
    }
  ]
}
```

For experience-gompa: keep the visible FAQPage, and change the TouristAttraction to describe the peak only (remove `provider`, make geo numeric) or replace it with a TouristTrip as above. For experience-stargazing: use TouristTrip with `"isAccessibleForFree": true` and `"provider": {"@id": ".../outdoors.html#lodging"}`.

### E-6. experience.html: CollectionPage + ItemList (replaces the TouristAttraction)

```json
{
  "@context": "https://schema.org",
  "@type": "CollectionPage",
  "@id": "https://theyolocollective.com/experience.html#page",
  "name": "YOLO Experiences",
  "url": "https://theyolocollective.com/experience.html",
  "isPartOf": { "@id": "https://theyolocollective.com/#website" },
  "breadcrumb": {
    "@type": "BreadcrumbList",
    "itemListElement": [
      { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://theyolocollective.com/" },
      { "@type": "ListItem", "position": 2, "name": "Experiences", "item": "https://theyolocollective.com/experience.html" }
    ]
  },
  "mainEntity": {
    "@type": "ItemList",
    "numberOfItems": 13,
    "itemListElement": [
      { "@type": "ListItem", "position": 1, "url": "https://theyolocollective.com/experience-stargazing.html" },
      { "@type": "ListItem", "position": 2, "url": "https://theyolocollective.com/experience-gompa.html" },
      { "@type": "ListItem", "position": 3, "url": "https://theyolocollective.com/experience-shinku-la.html" },
      { "@type": "ListItem", "position": 4, "url": "https://theyolocollective.com/experience-twin-lakes.html" },
      { "@type": "ListItem", "position": 5, "url": "https://theyolocollective.com/experience-manali-jispa.html" },
      { "@type": "ListItem", "position": 6, "url": "https://theyolocollective.com/experience-zanskar.html" },
      { "@type": "ListItem", "position": 7, "url": "https://theyolocollective.com/experience-ladakh.html" },
      { "@type": "ListItem", "position": 8, "url": "https://theyolocollective.com/experience-ladakh-circuit.html" },
      { "@type": "ListItem", "position": 9, "url": "https://theyolocollective.com/experience-hampta.html" },
      { "@type": "ListItem", "position": 10, "url": "https://theyolocollective.com/experience-bhrigu.html" },
      { "@type": "ListItem", "position": 11, "url": "https://theyolocollective.com/experience-rohtang.html" },
      { "@type": "ListItem", "position": 12, "url": "https://theyolocollective.com/experience-solang.html" },
      { "@type": "ListItem", "position": 13, "url": "https://theyolocollective.com/experience-rafting.html" }
    ]
  }
}
```

### E-7. Journal posts: stronger BlogPosting (change in `p_95posts.py`; example for Shinku La)

```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "@id": "https://theyolocollective.com/blog-manali-to-shinku-la.html#article",
  "headline": "Manali to Shinku La: The Road Guide (Route, Distance & Permits)",
  "description": "Manali to Shinku La pass (5,091 m) is about 137 km via the Atal Tunnel, Jispa and Darcha. Road conditions, opening months, permits, altitude tips and the drive on to Gonbo Rangjon.",
  "image": ["https://theyolocollective.com/assets/images/v2/blog_hero.jpg"],
  "datePublished": "2026-12-04T09:00:00+05:30",
  "dateModified": "2026-12-04T09:00:00+05:30",
  "inLanguage": "en-IN",
  "mainEntityOfPage": { "@type": "WebPage", "@id": "https://theyolocollective.com/blog-manali-to-shinku-la.html" },
  "isPartOf": { "@id": "https://theyolocollective.com/blog.html#blog" },
  "about": { "@type": "Place", "name": "Shinku La" },
  "author": { "@id": "https://theyolocollective.com/#organization" },
  "publisher": { "@id": "https://theyolocollective.com/#organization" }
}
```

(When a named team member writes or reviews a post, use `"author": {"@type": "Person", "name": "...", "url": "https://theyolocollective.com/about.html"}`, with the real name only.)

### E-8. blog.html: Blog

```json
{
  "@context": "https://schema.org",
  "@type": "Blog",
  "@id": "https://theyolocollective.com/blog.html#blog",
  "name": "The YOLO Journal",
  "url": "https://theyolocollective.com/blog.html",
  "inLanguage": "en-IN",
  "publisher": { "@id": "https://theyolocollective.com/#organization" },
  "blogPost": [
    { "@id": "https://theyolocollective.com/blog-manali-to-shinku-la.html#article" },
    { "@id": "https://theyolocollective.com/blog-manali-snow-guide.html#article" },
    { "@id": "https://theyolocollective.com/blog-offbeat-places-near-manali.html#article" }
  ]
}
```

Also add a 2-level BreadcrumbList (Home > Journal).

### E-9. Destination guides (manali, jispa, kasol): WebPage about a TouristDestination (replaces the fake LodgingBusiness and hidden FAQ)

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "WebPage",
      "@id": "https://theyolocollective.com/jispa.html#page",
      "url": "https://theyolocollective.com/jispa.html",
      "name": "Jispa travel guide",
      "isPartOf": { "@id": "https://theyolocollective.com/#website" },
      "publisher": { "@id": "https://theyolocollective.com/#organization" },
      "about": {
        "@type": "TouristDestination",
        "name": "Jispa",
        "containedInPlace": { "@type": "AdministrativeArea", "name": "Lahaul and Spiti, Himachal Pradesh, India" },
        "geo": { "@type": "GeoCoordinates", "latitude": 32.64, "longitude": 77.18 }
      },
      "mentions": [{ "@id": "https://theyolocollective.com/outdoors.html#lodging" }]
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://theyolocollective.com/" },
        { "@type": "ListItem", "position": 2, "name": "Jispa", "item": "https://theyolocollective.com/jispa.html" }
      ]
    }
  ]
}
```

For kasol.html, use the same pattern with `"name": "Kasol"`, `containedInPlace` Kullu district, and **no** `mentions` of a YOLO stay.

### E-10. homes-hub.html: fix the invalid property

```json
{
  "@context": "https://schema.org",
  "@type": "CollectionPage",
  "@id": "https://theyolocollective.com/homes-hub.html#page",
  "name": "YOLO Homes",
  "url": "https://theyolocollective.com/homes-hub.html",
  "description": "Private, warm rooms in the apple orchards above Old Manali for couples and families.",
  "isPartOf": { "@id": "https://theyolocollective.com/#website" },
  "publisher": { "@id": "https://theyolocollective.com/#organization" },
  "mainEntity": { "@id": "https://theyolocollective.com/homes-manali.html#lodging" }
}
```

### E-11. Careers: JobPosting (one per role, each on its own URL; example OPS-01)

`datePosted`, `validThrough` and `employmentType` must be the real values for the role. The ones below are examples to confirm, not facts from the site. Add `baseSalary` if you can publish it; it's recommended and improves click-through.

```json
{
  "@context": "https://schema.org",
  "@type": "JobPosting",
  "title": "Operations & Retail Lead",
  "identifier": { "@type": "PropertyValue", "name": "The YOLO Collective", "value": "OPS-01" },
  "description": "<p>Run day-to-day operations at YOLO Outdoors in Jispa: on-site retail, inventory and supplies in a remote high-altitude setting, and guest flow. Keep the property spotless and on-brand, and guide guests through the YOLO Outdoors story.</p>",
  "datePosted": "2026-12-06",
  "validThrough": "2027-03-31T23:59:00+05:30",
  "employmentType": "FULL_TIME",
  "hiringOrganization": {
    "@type": "Organization",
    "@id": "https://theyolocollective.com/#organization",
    "name": "The YOLO Collective",
    "sameAs": "https://theyolocollective.com/",
    "logo": "https://theyolocollective.com/assets/images/v2/icon-180.png"
  },
  "jobLocation": {
    "@type": "Place",
    "address": {
      "@type": "PostalAddress",
      "addressLocality": "Jispa",
      "addressRegion": "Himachal Pradesh",
      "addressCountry": "IN"
    }
  },
  "directApply": true
}
```

### E-12. contact.html and about.html

```json
{
  "@context": "https://schema.org",
  "@type": "ContactPage",
  "@id": "https://theyolocollective.com/contact.html#page",
  "url": "https://theyolocollective.com/contact.html",
  "name": "Contact The YOLO Collective",
  "isPartOf": { "@id": "https://theyolocollective.com/#website" },
  "about": { "@id": "https://theyolocollective.com/#organization" },
  "breadcrumb": {
    "@type": "BreadcrumbList",
    "itemListElement": [
      { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://theyolocollective.com/" },
      { "@type": "ListItem", "position": 2, "name": "Contact", "item": "https://theyolocollective.com/contact.html" }
    ]
  }
}
```

```json
{
  "@context": "https://schema.org",
  "@type": "AboutPage",
  "@id": "https://theyolocollective.com/about.html#page",
  "url": "https://theyolocollective.com/about.html",
  "name": "About The YOLO Collective",
  "isPartOf": { "@id": "https://theyolocollective.com/#website" },
  "about": { "@id": "https://theyolocollective.com/#organization" },
  "breadcrumb": {
    "@type": "BreadcrumbList",
    "itemListElement": [
      { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://theyolocollective.com/" },
      { "@type": "ListItem", "position": 2, "name": "About", "item": "https://theyolocollective.com/about.html" }
    ]
  }
}
```

Use the same 2-level breadcrumb pattern for franchise.html, work-with-us.html and jispamenu.html (Home > Outdoors > Menu).

## 6. Suggested order of work (all in the generator)

1. Remove the Kasol LodgingBusiness and FAQ, the Homes 4.9/87 rating, and the hidden FAQPages on manali, kasol and jispa (C-1, C-2, H-2).
2. Remove `aggregateRating` from `LD_PATCH` and the old heads (H-1). Keep the visible Google ratings and `hasMap`.
3. Merge to one `@id` node per stay. Fix the Outdoors geo. Use INR `priceRange` (H-3, H-5, M-4).
4. Replace the homepage `@graph` with E-1. Settle on one Instagram handle (M-1 to M-3).
5. Add BreadcrumbList + TouristTrip to all experience pages, and CollectionPage to the hub (H-4, M-9).
6. Give each careers role its own page with JobPosting (M-8).
7. Re-test 3 or 4 pages in Google's Rich Results Test and the Schema Markup Validator after deploying. Then watch Search Console > Enhancements (Breadcrumbs, Articles, Job postings).
