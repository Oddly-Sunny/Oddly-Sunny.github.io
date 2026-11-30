## 2026-11-30 /verification/: all seven brands from live feeds (pushed; push = deploy)
- Insurance Pass (00147-9k6), Mariner IQ (00097-r5k), Airwaves IQ (00109-dgz) and Citizen Pass (00159-xdw) now publish /verification.json; deployed today, each live-checked (200, application/json). Hub snapshot: 7 brands, 1,627 sources.
- Hub: brands without /changes/ link to their own pages; zero question counts hidden; statute titles read as "<State> law" / "Federal rules". Homepage diagram cards now have an "Updated" date for every brand.
- Weekly upkeep: oddly-sunny-ops changelog-targets (digest checklist) and the source-change protocol list each brand's verification steps; refresh this hub with `python3 _build/verification.py` after a brand's entry is live.

## 2026-11-30 DEPLOYED (main 07fdc8f, GitHub Pages build "built")
- Shipped the 29 commits of 2026-11-30: /sunny research tie-in, site header on research pages + sticky report bar under the hero, one organized footer everywhere (incl. legal pages, owner OK), /ai-instructions + llms.txt research/languages, home engine diagram industry hover (desktop only) with study figures, Sunny section sparkle + contact buttons, /verification/ with all seven brands, research blurb fix (Aviator IQ 15 FAA exams; benchmark repo 07951f3 pushed).
- Live checks: 15 pages + assets 200; home has the diagram facts, new footer and contact buttons; /verification/ 7 brand rows; research report + both PDFs say 15 FAA exams; llms.txt has the findings.
- Cloudflare purged by owner (`purge-cache oddly-sunny` -> True); verified: both research PDFs MISS then HIT, serving the 15 FAA exams version. IndexNow skipped (no key file in this repo). DONE.
- Rollback: `git revert` the commits and push main.

