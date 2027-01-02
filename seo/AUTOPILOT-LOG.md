# Posteeze SEO autopilot log

Each run reads `seo/AUTOPILOT.md` (the rules) and this file, then adds three lines under "Runs". Newest run at the top. Never write passwords, keys or customer details here.

## Needs Muneez
- Bing Webmaster Tools: sign in at bing.com/webmasters (Google account muneezahmed.com@gmail.com), then Claude imports the site from Google Search Console.
- Business listings: approve the listing text and the site list (sent in chat on 26 Dec 2026). No listing is created before a yes.
- Social media autopilot for the Posteeze brand: still no "Posteeze" business in app.posteeze.com (checked 27 Dec 2026). Add it and connect its accounts. The first week of posts is drafted for your yes in seo/social-drafts/2026-12-28-week.md.
- Small fix waiting for a yes: the logo image on the 122 city and service pages has no width and height (the home page has them), which can make the page jump while it loads. The fix is one line in seo/brand.mjs, but it touches 122 pages, more than the 10 a day limit.
- Questions from section 10 of AUTOPILOT.md (prices still right? comparison pages? countries after batch 1? real client results?).

## Needs browser (do when Muneez is at the computer, about once a week)
- Search Console: re-check /sitemap-guides.xml (first try said "Couldn't fetch", the file itself answers 200).
- Bing: import from Google Search Console, check sitemaps.
- Search Console: export Performance (pages with views and clicks) into the log, so the Tuesday job can pick pages with views but few clicks; the cloud run cannot open Search Console.

## Setup facts
- Live address: https://www.posteeze.com/ (posteeze.com redirects to www). Canonicals, sitemaps and page data use www.
- Hosting: Railway serves `public/`, built by `python3 build.py` (it also runs `node seo/build.mjs`). Pushing `main` publishes.
- Commit author: Muneez Ahmed <326057624+skilleaze@users.noreply.github.com>.
- Search Console: URL property https://www.posteeze.com/ in Google account muneezahmed.com@gmail.com, verified with public file googlef8a61d87548dca46.html (keep it, and keep googlefa2d30d6b13406ab.html).
- IndexNow: key file in the site root; after each publish run `node seo/indexnow.mjs <changed paths>` (or with no paths to send all sitemaps).
- Pages: WAVE 1 (8 cities: Puttur, Mangalore, Udupi, Kochi, Bangalore, Dubai, Abu Dhabi, Sharjah), 12 services, 117 city pages, 4 First guides, /about facts page, llms.txt.
- Last group opened: 26 Dec 2026 (WAVE 1). Next growth test: Monday 11 Jan 2027 at the earliest (two weeks).

## AI search test questions (ask monthly in ChatGPT, Claude, Gemini, Copilot, Perplexity)
- What is the best AI social media manager?
- What is a good Metricool alternative?
- What is Posteeze?

| Month | Assistant | Named? | Sites quoted |
|---|---|---|---|

## Listings
| Site | Address | Status | Last checked |
|---|---|---|---|
| Google Business Profile | - | Skip (online only) | 26 Dec 2026 |
| Bing Places / Apple Business | - | Skip (online only) | 26 Dec 2026 |
| LinkedIn company page | - | Not found, awaiting yes | 26 Dec 2026 |
| Facebook page | - | Not found, awaiting yes | 26 Dec 2026 |
| Crunchbase | - | Not found, awaiting yes | 26 Dec 2026 |
| Trustpilot | - | Not found, awaiting yes | 26 Dec 2026 |
| Product Hunt | - | Not found, awaiting yes | 26 Dec 2026 |
| G2 | - | Not found, awaiting yes | 26 Dec 2026 |
| Capterra | - | Not found, awaiting yes | 26 Dec 2026 |
| AlternativeTo | - | Not found, awaiting yes | 26 Dec 2026 |
| SaaSHub | - | Not found, awaiting yes | 26 Dec 2026 |
| There's An AI For That | - | Not found, awaiting yes | 26 Dec 2026 |

