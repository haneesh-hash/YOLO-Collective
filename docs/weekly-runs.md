# Rules for the weekly scheduled runs (read this first, every run)

Site: https://theyolocollective.com, repo /Users/haneesh/yolowebsite26 (GitHub haneesh-hash/YOLO-Collective, branch main). Pushing to main goes live on Hostinger within a minute.

## Setup
1. Make a fresh worktree from the latest main, never work in the main checkout or another session's worktree:
   `cd /Users/haneesh/yolowebsite26 && git fetch -q origin main && git worktree add -q .claude/worktrees/run-$(date +%Y%m%d)-<kind> -b run/$(date +%Y%m%d)-<kind> origin/main`
   then work only inside that folder.
2. Read docs/website-plan.md, docs/growth-log.md (latest entries) and docs/analytics/README.md.

## How the site is built
- The pages are generated. Edit only tools/v2/ (gen.py, p_*.py, site.css/js, track.js, src/) and data/, then build with `PROD=1 python3 tools/v2/gen.py` from the worktree root. Never hand-edit the root .html files.
- Journal posts are built by tools/v2/p_95posts.py (copy the pattern of the three existing posts: at-a-glance table, first-hand advice, visible FAQ, "Updated" date, byline "By The YOLO Collective team, Jispa and Manali"). sitemap.xml is written by the build (do not edit it by hand; commit tools/v2/sitemap-dates.json with it). Add each new post to llms.txt and link it from blog.html and from the related stay/experience pages.
- After changing CSS or JS, bump VER in gen.py.
- Facts confirmed by the owner: Gumbok Rangan 5,520 m, about 63 km / 3.5 h from Jispa; Outdoors check-in 1:00 PM, check-out 11:00 AM; Jispa domes closed mid-January to end of February; phone/WhatsApp +91 98161 52788; main Instagram @the.yolo.collective, Outdoors @yolo.outdoors; Google ratings Outdoors 4.1 (270), Social 4.3 (367); Homes Manali 4.9 (87, Google and Booking.com). YOLO Homes Kasol is off the site for now: never mention or link it. Do not invent prices, distances or claims; if unsure, check the existing pages or leave it out and list it as a question.
- Write plainly, like a local host. No em dashes, no hype words.

## Checking
- Serve the worktree locally (python3 -m http.server on a free port, through the browser preview) and check the changed pages on mobile (375 px) and desktop: no console errors, no horizontal scroll, links work, JSON-LD parses.

## Finishing
- Add a dated entry to docs/growth-log.md saying what changed and what to measure, and tick the item in docs/website-plan.md.
- Commit on the run branch (stage files by name, never `git add -A`; never stage .claude/).
- **Do not push.** End the run with a short summary for the owner (what changed, which pages, a screenshot) and the question "Push live?". Only when the owner replies yes in this session: rebase onto origin/main, rebuild if tools/v2 changed on main, push with `git -c http.postBuffer=524288000 push origin HEAD:main`, confirm origin/main moved, and compare the live files with `curl -s <url> | shasum` against `git show HEAD:<file> | shasum`.