## 2026-11-30 /verification/ shows all seven brands (committed, NOT pushed)
- Owner: one table, not two. "Sources by brand" now lists all seven: what each tracks, last checked, latest update (newest day of changes: "N updates covering M questions"). Source-count breakdown and its key removed. what-we-track lines for the three publishing brands are in verification_more.json `published`; snapshot stores changesOnLastDay / questionsOnLastDay.
- (superseded) New "More brands" table for Insurance Pass, Mariner IQ, Airwaves IQ and Citizen Pass (they do not publish /verification.json yet): what each tracks, last checked (weekly monitor), latest update. Facts from each repo (verification_more.json `from`): IP Nov 20 Kansas law change (13 questions), Mariner Nov 13 882 NMC 2026 questions, Airwaves + Citizen Pass checked Nov 27, no change needed.
- Latest changes: up to 3 per brand (was 10 DMV IQ entries of one fix). Intro no longer says every brand has a public changes page.
- Diagram cards for these four link to /verification/#<slug> too.
- Mariner IQ weekly source monitor: the 11-20 and 11-27 scheduled runs failed (piped JSON cut at 64 KiB). Fixed in oddly-sunny-ops 1f50da7 (11-27, after that morning's run); verified 11-30 through a pipe (91 KB JSON parses, 354 sources, 6 changes flagged for the Mariner review). Page shows Mariner last checked Nov 30. Next scheduled run Fri Dec 4.
- Next: full option = each of the four sites publishes /verification.json (4 repos, 4 deploys), then remove them from verification_more.json.

## 2026-11-30 Home: Sunny section sparkle + buttons, diagram off on phones (committed, NOT pushed)
- Sunny section ("An AI agent built for learners."): the gold sparkle pops in with the heading (spin + spring), then twinkles every ~4 s (off with reduced motion).
- The three gold card buttons (Ask Sunny, Generate quiz, Build my plan) are now links to /contact/ with a hover lift, lighter gold, glow ring and a sparkle spin.
- Engine diagram card "Change log" now goes to our /verification/#<slug> (brand rows have ids; the row you land on is tinted), same tab, not the brand site. CSS ?v=227, JS ?v=85.
- Engine diagram: industry hover cards are desktop/tablet only; at <=700px the list reads on its own (no card, no underline on the + names). CSS ?v=226, JS ?v=82.

## 2026-11-30 Research: Aviator IQ exam count fixed (committed, NOT pushed)
- Owner OK: the report's company blurb said "13 FAA knowledge exams"; correct is 15. Fixed at the source (ai-licensing-benchmark runner/brand_copy.py), rebuilt there, copied the main report + pilot edition HTML and both PDFs into research/, reran build.py (site header/footer re-applied). Only that blurb changed.
- Owner decision: legal pages (privacy, terms, cookie-settings) keep the new site footer.

## 2026-11-30 Home engine diagram: industry hover (committed on main, NOT pushed)
- Default = the original ambient demo plus a hint line. Hover (or tap / keyboard focus) a source or product row: that industry's path lights, the engine steps tick through, other rows dim, and a card shows live figures from the brand's /verification.json: official sources tracked, checked every week, updates in the last 90 days, last update + change log link. Mariner IQ and Insurance Pass publish no file yet, so their card shows what the engine does (no numbers): FLOW_NOTES in build.py.
- Data: flow_facts() in build.py reads _build/verification_snapshot.json; verification.py now also stores changesTotal, changes90, lastChange. Refresh with `python3 _build/verification.py` before each push so the numbers stay current. Today every logged change is under 90 days old, so "last 90 days" = total.
- CSS/JS: end of site.css (?v=217) and site.js (?v=73). Checked desktop hover (left + right), phone tap at 390px.
- The story-by-story preview (_preview/flow-update.html) was dropped by the owner as too specific; file deleted.
- Round 2 (owner): all seven rows was too busy, so back to four drawn rows; the names in the "+" lines (USCIS, IRCC / FCC / provincial agencies; Citizen Pass / Drive IQ Canada / Airwaves IQ) are hover targets that show their card. Each card now ends with "Why it matters": the matching figure from our AI study (FLOW_RESEARCH in build.py, report wording; Drive IQ Canada uses the main report's 45.1% state-or-provincial-rules figure, Citizen Pass the 50.0% time-sensitive-facts figure). CSS ?v=220, JS ?v=75.
- Round 3: fits one laptop screen with a card open (owner): stage 1000x380 (was 440), tighter engine card and hover card, bottom tag row hidden while a card shows. Measured at 1280x723: diagram 566 px idle, 587 px with a card (was 754). CSS ?v=221.
- Round 4 (owner): card study line in plain English: "In our study, six leading AI models missed X% of ... without answer choices to pick from (Y% with multiple choice)." No "graded incorrect", no "asked in plain words", Insurance Pass says "insurance questions". JS ?v=77.
- Round 5 (owner pick, option 3): label "Why it matters / Without multiple choice", then one short line, e.g. "In our study, six leading AI models missed 17.1% of official DMV test questions." All seven figures are open-answer results, so the label holds for every card. Card stays open while the pointer is on the figure (links clickable). CSS ?v=222, JS ?v=79.
- Round 6 (owner: "3 updates" undersold it): third card figure is now "questions corrected or updated" (sum of `questions` on correction + source-update entries; retired not counted): DMV IQ 201, Drive IQ Canada 45, Aviator IQ 51. A longer window would not help: the public logs only start Sep/Oct 2026. Snapshot field questionsUpdated (verification.py). Label spacing above Official sources / Live products restored (CSS ?v=223).
- Round 7 (owner): numbers dropped from every card (partial counts raised questions: why only 45 sources, why 28 of 45 weekly). All seven cards now show three plain lines (FLOW_NOTES) + the study figure; DMV IQ, Drive IQ Canada and Aviator IQ also keep "Last update <date>" and the change log link.
- Round 8 (owner): feature lines dropped too, and the study line names the models: "In our study, the AI models behind ChatGPT, Gemini and Claude missed X% of ..." (the report tested GPT, Gemini and Claude models, flagship + free tier). Card is now one row: product | Why it matters / Without multiple choice + line | edition link, and "Updated <date> · Change log" where the brand publishes one. CSS ?v=224, JS ?v=81.

## 2026-11-30 /ai-instructions + footer copy + verification refresh (committed on main, NOT pushed)
- /ai-instructions/: new Research section (study summary, five headline figures matching the report, how to cite, disclosure), languages line (DMV IQ es/zh, Insurance Pass es, Drive IQ Canada fr; checked live 200), verification page link, citing instruction for AI assistants, WebPage JSON-LD tied to the Organization. llms.txt gains a Verification link.
- Footer product column is now "AI test prep" with search phrases instead of brand names (DMV permit test prep, Canada driving test prep, FAA pilot exam prep, Coast Guard captain exam prep, Ham radio exam prep, Insurance license exam prep, Citizenship test prep), linking to our /work/ pages (owner idea).
- llms.txt: research findings + how to cite, languages, each product's search phrase and its oddlysunny.com overview page. Findings, citation and languages are single-sourced in build.py (RESEARCH_FINDINGS, RESEARCH_CITE, LANGUAGES).
- Footer tagline (owner pick): "AI that gets you ready for the exams that change your life: driving, pilot, captain, radio, insurance and citizenship. Personal coaching, answered from the official rules, not the internet."
- /verification/ snapshot refreshed 2026-11-30 (separate commit): Aviator IQ 25 -> 45 sources. Still only 3 of 7 brands: Insurance Pass, Mariner IQ, Airwaves IQ 404 on /verification.json; citizen-pass.com answers HTML. Fix is on those brand sites.
- Next step: owner review, then push everything; run `python3 _build/verification.py` right before the push.

## 2026-11-30 One site footer everywhere (committed on main, NOT pushed; push = deploy)
- New organized footer on all 26 pages (18 site pages + 8 research pages): logo, tagline and social icons; Company (About, Sunny AI, Research, Contact), Products (all 7 story pages), Resources (Verification, AI Instructions, Brand); bottom row with copyright and Privacy / Terms / Cookies. Same dark forest look on every page (was green on home/about, paper elsewhere, a small separate footer on research).
- `site_footer()` + `FOOTER_COLS` in build.py, `assets/footer.css`. Research pages via research_chrome.py.
- brand_page() now includes the stacked-logo section, so brand/index.html is rebuilt again (it also gains the Research nav link and announcement bar it was missing). Legal pages rebuilt: only header/footer chrome changed, legal text identical.
- Checked on localhost: desktop (sunny, about, home, research) and 390px (contact, research hub); all footer links 200.
- Next step: owner review, then `git push` with the research header and /sunny commits; purge Cloudflare after.

## 2026-11-30 Research pages use the site header (committed on main, NOT pushed; push = deploy)
- All 8 research pages (hub + main report + 6 editions) now show the same header as /about and /sunny (Research active, same phone menu). The header scrolls away; the report bar (All editions, share, Download PDF; hub: Full report, Editions, Download PDF) sits between the hero and the white content, aligned to the header grid, solid white, and sticks to the top once reached (owner request). Print hides the header.
- How: `_build/research_chrome.py`, called from build.py; generated `assets/hdr.css` + `assets/hdr.js`. Checked desktop + 390px + burger menu on localhost, no console errors.
- Not changed: research page footers still use the report's own footer, not the site footer.
- Next step: owner review, then `git push` together with the /sunny research tie-in below.

## 2026-11-30 /sunny research tie-in (committed on main, NOT pushed; push = deploy)
- "The antidote to AI hallucinations" intro on /sunny now cites our study: six models, 63% of answers on recently changed rules graded incorrect, nearly three in four wrong answers to official questions with no hedge (72.5%). Links to /research/when-ai-fails-at-exam-prep/. Numbers taken from the published report; no claim that Sunny was tested.
- Next step: owner review, then `git push` (batch with the next site change if one is coming).

## 2026-11-27 DEPLOYED (main e272015): /research short URLs + review fixes
- Report pages moved to /research/<slug>/ (when-ai-fails-at-exam-prep, ...-driving/-pilot/-coast-guard/-ham-radio/-citizenship/-insurance-exam-prep). PDFs, charts and share images keep their paths. Old .html URLs are redirect stubs (canonical + noindex + instant refresh) built by research_redirects() in _build/build.py; sitemap and llms.txt (new ## Research section) list the new URLs.
- Real 301s need a Cloudflare redirect (owner step): import _build/research-redirects.csv as a Bulk Redirect list.
- Content: no dataset/transcript claims, answer-key wording per edition, softened headline, Fig 4/5/7 labels, chart download subtitles fixed, hub card photos (research/img/), mobile launch bar shows "When AI fails at exam prep".
- Live URLs checked 200. Cloudflare purged. Bulk Redirect list research_short_urls (7 rows, 301, query string kept) + rule "Research short URLs" enabled 2026-11-27; all 7 old URLs verified 301 live. DONE.

## 2026-11-27 DEPLOYED: /research (AI Licensing Benchmark) + launch bar (branch research-benchmark-2026-11, merged to main)
- New /research/: hub (index.html), main report HTML + PDF, six edition HTML + PDFs, share images (og/), chart downloads (charts/, verticals/charts/: PNG, 2400px PNG, SVG with title + source). Source of all research files: ~/Projects/ai-licensing-benchmark (runner/report_public, whitepaper, verticals_public, research_web); rebuild there and copy into research/, never hand-edit.
- Site template (_build/build.py): ANNOUNCE launch bar on every page (slide-in, close hides 30 days via localStorage osBenchBarClosed; set ANNOUNCE = "" to retire), Research link in nav + footer, research URLs in sitemap.xml, study line in llms.txt. Legal pages (privacy, cookie-settings, terms) and brand/index.html deliberately not rebuilt.
- On-site links home have no UTM (internal); PDFs and brand blogs keep UTM tags (utm_campaign=ai_licensing_benchmark_2026).
- Next step: confirm GitHub Pages build, spot-check live URLs, then remove worktree ~/Projects/.worktrees/oddlysunny-website--research and its STREAMS.md row.

## 2026-11-27 /verification/ hub (committed on branch verification-hub-2026-11, NOT pushed)
- New page oddlysunny.com/verification/ from each brand's public /verification.json: DMV IQ, Drive IQ Canada, Aviator IQ (Insurance Pass, Mariner IQ, Airwaves IQ 404; citizen-pass.com answers HTML). Brand table (sources, monitored weekly, checked by hand, out of reach) + last 10 changes. Footer link "Verification", sitemap entry, CSS `?v=215`.
- Next step: main session reviews, merges to main, runs `python3 _build/verification.py` again right before the push, then pushes. Add new brands to the page automatically once their site serves /verification.json.

## 2026-11-15 DEPLOYED: Aviator IQ counts (main 3ebb2f4)
- Pushed to main (GitHub Pages deploy): Aviator IQ shows Fifteen FAA exams and 945 Private Pilot questions across the home, about, ai-instructions, llms.txt and work pages. Checked live on oddlysunny.com (Fifteen present, Thirteen and 985 gone).

## 2026-11-14 FAA claims: exam count (branch faa-claims-2026-11, worktree, committed, NOT pushed; push to main = deploy)
- "Thirteen FAA exams" changed to "Fifteen" (Aviator IQ offers 15 live exams) in build.py, stories.py, generated pages (home, about, work/*, ai-instructions) and llms.txt; the exam list paragraph on /work/aviator-iq/ now names all 15.
- Private Pilot bank count fixed: /work/aviator-iq/ said 985, the real served bank is 945 (unique ids in app/data/generated/exams/private-pilot.json, identical to the app bundle; 15 exams sum to 15,731). Rebuilt with _build/build.py (needs Pillow; venv in scratchpad). Committed on branch, NOT pushed.
- NEXT STEP (owner): review, then push main to deploy.

## 2026-11-11 Logo menu + /brand + /ai-instructions + llms.txt (DEPLOYED, fd17b9e)
Live on oddlysunny.com. Logo right-click menu (copy logo, copy wordmark as SVG, brand guidelines), `/brand/`, `/ai-instructions/`, `/llms.txt`, `assets/brand/` files, footer links, sitemap. Next: optionally request indexing for /brand/ and /ai-instructions/ in Search Console; update `ai_page()`/`llms_txt()` in build.py (and AI_UPDATED) when products or store links change.

# STATUS

## 2026-11-09 LIVE: org schema (main 226af50, push to main is the deploy)
- Shared Organization @id https://oddlysunny.com/#organization, 3 sameAs, 7 subOrganization, WebSite publisher, used on every page. GitHub Pages build for 226af50 succeeded.
- Live: JSON-LD parses on /, /about/, /contact/, /sunny/ and 3 product pages; one Organization on each. legalName "Oddly Sunny LLC" stays on the parent entity (/ and /about/) by design: this site is the legal entity. Brand sites do not carry it. /, /about/, /contact/, /sitemap.xml 200. There is no /pricing/ page on this site and no checkout.
- Rollback: `git revert 226af50` and push main.
- Next step: owner purges Cloudflare for oddlysunny.com if it is proxied.

## 2026-10-08 site redesign, LIVE (commit e8818d8)
- Live at oddlysunny.com: home (full-screen floating-photo hero, portfolio showcase, method, personal section with looping video), 7 light story-style product pages (sticky links sidebar, screenshot stage with one-time auto-scroll, related products), /contact/ with a working form, favicon, OG images, structured data, sitemap, robots.
- Generated by `_build/build.py` (+ story copy in `_build/stories.py`). Contact form posts to Cloud Run service `oddlysunny-contact` (project dmv-iq, source in `_contact-service/`, Resend key in Secret Manager `oddlysunny-resend-key`).
- Rules: always "we"; no personal info; no em-dashes; no pricing on product pages; copy only promotes the portfolio and builds trust in the method.

## 2026-10-08 mobile fixes, LIVE (commit 36e5487)
- Phones (<=700px): hero photos moved clear of the headline (portraits above the logo, landscapes at the bottom); product page image is full width, square corners, taller, with a larger browser window. CSS is the last block in `assets/site.css`; CSS cache version now `?v=62`.
- Checked in a 390px frame in desktop Chrome only. Next step: look at the live site on a real phone (hero, one product page, the contact form).

## Open items
- `citizen-pass-terms/` and `dmv-iq-terms/` have uncommitted edits (Oddly Sunny Apps -> Oddly Sunny LLC). Not ours to publish without the owner's say; commit them when approved.
- Aviator IQ Play Store link: add to `PRODUCTS["aviator-iq"]["apps"]` in build.py when Google approves. iOS is live.
- Check wording: Citizen Pass UK shows "Coming 2027" on its own site; our page lists the Life in the UK test (180 questions) without a date. Airwaves IQ is "nine exams" per its live site (older notes said ten).
- Not verified: the live contact form was not test-submitted from oddlysunny.com; the looping video was not watched playing.
- Possible: outside US driving statistics for DMV IQ copy (only product-sourced numbers are used now).

## 2026-10-18 Sunny anti-hallucination story (committed, NOT pushed)
- Homepage Sunny card, /sunny/ (new H1, "The antidote to AI hallucinations" section with chatbot vs Sunny comparison, responsible AI intro, meta description) and DMV IQ story ("A coach that won't make up the rules" + pull quote). CSS `?v=80` (`.sn-vs` block at end of site.css).
- Claims match the engine (`~/Projects/sunny`: facts only from retrieved manual text, page cites, numbers checked and repaired). No competitor named; no "zero hallucinations" claim.
- Next step: owner review, then `git push` to deploy.

## 2026-10-18 Homepage "Why it's different" comparison (committed, NOT pushed)
- New `#different` section (paper scheme) between "Who we are" and the portfolio: Oddly Sunny vs "the old way", headline "Learning is stuck in the past. We built what comes next.", 6 rows from `COMPARE` in build.py, `.vs` CSS block at end of site.css (`?v=81`). Intro sub trimmed so it doesn't repeat the table. No unsourced "X years" claim. Checked desktop + 390px.
- Next step: owner approval on localhost, then `git push` (ships this and the Sunny copy together).

## 2026-10-18 Homepage redesign of comparison + "AI that studies with you" (committed, NOT pushed)
- `#different` restyled to match the site: cream scheme continuing "Who we are", ruled eyebrow, serif-italic row labels, old way muted, Oddly Sunny column as a dark green panel (`.vs-table`); stacks into cards with inline labels under 760px.
- New `#ai-tools` section under it: 3 callouts (Ask Sunny with page cite, Quiz generator, Study plan) = photo + HTML UI mock + gold button, `ai_cards()` in build.py, `.ai-*` CSS, crops in `assets/img/ai/` (ask.jpg is the library photo MIRRORED). CSS `?v=87`. Checked desktop + 390px.
- Next step: owner approval on localhost, then `git push`.

## 2026-10-18 Micro animations + hidden play (committed, NOT pushed)
- Site-wide (site.css "micro animations" block + site.js): auto-stagger of sibling reveals, eyebrow rules draw in, italic heading words blur-settle, photos ease out of zoom, button shine follows pointer + press, feat icons pop/lift, nav underline, comparison green panel rises + diamonds pop, AI callout screens act out (typing dots then answer, ticks pop, button shine, sparkle twinkle). Reduced-motion zeroes delays.
- "Personal by design" icons are hidden games (`data-play`): +1 lesson / Ready N% / +10 XP combo, confetti cells, achievement toast after all three.
- Study-plan photo now `ai/plan.jpg` = cp-dog MIRRORED. Method-section Sunny card shortened. CSS ?v=89, JS ?v=28.
- Next step: owner approval on localhost, then `git push`.

## 2026-10-18 later rounds (all committed, NOT pushed)
- Header: "Stories" menu (4 headline teasers from stories.py + icon row + All stories), Sunny nav link, "How we build", frosted header that tucks on scroll down. App icons in `assets/img/apps/` (from each app's iOS AppIcon 1024).
- Play section = playable games: Sign Match (real MUTCD signs copied from dmviq-website/public/signs to `assets/img/signs/`), scratch Flash Cards, Tinder-style Fact Check deck; hearts, progress, streak, XP, stars, best score (localStorage).
- /sunny: comparison in homepage table style (`compare_rows(SUNNY_VS, ...)`); demo replies embed quiz / course path / readiness cards (`SUNNY_WIDGET_CASES`, `sunny_widget()`); intro no longer claims "real, unedited" for every case.
- Method section rewritten to four checks. Motion toned down (no button glow, shine or loops).
- Next step: owner review on localhost, then `git push`.

## 2026-10-18 DEPLOYED (pushed to main)
- Everything above shipped: Sunny anti-hallucination story, Why it's different, AI callouts, playable games, How we build rewrite, /sunny cards, Stories header (light menu, active state, logo nudge, phone menu).
- Open: GA4 sessions/users not pulled (gcloud OAuth client blocked for the analytics scope; owner paused it). Method subhead uses owner copy with absolute claims ("without gaps", "absolute ... validity"), flagged, owner's call.
- Next step: look at the live site on a real phone (games: swipe, scratch, memory; phone menu).

## 2026-10-18 phone menu fix, DEPLOYED (e3c6c53)
- The frosted header (backdrop-filter) trapped the full-screen menu after scrolling; it is now dropped while the menu is open. New layout: logo, Sunny and How we build rows, brand icon grid (`.dd-list`), Say hello and email.
- Next step: check the menu and games on a real phone.

## 2026-10-19 phone menu email removed, LIVE (commit 6074818)
- Dropped the hello@oddlysunny.com link under "Say hello" in the header menu (it only showed on phones). CSS `?v=116`. Footer, CTA and /contact/ still show the address.

## 2026-10-19 homepage AI cards layout fix, LIVE
- Sunny tool cards: panel + gold button now in flow (card grows to fit, min-height 286px keeps the row even), button always overlaps the panel bottom. Fixes clipped text and the button covering content around 1000-1440px, and the detached button on 2-column widths. CSS `?v=117`. Checked at 1440, 1060, 900, 375.

## 2026-10-19 How we build copy, LIVE
- Owner copy for the "How we build" headline + subhead, the four CAPS cards and the Sunny banner (`sn-link`). Non-breaking hyphens in "pattern-matching" and "handbook-grounded". Copy contains absolute claims ("zero hallucinations", "every time", "proves functional mastery"); owner wrote it.

## 2026-10-19 enterprise repositioning, LOCAL ONLY (branch enterprise-positioning, NOT deployed)
- Homepage rebuilt per owner brief: corporate nav (shared header), hero + platform schematic + proof bar, legacy-vs-engine matrix, Sunny tool cards without lifestyle photos, four-pillar pipeline, Sunny Engine banner (glass avatar + real DL-7C cite), verticals + device mockup (new phone shots `assets/img/shots/*-m.jpg`), engagement UI mock, corporate closing, footer legal line. Inter replaces Sora. CSS `?v=120`.
- Corrected from the brief: citizen-pass.com (brief said citizenpass.com); cite badge uses a real Sunny citation instead of "USC Title 46 § 10.205".
- Waiting on owner: approve deploy; decide on unverified claims (zero-latency ingestion, industry-leading retention, 100%/0 proof stats, forget-curve scheduling, chapter+section+page on every explanation).
- 2026-10-19 later rounds (same branch, still local): corporate header (frosted bar, beacon, Partner / M&A CTA), full-viewport hero with learner photo collage + 2 glass badges, ingestion mesh moved to its own #platform section with the proof bar, pipeline video, verticals as photo tiles grouped by vertical, Sunny mascot follows the cursor (`.sn-mascot.follow`), generic contact closing. Claims audit pending owner decision (see chat): several hero/stat/pipeline claims are not supportable as written.

## 2026-10-19 enterprise homepage, DEPLOYED (merged enterprise-positioning into main)
- Homepage: floating-photo hero (serif white headline, single "Explore the engine" CTA with eased scroll), light architecture diagram section, legacy-vs-engine table, Sunny tool cards, verification pipeline with framed learner video + full-width Sunny banner, verticals as photo tiles grouped by vertical, engagement cards (forest panels, looping demos), closing "Modernizing how the world learns". White frosted header: Architecture / Verticals / Sunny AI / yellow Contact (shared by all pages).
- Claims rewritten to supportable ones (no zero-hallucination / 100% / psychometric / industry-leading / M&A). 3D Sunny tried and removed.
- Next: check the live homepage on a real phone; the learner video needs a range-capable server, so verify it plays on GitHub Pages.
- Later 2026-10-19 (DEPLOYED, fcec594): hero headline "Learning, reimagined with AI."; Sunny framed as a tool-using AI agent ("An AI agent, not a chatbot", "An AI tutor agent that looks things up before it answers", "One agent engine, many domains"), true per ~/Projects/sunny engine (tool loop + grounding guard); "Live on DMV IQ" removed (owner: a mistake); phone flow connectors on the architecture diagram.

## 2026-10-19 Engine diagram labels (LIVE, commit d00877d)
- Sources now plain language: Pilot rules and handbooks (FAA), Mariner licensing rules (U.S. Coast Guard), State driver handbooks (DMVs), State insurance laws (Insurance regulators). DMV IQ vertical = Driving.

## 2026-10-19 Engine hub process list (LIVE)
- Hub tag replaced by HUB_STEPS in build.py: Unify sources, Cross-reference rules, Verify every answer, Watch for new editions (cycling highlight). site.css v=164.

## 2026-10-19 Pro screenshots + copy, LIVE (beb2b6a)
- All 7 product page screenshots recaptured as Pro members with seeded progress (readiness ~72-74%, categories mixed). Insurance Pass now shows NJ Life & Health, Mariner IQ the 6-Pack OUPV Near Coastal exam page (the old hub pages had no progress UI). Shot URLs `?v=2`. Capture tool + configs in `_shots/`.
- Contact page intro + "We can help with" list rewritten; homepage SEO title/description match the hero; Sunny heading "An AI agent built for learners."
- Next step: none; recapture with `_shots/` when a site UI changes.

## 2026-10-19 Hero scroll-away effect (committed, NOT pushed)
- Hero people pool (owner 2026-10-19: drop cp-smile, study-library, cp-dog): study-desk, cp-denim, study-car, cp-blonde, study-laptop, cp-hoodie, study-woman, airwaves-man. study-desk/study-woman/cp-blonde/airwaves-man restored from before e8818d8; study-laptop + study-car from drive-iq-ca-website (exit-study-canada, our-method-hero). Note: `ai/ask.jpg` and `ai/plan.jpg` are mirrors of the dropped library/dog photos (not used on the current homepage).
- When the hero has emptied on the way down (70% through the effect, so no half-faded state to stop on), the page glides to the next section (no blank green screen). JS `?v=56`.
- Top menu is hidden while any of the green hero is on screen (`.hdr.in-hero`), slides in as the next section reaches the top. JS `?v=54`, CSS `?v=166`.
- Hero now PINS (`.hero-pin` wrapper, sticky `.hero`) for 80% of a viewport while the effect plays, then the page scrolls on; header logo takes over once the hero logo has faded. JS `?v=53`, CSS `?v=165`.
- Homepage hero: as you scroll down, the floating photos shrink, drift outward from the centre, blur and fade; the headline block blurs, fades and lifts. `site.js` "hero: on scroll down" block (standalone `translate`/`scale` so it never fights the `.in` swap transition); off under reduced motion. JS `?v=51`.
- Checked on desktop Chrome at localhost: effect runs, no console errors. Not checked on a real phone.
- Next step: owner review on localhost:8765, then `git push` to deploy.

## 2026-10-19 Drive IQ Canada page: Sunny shot + coach section (committed)
- New site shot: live driveiqcanada.com Ontario page with Sunny docked, a real production answer to "What's on my test?" (cites MTO + the handbook). `_shots/capture.mjs` gained `clicks` (click buttons by text, e.g. open Sunny and ask), `skipScroll`, and `captureBeyondViewport:false` (a clipped beyond-viewport capture drew the docked panel over the page). Shot URL `?v=3`.
- Story: "Practice that feels like play" + "A coach that answers from your province's handbook" (claims match driveiqcanada.com's own Sunny copy). `games_block(p)` is per product (`GAME_SETS`); Drive IQ CA's block renders only once `assets/img/games/drive-iq-canada/` has challenges.jpg + 5 clips.
- Copy says Sunny works "on the website and in the app": true once app 1.1.0 (Sunny) is live in the stores.
- Next step: add the Canada app captures (Challenges screen + 5 game clips, being made from a screenshot-mode port on drive-iq-canada-app branch `app-shots`), rebuild, push.

## 2026-10-19 Hero photo set v2 (owner-supplied), DEPLOYED
- Hero photos are owner-supplied studio shots: 5 headshots `hs-*` (curls, wink, bangs, laugh [mirrored], glasses; owner dropped the blonde one) and 3 product shots `pr-*` (tablet on chair, phone progress [cropped tight], tablet course). All toned down from the originals (saturation 0.74, contrast 0.86, lifted shadows); no blur baked in (owner tried and dropped a dreamy motion-blur look and a random blur flicker).
- `hero_floats()`: products only in slots f4 (right middle; top right on phones) and f6 (bottom left), so 2 of 3 are always visible and never on one row; product swaps crossfade (`cross()` in site.js) so a product slot is never empty. All slots square.
- Effects: subtle 3D pointer tilt per photo (site.js "photos follow the pointer", max ~3deg, mouse only, waits for the entrance), hover zoom + tilt + glow (CSS "hero photo hover"); `.hero .copy` is pointer-events:none except its links/mark so photos receive hover. JS `?v=68`, CSS `?v=176`.
- Old wall photos (study-*, cp-*, airwaves-man, b-*) are no longer used by the hero; files kept.

## 2026-10-19 Homepage brand pass (committed, NOT pushed)
- Type: every `h2.h2` is the hero serif (Newsreader) with the italic accent in the same family; feature/card titles serif; comparison row labels upright; headings `text-wrap:balance`.
- Eyebrows + vertical group labels lead with the gold diamond; one text-link style (`.ai-more`); light sections are warm paper (#FCFBF8 / #F5F3ED), not white.
- Icons: brand set in `ICONS` (forest stroke + gold `.ac` accent): plane/anchor/wheel/scales (sources), ingest/adapt/verify/gauge/cells (comparison), quote/blind/blueprint/pattern (verification). One icon tile style.
- Platform figure rebuilt as `flow()` (`.fl-*` CSS, old `schematic()`/mesh markup removed): warm-paper plate, typeset sources, forest engine card with the real brand mark + numbered steps, app icons; "+" lines name USCIS/IRCC/FCC/provincial agencies and Citizen Pass/Drive IQ Canada/Airwaves IQ (owner: no counts); footer "Blind-checked answer keys / Page-level citations / Edition monitoring". 6s motion cycle: glints along curves, diamond pulses, engine sheen + cell pulses + active-step bar. Phones: one gold rail.
- AI agent cards: photos replaced by graded studio-colour backdrops (teal/coral/olive from the hero headshots, grain, drifting light); demos loop while on screen (site.js "AI cards", quiz topic changes each round).
- Section order (owner OK 2026-10-19): hero, platform figure, verticals (proof), Sunny AI cards, verification (its trailing Sunny card removed: Sunny was pitched twice), engagement, legacy-vs-engine table as the recap, closing. Schemes re-alternated (ai-tools soft, expertise white).
- CSS `?v=192`, JS `?v=69`. Checked desktop + 390px.
- Next step: owner OK to push.

## 2026-10-19 Drive IQ Canada app captures: PAUSED (owner)
- A screenshot-mode port lives on drive-iq-canada-app branch `app-shots` (worktree `~/Projects/.worktrees/drive-iq-canada-app--shots`, last commit is a WIP; never merged to main). It produced 16 UNREVIEWED files in `~/Projects/.worktrees/drive-iq-canada-app--shots/marketing-captures/` (challenges.jpg + sprint/fact/flash/match/numbers .jpg/.mp4/.webm).
- To ship: look at every file, then copy to `assets/img/games/drive-iq-canada/` and rebuild; `games_block()` renders the Drive IQ CA games section automatically once `challenges.jpg` is there. Merging `app-shots` is the app owner's call (the 1.1.0 store screenshot plan also wants a screenshot mode).

## 2026-10-19 mobile engine-card sheen fix, LIVE (commit 508d208)
- Phones: the gold sheen on the "Oddly Sunny Engine" card ran as a strip across the top because the mobile connector line reused `.fl-hub::before` (the sheen layer). Connector moved to `.fl-hub::after`; CSS `?v=193`. Checked at 390px in headless Chrome. Next step: none.

## 2026-10-26 Sunny section on product pages (local, NOT committed or pushed)
- Homepage eyebrow now "Proven horizontal expansion".
- New `("sunny", dict(...))` story block in `_build/stories.py`, rendered by `sunny_block()` in build.py (CSS `.sh-*`, `?v=194`). On DMV IQ, Drive IQ Canada, Aviator IQ, Insurance Pass, Airwaves IQ and Mariner IQ. Each has one editorial link to /sunny/. Citizen Pass deliberately has none (Sunny is not rolled out there).
- Build needs Pillow: use a venv (`python3 -m venv`, `pip install pillow`).
- Next step: owner review, then commit and push `main`. Mariner IQ copy assumes Sunny launches there today.
- 2026-10-26 later (local, not pushed): product page H1s and SEO titles now lead with "AI coach" plus the vertical's search terms. The Sunny section shows one or two real replies in the /sunny chat window (`sunny_window()`, transcripts from `sunny_examples.json`; card examples are labeled as examples; Insurance Pass has only a written example card in `CUSTOM_SUNNY_CASES`). CSS `?v=195`.
- Open: footer line "Proprietary Learning Infrastructure" (build.py footer) and the org schema description; owner asked for a better lead SEO term. Site rule: never mention M&A on the page.
- 2026-10-26 (local, NOT pushed): new /about/ (about_page() in build.py: stats bar, content engine, AI layer, products, Sunny link) and static /terms/ (hand-written like /privacy/, NOT generated; DRAFT, needs lawyer review before push; governing law NJ to match Privacy). Footer: "AI EdTech for licensing and certification exam prep", About and Terms links; header nav About; org schema updated; sitemap has both. CSS ?v=197.
- Next step: owner review on localhost:8765, lawyer look at /terms/, then commit and push main.
- 2026-10-26 (local, NOT pushed): /privacy/, /terms/, /cookie-settings/ are now generated from `_build/legal/*.html` fragments via `legal_page()` (site header/footer, paper scheme, CSS `.lg-*`); the cookie page hides the consent banner. Edit legal copy in the fragments, not the output. Terms no longer mentions the DMV IQ / Citizen Pass terms. About stats bar removed. Closing line on `.closing .body` is one line on desktop. CSS `?v=200`.

## 2026-11-01 logos
DMV IQ and Drive IQ CA icons (assets/img/apps) swapped to the new cloud + two-dot logo; DMV IQ and Drive IQ CA product shots recaptured from the live sites (_shots). Cache-bust: apps ?v=2, shots ?v=4. Regenerating via build.py also rewrites privacy/terms/cookie-settings css version; those were reverted, not committed.

## 2026-11-02 iOS store links (committed, NOT pushed)
- Insurance Pass (iOS, App Store id6821364029) and Airwaves IQ (iOS, id6820995050) added to `apps` in `_build/build.py`; pages regenerated (`/usr/bin/python3 _build/build.py`: Homebrew pythons lack Pillow). The Insurance Pass "Web only for now" note is gone; platform chips on the home, about and related-product cards now read "iOS, Web" (Insurance Pass) and "iOS, Android, Web" (Airwaves IQ). CLAUDE.md store-link note updated.
- Next step: push `main` to deploy (GitHub Pages), then check work/insurance-pass/ and work/airwaves-iq/ show the App Store badge.

## 2026-11-03 Insurance Pass Android live: Google Play link added
- `_build/build.py`: Insurance Pass `apps` now has the Google Play link (https://play.google.com/store/apps/details?id=com.oddlysunny.insurance_pass) next to the App Store link; regenerated (the product page badge, JSON-LD operatingSystem "iOS, Android, Web", and the "iOS, Android, Web" chip on every card). Build needs Pillow: `/usr/bin/python3 _build/build.py` (Homebrew python3 lacks it).
- Deployed by pushing `main`. Next: none.

## 2026-11-09 Org schema (branch org-schema-2026-11, committed, NOT pushed)
- `_build/build.py`: Organization `@id` `https://oddlysunny.com/#organization` on home, /about/ and all 7 /work/ publishers; sameAs (LinkedIn, X, Facebook); subOrganization to the 7 brand `#organization` IDs; WebSite publisher; ContactPage + WebPage + breadcrumbs on /contact/ and /sunny/; Insurance Pass URL now the non-www host.
- Next step: owner review, then merge to main and push (push deploys).

## 2026-11-11 Stacked logo on /brand/
- New "Stacked logo" section (color, color on dark, white, black; SVG + PNG) in `brand/index.html`; assets `assets/brand/stacked-*`; `.bg-grid4` in `assets/site.css`; cache-bust site.css ?v=214 (build.py + 17 pages). Stacked files now generated by `_build/brand_assets.py` (rerun reproduces logo and wordmark byte-identical; needs fonttools venv + Inter variable TTF).
- Deployed by pushing `main`. Next: none.