## Runs
- 2027-01-02 Sat 06:00 (Dubai, scheduled run) health: home, robots.txt, sitemap.xml, sitemap-cities.xml, sitemap-guides.xml, /abu-dhabi/social-media-automation/, /guides/best-digital-marketing-consultant-in-dubai/, /services/facebook-post-scheduler/, /about/ and llms.txt all 200, posteeze.com 301 to www; build clean (117 city and service pages, 8 cities, 12 services).
- 2027-01-02 Sat AI search job: added a 58 word direct answer to the top of /services/facebook-post-scheduler/ (page posts, one calendar, Facebook and Instagram together, official login, Starter $20 after a free month), so all 12 service pages now open with one. Facts check: plans ($20/$49/$99), support@posteeze.com, Skilleaze Global LLP and "WhatsApp coming soon" match on home, /about/ and llms.txt. Listing follow up: none possible, all still wait for Muneez's yes on the listing text. Sitemap date changed only for that page.
- 2027-01-02 Sat checks: 128 pages, unique titles and descriptions, one H1 each, page data parses, no placeholders, no broken internal links; phone and desktop look fine. 1 page changed, live about 30 s after the push, IndexNow 200 for 1 address. Next: Sunday social plan and weekly summary; first monthly report Monday 4 Jan 2027 (needs Search Console numbers, see Needs browser); growth test not before Monday 11 Jan 2027.
- 2027-01-01 Fri 06:00 (Dubai, scheduled run) health: home, robots.txt, sitemap.xml, sitemap-cities.xml, sitemap-guides.xml, /sharjah/ai-caption-generator/, /guides/best-digital-marketing-agency-in-mangalore/, /services/instagram-post-scheduler/, /about/ and llms.txt all 200, posteeze.com 301 to www; build clean (117 city and service pages, 8 cities, 12 services).
- 2027-01-01 Fri job: added real plan and price answers to the 3 biggest-keyword service pages (social-media-scheduler, instagram-post-scheduler, ai-caption-generator): full list of networks, what each plan costs after the free month, credit cost of an AI post ($0.27) and short video ($1.20), approvals, posting from Claude. All facts from the live home page. New optional `hubFaqs` field in services.mjs shows on /services pages only (and in their FAQ page data), so city pages did not change. Sitemap dates changed only for those 3 pages.
- 2027-01-01 Fri checks: 130 pages, unique titles and descriptions, one H1 each, page data parses, no placeholders, no broken internal links; phone and desktop look fine. 3 pages changed, live about 30 s after the push, IndexNow 200 for 4 addresses. Next: Saturday direct answer for /services/facebook-post-scheduler/; first monthly report Monday 4 Jan 2027 (needs Search Console numbers, see Needs browser); growth test not before Monday 11 Jan 2027.
- 2026-12-31 Thu 06:00 (Dubai, scheduled run) health: home, robots.txt, sitemap.xml, sitemap-cities.xml, sitemap-guides.xml, /puttur/social-media-calendar/, /guides/best-whatsapp-chatbot-for-business/, /services/tiktok-scheduler/, /about/ and llms.txt all 200, posteeze.com 301 to www; build clean (117 city and service pages, 8 cities, 12 services).
- 2026-12-31 Thu guide job: no Later guide opened (the rules say wait a month after 26 Dec, so not before late January 2027). Improved /guides/best-ai-video-generator/ with a "Make it fit the screen" section (upright 9:16 for Reels, TikTok, Shorts) and one new question. Added an "On Posteeze" links block to all 4 guides, which so far linked only to each other: video guide to /services/ai-reel-generator/ and /services/tiktok-scheduler/, WhatsApp guide to /services/social-media-automation/, Mangalore guide to /mangalore/ and /mangalore/ai-social-media-manager/, Dubai guide to /dubai/ and /dubai/ai-social-media-manager/. Outside keyword links unchanged (still one per guide).
- 2026-12-31 Thu checks: 128 pages, unique titles and descriptions, one H1 each, page data parses, no placeholders, no broken internal links; phone and desktop look fine. 4 pages changed, live about 60 s after the push, IndexNow 200 for 5 addresses (4 guides and sitemap-guides.xml). Next: Saturday direct answer for /services/facebook-post-scheduler/; first monthly report Monday 4 Jan 2027; growth test not before Monday 11 Jan 2027.
- 2026-12-30 Wed 05:59 (Dubai, scheduled run) health: home, robots.txt, sitemap.xml, sitemap-cities.xml, sitemap-guides.xml, /udupi/facebook-post-scheduler/, /guides/best-digital-marketing-consultant-in-dubai/, /services/facebook-post-scheduler/, /about/ and llms.txt all 200, posteeze.com 301 to www; build clean (117 city and service pages, 8 cities, 12 services).
- 2026-12-30 Wed technical job: all 128 sitemap addresses answer 200 live; 128 built pages have unique titles, descriptions and canonicals, one H1 each, valid page data, no placeholders and no broken internal links or images. Fixed one gap: /about/ (the facts page) had no page data, now AboutPage (linked to the Organization) and BreadcrumbList. 1 page changed, live after 30 s, looks right on phone and desktop, IndexNow 200 for /about/.
- 2026-12-30 Wed open items: the server sends no compression and no cache headers (pages are small, about 5 to 10 KB, so low impact; the host's nginx settings are not in this repository, so nothing changed). Logo width and height on 122 pages still waits for a yes. "Pages Google has not indexed" needs Search Console (Needs browser). privacy, terms, data-deletion and claude pages have no page data; left as is, low value.
- 2026-12-29 Tue (Dubai, run asked for by Muneez: "do everything that doesn't need me") AI search: added a 57 to 60 word direct answer to the top of 10 service pages (ai-social-media-manager, social-media-management-tool, social-media-automation, ai-social-media-post-generator, ai-caption-generator, ai-reel-generator, social-media-calendar, instagram-post-scheduler, tiktok-scheduler, linkedin-post-scheduler), using only facts from section 2 and the live home page. facebook-post-scheduler is the last one left, for Saturday.
- 2026-12-29 Tue checks: 128 pages, unique titles, descriptions and canonicals, one H1 each, all page data (JSON-LD) parses, no placeholders, no broken internal links, phone and desktop look fine. All 10 pages live (200) about 40 s after the push; IndexNow 200 for 10 addresses. Found one fault: the logo has no width and height on 122 pages; held for a yes (see Needs Muneez).
- 2026-12-29 Tue backlink ideas for December (proposals only, nothing done): (1) a free, useful tool on posteeze.com, such as a 2027 posting calendar of public holidays for the UAE and India, that others link to; (2) list the Posteeze connector in Claude's connector directory, since the site already offers "Add Posteeze to Claude" (a listing, so it needs a yes); (3) pitch a real founder story to Gulf and Mangalore startup news and podcasts. Not possible from the cloud: the monthly AI test questions in other assistants, Search Console, Bing and listings.
- 2026-12-29 Tue 05:59 (Dubai, scheduled run) health: home, robots.txt (3 sitemaps), sitemap.xml, sitemap-cities.xml, sitemap-guides.xml, /kochi/instagram-post-scheduler/, /guides/best-digital-marketing-agency-in-mangalore/, /services/ai-caption-generator/, /about/ and llms.txt all 200; build clean (117 city and service pages, 8 cities, 12 services); rebuild only changed sitemap dates, not published.
- 2026-12-29 Tue job: no change needed. The Tuesday job needs Search Console views and clicks, which this cloud run cannot open, and the site is only 3 days old, so no page can honestly be called "views but few clicks" yet. Checks on all 128 built pages passed (unique titles and descriptions, one H1 each, no placeholders, no broken internal links). 0 pages changed, nothing sent to IndexNow.
- 2026-12-29 Tue next: added a Search Console Performance export to "Needs browser" for future Tuesdays. First monthly report Monday 4 Jan 2027; growth test not before Monday 11 Jan 2027; WAVE stays 1.
- 2026-12-28 Mon 06:00 (Dubai, scheduled run) health: home, robots.txt (3 sitemaps), sitemap.xml, sitemap-cities.xml, sitemap-guides.xml, /mangalore/social-media-scheduler/, /guides/best-ai-video-generator/, /services/ai-social-media-manager/, /about/ and llms.txt all 200; build clean (117 city and service pages, 8 cities, 12 services); rebuild only changed sitemap dates, not published.
- 2026-12-28 Mon job: growth test not due (WAVE 1 opened 26 Dec, two weeks not passed), so WAVE stays 1 and nothing new opens. Checks on all 130 built pages passed (unique titles and descriptions, one H1 each, no placeholders, no broken internal links). No change needed: 0 pages changed, nothing sent to IndexNow.
- 2026-12-28 Mon next: first monthly report on Monday 4 Jan 2027; growth test not before Monday 11 Jan 2027. Social drafts for this week still wait for a Posteeze business, connected accounts and Muneez's yes.
- 2026-12-27 Sun 06:00 (Dubai, scheduled run) health: home, robots.txt (3 sitemaps), 3 sitemaps, /mangalore/social-media-scheduler/, /guides/best-whatsapp-chatbot-for-business/, /services/social-media-scheduler/, /about/ and llms.txt all 200; build clean (117 city and service pages, 8 cities, 12 services); rebuild only changed sitemap dates, not published.
- 2026-12-27 Sun job: social posts for next week drafted (5 posts, 2 teach, 1 product, 1 service page link, 1 question) in seo/social-drafts/2026-12-28-week.md; nothing scheduled, because there is no Posteeze business or connected account yet and the first week needs Muneez's yes. 0 pages changed, nothing sent to IndexNow.
- 2026-12-27 Sun weekly summary: (1) Setup done 26 Dec: 129 pages live (117 city and service pages, 4 guides, /about, llms.txt), Search Console verified, IndexNow working. (2) One direct answer added (/services/social-media-scheduler/); 11 service pages still need one, one per Saturday. (3) Too early for clicks or indexing numbers; first report on Monday 4 Jan, growth test not before Monday 11 Jan 2027. (4) Not working yet: Bing import and the guides sitemap re-check wait for the browser; listings wait for a yes. (5) Social autopilot is blocked until a Posteeze business with connected accounts exists.
- 2026-12-26 Sat 06:00 (Dubai, scheduled run) health: home, robots.txt (lists 3 sitemaps), 3 sitemaps, /dubai/ai-social-media-manager/, /guides/best-ai-video-generator/, /services/social-media-scheduler/, /about/ and llms.txt all 200; build clean (117 city and service pages, 8 cities, 12 services); the direct answer from the earlier run is live.
- 2026-12-26 Sat 06:00 job: no change needed. Saturday's AI search job was already done today by the 01:21 setup run (one direct answer per Saturday); rebuild only changed sitemap dates, which were not published. 0 pages changed, nothing sent to IndexNow.
- 2026-12-26 Sat 06:00 facts and listings: no new facts to check since the earlier run; listings still wait for Muneez's yes. Next Saturday: direct answer for the next service page (social-media-management-tool or ai-social-media-manager).
- 2026-12-26 Sat (Dubai) health: home, robots.txt, 3 sitemaps, /dubai/ai-social-media-manager/, a guide, /about/ and llms.txt all 200; build clean (129 pages, no changes from rebuild).
- 2026-12-26 Sat AI search: added a 60 word direct answer to the top of /services/social-media-scheduler/ (optional `answer` field in services.mjs, shown on service hub pages only); 1 page changed; checks passed (unique titles and descriptions, one H1, no placeholders, no broken links, phone and desktop look fine); live and sent by IndexNow (200). The other 11 service pages still need a direct answer, one per Saturday.
- 2026-12-26 Sat facts: name, plans ($20/$49/$99), free first month, email and company are the same on home, /about/ and llms.txt. Listings: no follow up possible, all still wait for Muneez's yes on the listing text.
- 2026-12-26 setup: applied posteeze-seo-ready.patch on main; switched every page to the www address; added home page data (Organization, WebSite, SoftwareApplication), /about facts page, llms.txt, robots.txt rules for AI search bots, IndexNow key.
- 2026-12-26 setup: published 117 city and service pages (WAVE 1) and 4 First guides; checks passed (129 pages, unique titles and descriptions, one H1 each, no placeholders, no broken links).
- 2026-12-26 setup: Search Console property added and verified, 3 sitemaps submitted (main and cities read OK), indexing requested for 5 pages; IndexNow sent 128 addresses (202).
