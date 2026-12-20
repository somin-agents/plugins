---
name: "somin-strategy-and-tactical-insights"
description: "Builds a published Strategy, Tactical and Calendar dashboard for a brand against its competitors from SOMIN data: offers, launches, territories, whitespace, SOMIN personas and tensions, insight chains inside every direction the brand uses, propositions, moments and a content calendar with a creative concept in every slot. Requires the SOMIN connector. Creative concepts are Claude-written copy plus schematic visuals. Use for a competitor pulse, strategy and tactical dashboard, competitor ads and audience read, or 'what should we post' plan."
---

# SOMIN Strategy and Tactical Insights dashboard

One published dashboard per engagement, opening on a **How it works** screen, with three tabs:

- **Tactical**: where the brand stands, paid activity, offers and launches — what competitors do now.
- **Strategy**: territories, audience (SOMIN personas and tensions), pillars, insight chains, value proposition and creative concepts — what the brand should stand for.
- **Calendar**: a 12-week content plan with a creative concept in every slot, each built on a SOMIN moment and proposition.

Everything is counted from real SOMIN posts and ads, and every number opens the posts behind it. Never stop because an optional layer is missing: build the smaller version and say what was left out.

## 0. Connections

1. **SOMIN is required.** Load the SOMIN tools with ToolSearch (`+somin workspaces-list`) and call `workspaces-list`. If none load, or the call fails with an authentication error, stop and tell the user this skill needs the SOMIN connector (https://cloud.somin.ai/mcp) connected and signed in. Never build any part from web search, memory or general knowledge.
2. **No scraping.** Never drive a browser to read ad libraries, social platforms, search or listening tools in place of SOMIN data. The only non-SOMIN source is first-party brand and competitor websites (optional Website channel), fetched page by page.

## 1. Check, then ask what to build

1. **Settle the scope** from the prompt and `workspaces-list` / `profiles-list`: brand, competitors, markets, niche, window. Defaults: the workspace's brand profile is the brand and its other brand profiles are competitors; every market with a brand workspace (a creator workspace is matched to its market, never counted as one); the brand's own category as its content shows it; the last 6 full months with the last 90 days as the default view.
2. **Check what is possible** (read only): paid (`posts-aggregate`, `source: ADS_LIBRARY`) and organic (`source: PAGES`) counts per profile; monthly coverage per profile and channel; creator workspaces; existing studies, stories, products, propositions and moments; whether the brand and competitor websites open.
3. **Ask once** (AskUserQuestion, multi-select), offering only what the check found possible, each label naming what was found, defaults marked "(Recommended)":
   - **Evidence**: competitor websites · creator panel · head-to-head rival tabs (when the prompt names rivals).
   - **Strategy**: SOMIN audience layer (studies, characters, angles, stories; writes to the workspace) · products, propositions and moments (writes to the workspace) · client lens (their measurement framework, priority platforms and audiences, demand-space names, regulatory limits) when the prompt or a project doc gives them.
   - **Creative**: schematic concepts (always) · reel animatics for the reel concepts · predicted scoring of the brand's own finished creatives when the user supplies them (uploads them to SOMIN as owned content; nothing is posted to social networks).
   - **Deliverables**: briefing deck (`somin-brand-deck`) · captioned walkthrough video · methodology document.
   In the same call, ask only for what's needed: the video's length and caption languages (when the video is offered), brand facts the value proposition needs (real fees, promo codes, CTAs, and what the brand does NOT offer). Ticking an option that writes to SOMIN is the go-ahead for it. If the prompt already says what to build, skip the question. Unattended runs build the recommended set with no uploads.
4. State the chosen build in one line before starting (e.g. "UK only, organic + paid, no creators, schematic concepts"). Missing pieces: no paid → organic-only build; a brand with no organic posts → "paid only", never zero; a channel that starts mid-window → excluded from like-for-like trends and named in Sources; no creator panel → two-cohort build where the strongest whitespace claim is "possible opportunity, unverified".

## 2. Brand look and conventions, measured from the organic timeline

- **Palette**: pull recent organic posts (`posts-search`, `sortBy: date`, last 90 days, widen in steps if thin), download thumbnails from `creatives[].images[].url`, flatten transparency onto white and sample the dominant colours.
- **On-image word band**: OCR the designed creatives (confidence 70+, at least 4 words, brand-lockup words excluded); record the median and band. Every concept headline sits in it.
- **Copy style**: caption length, real recurring CTAs (organic and paid kept apart), hashtag and emoji habits, dominant format, tone words from `concepts-search` TONES.
- **Service constraints**: what the brand does not offer, so no concept implies it.
- Record sample size and window and disclose them in Sources. A dedicated `<brand>-brand-guideline` skill, if one exists, covers only what the timeline cannot show (type, wordmark). With no organic posts, sample ads and say so.

**Theme.** Derive the dashboard theme from that palette: the brand's most saturated recurring colour as the accent (darkened for text until it reaches 4.5:1 on white), light tints for chips and background, near-black ink pulled toward the accent hue, one contrasting highlight hue, and a fixed set of muted series colours for competitors and creators (the brand always draws in the accent, and each brand keeps its colour everywhere). One display and one body font matched to the tone words. Light and dark modes, both contrast-checked.

## 3. Dashboard form

**Top bar**: brand and title; market switcher (hidden with one market); Tactical | Strategy | Calendar; period switch (last 90 days | full window); pillar filter; channel switcher (paid and organic chips per platform with counts); audience switcher (everyone, the client's priority audience, the biggest SOMIN audience groups); a SOMIN concept filter; a "How it works" button; a one-line coverage note.

**Opening screen**: four counted numbers (brands and creators, posts and ads, concepts tagged per item, chains built); how the data flows (Collect → Understand → Connect → Act) using this run's real examples; one tile per tab. Facts about this run only. "Proceed to the dashboard" or Escape closes it and the top-bar button reopens it; loading with `?nointro` skips it for QA. The page ends with a Sources and scope panel.

**Each tab tells one story in numbered parts**; drop any section its data cannot fill, and never show the same analytic twice.

- **Tactical.** (1) Where the brand stands: share of voice, share of paid ad-days and ads live, share of engagement, share of its pillars, with the monthly trend and how engagement is measured (reactions + comments + shares per platform; plays not counted). (2) Paid: channels, ad-days, ads live over time, new-ad spikes. (3) What brands say and offer: customer needs, incentive types, offers (discount sizes read from copy, fixed vs % off, an offer ledger), offers and products by advertiser, the client's regulatory lens. (4) What changed and launched: last-90-days changes, a launch radar with first-seen dates, latest competitor moves.
- **Strategy.** (1) Territories and open lanes: the cohort read with an "Audience tension" column, trending whitespace, and a gap view ("what competitors say that the brand doesn't", one row per concept value, each opening its posts). (2) Audience: who we are talking to (section 4A). (3) Where to play: three selected pillars, each with its insight chains, then the deep dive (4B). (4) What to make: value proposition from SOMIN propositions (name + tagline, real facts only) and creative concepts per pillar.
- **Calendar.** Mon–Sun weeks for 12 weeks from the Monday after the build, SOMIN moments marked. Each post shows its concept (schematic, or the user's finished creative when supplied), funnel stage, pillar, hook, CTA on BOFU and channel; a click opens its SOMIN rationale (chain, moment, proposition), caption, visual idea and production brief. On a phone it becomes a list.
- **Head-to-head tabs** (when ticked): the brand vs one named rival.

**Decided automatically**: 6–10 pillars from the brand's own posts and ads (product lines, campaigns, audiences, `concepts-search` themes), each with one SOMIN filter checked on a sample (at least 80% of matched items truly on the pillar; merge or drop any under about 2% of items). Two to six computed chips per section, each landing on a real row, cell or card, numbered, with a "Next insight · n of N" button that steps through them (it also drives the walkthrough video). Insight chains: one per pillar lane with a signal (up to about 9 per market), each running **Signal** (counted, linked to posts) → **Insight** (persona, tension, one verbatim quote, angle, story) → **Opportunity** (the verdict) → **What to build** (TOFU, MOFU, BOFU concepts with reference posts).

## 4. Build

Save every SOMIN result to JSON files, compute every figure with code written for the run (never by hand in chat), and publish one self-contained page: the session's dashboard artifact type when offered, otherwise a single HTML artifact.

- **Tactical reads from SOMIN concept breakdowns.** Offers and promotions from `posts-aggregate` with `breakdown: PERKS_INCENTIVE`; territories and needs from `TOPIC_CATEGORY`, `CUSTOMER_NEED` and `TACTICAL_BRAND`; products from `MAIN_PRODUCT`; tone from `TONES`. Per profile and month, paid and organic kept apart. A launch is an offer or product value first seen in the window.
- **Harvest** month by month per profile (`PAGES`, plus `ADS_LIBRARY` when paid exists), always with explicit `profileIds`. Check each profile's total against `posts-aggregate` and re-pull any more than 2% short. Placeholder ad dates stay for content but are excluded from ad-day counts.
- **Cohorts kept apart on every chart**: brand, competitors, creators. Creators are never counted as competitors. Shares are of each cohort's own niche items; a month with no content shows a dot, not 0%.
- **Framing**: SOMIN describes what was published and for whom. Never write "audience demand" or "what consumers want"; only engagement reflects people's response, and only as volume.
- **A source line under every figure** linking the SOMIN workspace (and the website page for Website items).

### 4A. Audience layer (per market; only when ticked)

1. **Studies.** Split the window into trend windows (default three two-month windows) plus one last-90-days study. Call `studies-create` per window with `profileIds` [brand, ...competitors] and `generationOptions` [{reportType: "persona", minClusters: 3}, {reportType: "tensions", minClusters: 4}] (or the schema's `pain_points`). Add last-90-days cohort studies (brand only, competitors only, creators when present). Fire in parallel; read all with one `studies-get` after about 90 seconds; retry an unfinished study once. Flag themes under about 10 posts as thin.
2. **Trends and whitespace** on the tensions with `trend-analysis` (including its prior-year pass) and `whitespace-analysis`; map each tension to its pillar.
3. **Insight creation** for each selected pillar with `insight-creation-brand` on the best-fitting persona × tension (characters, angles, stories). Break pillar ties in favour of RISING, EMERGING or WHITESPACE tensions.
4. **Chains** quote the persona, tension, one verbatim quote, angle and story, with the sample size and links to the study (`cloud.somin.ai/app/a/{ws}/studies/{id}`) and story (`cloud.somin.ai/app/inspire/insights/story/{id}`). A lane with no matching tension says so; it never borrows one. Add a "Who we are talking to" section with one card per persona.
5. If the layer can't run, build data-led chains marked "No SOMIN study covers this market yet" and list the gap in Sources.

Never copy anything from one market to another.

### 4B. Deep dive inside every communication direction (mandatory)

Take the brand's own recurring communication directions (normally 4–6). For each: collect its items (80% precision on a sample of 25); split it into 4–6 sub-themes; read whitespace (brand vs competitors vs creators, cohorts under 20 items marked thin) and monthly trend inside the direction; keep at least three sub-directions, ranked on verdict, trend and paid evidence, and list what was set aside. Each sub-direction gets its own chain (persona, tension, verbatim quote, angle, story, proposition — never the same tension, angle and story twice) and concepts (at least one TOFU, MOFU, BOFU and one reel concept with its first line inside one second and under 10 seconds). Every concept shows "Why run this": the direction's verdict and trend, the SOMIN insight with sample size, and the paid evidence (or "No ad on this idea yet").

### 4C. Own ad-account results (only through the user's own connected ad-account connector)

Read only, sales or lead campaigns only: a concept matrix (CTR, CR, CPC, CPM, CPA per SOMIN concept value) with Helps / Leans / Hurts verdicts, a false-discovery correction and no verdict on fewer than 3 expected results. It's a screen, not an experiment. Never create, edit, publish or pause anything.

### 4D. Products, propositions and moments (per market; when ticked)

`products-list`, and `product-create` per product line from the brand facts if missing; `propositions-create` from that market's stories × focus dimensions (singular `promotion`); `moments-create` per persona × tension across moment types, enough for the calendar (`moment-generation`); then the 12-week calendar with `content-calendar-build`. Show propositions by real name and tagline, never as a bare ID.

### 4E. Creative concepts

Follow `creative-concepts`. Every concept comes from the pillar's chain, the slot's moment and proposition, and the brand facts and service constraints: a hook of 7 words or fewer inside the word band, a caption in the brand's style, a real CTA on BOFU, a format and a visual idea, in each market's language. Schematics are labelled "Schematic"; when reel animatics were ticked, each reel concept also gets its animatic, playable from its card. **Scoring** (only when ticked, only for the brand's own finished creatives): upload with `posts-upload`, read the predicted clickability from `posts-search` once it arrives, and flag "Top performer potential" only when the class is ABOVE_AVERAGE and the probability is ≥ 0.80. Never score schematics; call scores predictions.

## 5. Label rules (fixed, checked in this order)

**Share bands**: LOW under 5%, MEDIUM 5–20%, HIGH 20% or more.

**Six-month trend** from monthly shares (e = mean of the first 3 months, l = mean of the last 3, last = final month, pk = max of the last 3):
- SINGLE-SHOT: one month holds more than half of all activity.
- DECAYED: e at least 2% and l under 0.5%.
- If l ≥ 1.5 × e and l ≥ 1%: "up" when last ≥ pk / 2 and (last ≥ 1.2 × e, or ≥ 0.5% when e was under 0.5%). Up: EMERGING if e < 0.5%, else RISING. Not up: PEAKED.
- FALLING: l ≤ 0.67 × e and last ≤ 0.8 × e, or e ≥ 2% and last ≤ e / 3.
- Otherwise SUSTAINED.
Lane trends come from competitors only; territory trend words from the creator panel when it exists.

**Verdict** (brand vs competitors, first match wins): Leading (brand ≥ MEDIUM and ≥ 1.5 × competitors) · Hygiene (both ≥ MEDIUM) · Crowded (competitors HIGH) · Opportunity (competitors LOW and RISING or EMERGING) · Neutral.

Write a label audit that re-derives every trend and verdict from the data and fails on any mismatch, for every market, tab and switch state.

## 6. Optional deliverables

- **Briefing deck**: `somin-brand-deck`, reusing this run's studies, chains, propositions, moments, calendar and concepts.
- **Walkthrough video** (default about 3 minutes per market, or the length the user asked for). Write the script first, one line per chip, and cut any line that no chip or figure on screen backs. Open on the How it works screen, then record the published page at 1920×1080 with the session's own tools (a headless browser and a video encoder), pressing "Next insight" in time with the script, one clip per scene, then join the clips. Burn the script in as on-screen captions, one caption track per requested language, translated from the same script. Deliver an MP4 per market and language, plus a copy under 10 MB (720p, about 15 fps) for email. Before delivering, watch stills from each scene: every caption matches the chip or figure on screen at that moment.
- **Methodology document**: this run's counts, the steps, the label rules with this brand's examples, the pillars with story links, how concepts were made. Check every number against the build files.

## 7. QA, publish, hand over

1. Run the label audit, a sort test, a period test, a switch test (every market × tab × channel × audience renders) and a desktop + phone render check; look at the screenshots.
2. **Deep-dive gate**: every direction has at least three sub-directions, each with its own whitespace, trend, persona, tension, angle, story and concepts including a reel; no story or hook repeats; every concept names its SOMIN source and has all three "Why run this" reasons; every calendar slot has a concept; every study and story link opens the right record; every quote appears word for word in its study.
3. If the video was ticked, re-record any scene whose figures changed after a fix.
4. Publish as an artifact. Ask before republishing a dashboard that is already shared publicly.
5. Hand over with the build line, three or four findings each tied to a card, and the caveats (late paid tracking, thin territories, layers not possible or not ticked).

## Non-negotiables

- Only SOMIN data, plus first-party website pages when that channel is on. Missing data is shown as missing or left off and listed in the hand-over; never filled with an invented number.
- Nothing is created in SOMIN or uploaded before the user ticks it. Unattended runs never upload.
- Never publish without the deep dive. Every number opens its posts. Quotes come word for word from SOMIN studies.
- Value proposition, offers and CTAs use only facts the brand or the user supplied.
- Never enter passwords, never scrape platforms with a browser, and never create, edit, publish or pause ads or anything that spends money.
