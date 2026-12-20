---
name: "somin-strategy-and-tactical-insights"
description: "Builds a published Strategy, Tactical and Calendar dashboard for a brand against its competitors from SOMIN data: offers, launches, territories, whitespace, SOMIN personas and tensions, insight chains inside every direction the brand uses, propositions, moments and a content calendar with a creative concept in every slot. Requires the SOMIN connector. Creative concepts are Claude-written copy plus schematic visuals. Use for a competitor pulse, strategy and tactical dashboard, competitor ads and audience read, or 'what should we post' plan."
---

# SOMIN Strategy and Tactical Insights dashboard

Builds one published dashboard per engagement for any brand, opening on a **How it works** screen, with three tabs:

- **Tactical**: where the brand stands, paid activity, offers and launches. What competitors do now.
- **Strategy**: territories, audience (SOMIN personas and tensions), pillars, insight chains, value proposition and creative concepts. What the brand should stand for.
- **Calendar**: the content plan with a creative concept in every slot, each built on a SOMIN moment and proposition.

Everything is counted from real SOMIN posts and ads, and every number opens the posts behind it. The run adapts to what is available: never stop because an optional layer is missing; build the smaller version and say what was left out.

**Check, then ask what to build; decide the rest.** The run prompt wins wherever it says something. The skill first checks what is possible (read only), offers the possible layers and deliverables as checkboxes, and builds what the user ticks (section 1). Everything else (colours, fonts, pillars, section mix, chips, creative volume, default view) is decided automatically (sections 1 and 3A) and stated in the build line and the Sources panel so the user can override it next time.

## 0. Connections (run first, every time)

1. **SOMIN is required.** Load the SOMIN connector's tools with ToolSearch (`+somin workspaces-list`) and call `workspaces-list`. If no SOMIN tool loads, or the call fails with an authentication error, **stop**. Do not build any part of the dashboard from web search, memory or general knowledge. Tell the user in plain words that this skill runs on SOMIN data and needs the SOMIN connector (https://cloud.somin.ai/mcp) connected and signed in, then wait.
2. **No scraping.** Never drive a browser to read ad libraries, social platforms, search tools or listening tools as a substitute for SOMIN data. The only non-SOMIN source is first-party brand and competitor websites (optional Website channel), fetched page by page.

## 1. Check, then ask what to build (every run)

**1a. Settle the scope.** Read the run prompt and any attached project docs. Call `workspaces-list` and `profiles-list`. Settle brand, competitors, markets, niche and window (items 1–4 below) from the prompt and the data. Retry a timed-out call once.

**1b. Check what is possible** (read only; nothing is created or uploaded). Run every check in the section 2 table, in parallel where possible: paid and organic counts per profile, creator workspaces, existing studies, stories, products, propositions and moments.

**1c. Ask what to build.** One AskUserQuestion, `multiSelect: true` on every question:
- the title or first description states the scope found: brand, competitors, markets, window;
- options are only the layers and deliverables the check found possible, each label naming what was found (e.g. "SOMIN studies: none yet, creates about 10 per market", "Score your own creatives: 12 supplied"); defaults are marked "(Recommended)";
- each question's description names what is not possible and why.

Group the options so each question holds 2–4:
1. **Evidence layers**: competitor websites · creator panel · head-to-head rival tabs.
2. **Strategy**: SOMIN audience layer (studies, characters, angles, stories; writes to the workspaces) · SOMIN products, propositions and moments (writes to the workspaces) · client lens sections.
3. **Creative**: schematic concepts (always possible) · predicted scoring of the brand's own creative images when the user supplies them (uploads them to SOMIN as owned content; nothing is posted to social networks).
4. **Deliverables**: briefing deck (`somin-brand-deck`) · captioned walkthrough video · methodology document.

Ticking an option that writes to the user's SOMIN workspaces is the go-ahead for it. In the same call, ask as text questions only what is needed: the video's length and languages (when offered), brand facts the value proposition needs and the content does not show (item 8), and the brand or a market when neither the prompt nor the workspaces show it.

If the run prompt already says what to build, skip the question, build that, and still state what the check found impossible. In an unattended run, build the recommended set (no uploads) and say so at the top.

**1d. Defaults:**
1. **Brand and competitors**: the workspace's brand profile is the brand and every other brand profile in that workspace is a competitor.
2. **Markets**: every market that has a brand workspace; a creator workspace is matched to its market, never counted as a market of its own. One market is fine: no market switcher.
3. **Niche**: the brand's own category as its content shows it; set aside content clearly outside it and, when a narrower sub-scope is meaningful, add the scope switch from section 3A.
4. **Window**: the last 6 full months, with the last 90 days as the default view.
5. **Creator panel**: any SOMIN workspace of creators for the same audience that `workspaces-list` shows; otherwise skip it.
6. **Creative concepts**: schematic concepts for every selected pillar and calendar slot (Recommended).
7. **Deliverables**: dashboard only.
8. **Brand facts for the value proposition**: real fees, promo codes, CTAs and anything the brand does NOT offer. Use only what the user or the brand's own content states.
9. **SOMIN audience layer** (section 4A): Recommended. Writes new objects into the user's SOMIN workspaces, so create nothing unless it is ticked. When studies and stories already exist, offer "Reuse the existing studies" as its own option.
10. **SOMIN products, propositions and moments** (section 4D): Recommended with the audience layer; they feed the value proposition and the Calendar tab.
11. **Channels**: every channel SOMIN collects for the workspaces. The client's priority platforms become a channel preset.
12. **Websites**: the brand's and competitors' own sites through the Website channel, recommended (the page's Website tick box starts off).
13. **Client lens**: when the prompt or a project doc gives the client's priorities, offer them: their measurement framework (e.g. earned, shared, owned and paid), priority platforms and audience, their own names for demand spaces, and regulatory limits (e.g. no product in ads for a restricted category).
14. **Head-to-head rivals**: offered when the prompt names one or two main rivals; one tab per rival.
15. **Page mode**: audit (default) shows a one-line coverage note under the filters and lists gaps in Sources. Demo: no missing-data claims on the page; drop empty rows rather than label them; keep every caveat in Sources and the hand-over. Never invent a number in either mode.

## 2. The check: what is possible, and what each answer leaves out

| Check | How | If missing |
|---|---|---|
| Paid ads | `posts-aggregate` with `source: ADS_LIBRARY` per profile over the window | No paid anywhere: organic-only build. Drop ad-days, new-ad spikes, paid share and channel split. If only some brands have ads, keep paid and mark the others "no ads seen". |
| Organic posts | `posts-aggregate` with `source: PAGES` | A brand with none is shown as "paid only", never as zero. |
| Coverage per profile | Monthly `posts-aggregate` per profile and channel | A channel whose counts start mid-window is excluded from like-for-like trends and named in Sources. |
| Creator panel | A creator workspace for the market | Two-cohort build (brand vs competitors). Strongest whitespace claim: "possible opportunity, unverified". |
| Markets | From item 2 | One market: no "all markets" view, no cross-market comparisons. |
| SOMIN audience layer | `studies-create` available in each market workspace | Data-led chains only: each chain's Insight step says "No SOMIN study covers this market yet". |
| Products, propositions, moments | `products-list`, `propositions-list`, `moments-list`; create tools available | Value proposition from brand facts only; Calendar slots built from chains without SOMIN moments, labelled so. |
| Websites | The brand's and competitors' main sites open with WebFetch | Not offered. |

After the answer, state the chosen build in one line before starting (e.g. "UK only, organic + paid, no creators, schematic concepts").

## 3. Brand guideline inferred from the organic timeline (default look)

This is the default for the dashboard theme, the creative concepts and any deck. Measure it; do not guess.

- **Palette**: pull the brand's recent organic posts (`posts-search`, `sortBy: date`, last 90 days, widen in steps if thin), download thumbnails from `creatives[].images[].url`, flatten transparency onto white, and pixel-sample the dominant colours. Cross-check with the logo if the user attached one.
- **On-image word band**: OCR the designed creatives (confidence 70+, at least 4 words, brand-lockup words excluded) and record the median and band. Every concept headline must sit in this band.
- **Copy style**: caption length, real recurring CTAs (organic and paid kept separate), hashtag and emoji habits, dominant format, tone words from `concepts-search` TONES.
- **Service constraints**: what the brand does not offer (item 8), so no concept implies it.
- Record the sample size and window, and disclose "inferred from N organic posts" in the Sources panel. If a dedicated `<brand>-brand-guideline` skill exists, use it only for what the timeline cannot show (type, wordmark construction).
- If the brand has no organic posts, sample its ads instead and say so.

## 3A. Dashboard form and automatic theme

Every run builds this form. Change it only where the run prompt asks.

**Theme tokens, derived from the section 3 palette:**
- `--accent`: the brand's most saturated recurring colour. Bars, the brand's own series, the active tab.
- `--accent-ink`: the accent darkened in the same hue until it reaches 4.5:1 on white. All accent-coloured text.
- `--accent-soft`, `--accent-soft2`: about 10% and 30% tints, for chips and selected rows.
- `--bg`: a 3–4% tint of the accent; `--surface`: white; `--line`: a 15% tint.
- `--ink`, `--ink2`, `--ink3`: the brand's darkest colour, or near-black pulled toward the accent hue, plus two lighter steps. ink and ink2 must pass 4.5:1; ink3 is for labels only and must pass 3:1.
- `--hi`, `--hi-soft`: one highlight hue roughly opposite the accent, for chip targets, outlines and "new" markers.
- `--alert`: the brand's own red if it has one, else #C8102E.
- `--on-accent`: ink or white, whichever contrasts more with the accent.
- **Series colours**: the brand always draws in the accent. Competitors and creators get a fixed set of muted hues that excludes the accent hue. Each brand keeps the same colour on every chart, tab and market.
- **Fonts**: one display and one body font from Google Fonts, matched to the brand's tone words. Heritage, food and family brands take a soft serif display; tech, finance and mobility brands take a geometric sans.
- **Dark mode** is derived from the same tokens. Check contrast on every text token pair and fix any failure before QA. List the token table and "theme inferred from N organic posts" in the Sources panel.

**Page chrome.** A sticky top bar holds: the brand name and the dashboard title; a market switcher (hidden with one market); Tactical | Strategy | Calendar tabs; a period switch (last 90 days | full window); a pillar filter; a scope switch when the niche has a meaningful sub-scope; filter chips for products / services and incentive types; a **How it works** button that reopens the opening screen; a **channel switcher** (Paid and Organic chips per platform, each with its post count, plus the client's channel preset; every number recomputes); an **audience switcher** (Everyone, the client's priority audience and the four biggest SOMIN audience groups); a **SOMIN concept filter** (dimension, then value); **cohort panels** when competitors fall into groups; a one-line **coverage note** (audit mode only); pillar names editable on the page and remembered per browser (localStorage in try/catch).

**Opening screen ("How it works").** Shown on every load; "Proceed to the dashboard" or Escape closes it, and the top-bar button reopens it (load with `?nointro` for QA and recording). It holds: a hero with four counted numbers (brands and creators, posts and ads in the window, SOMIN concepts tagged per item, insight chains with concepts built); **How the data flows** in four steps joined by arrows: Collect (SOMIN channels, each brand as a coloured chip), Understand (the SOMIN concept tags, with one real tagged example and its count), Connect (SOMIN studies, personas, tensions, stories, propositions, moments), Act (dashboard, insight chains, calendar, creative concepts); and one tile per tab that opens that tab. State facts about this run only; no comparison claims against other tools.

The page ends with a Sources and scope panel and a footer that names SOMIN as the data source and says how the creative concepts were made.

**Each tab tells one story, from general to specific, in numbered parts.** Drop any section its data cannot fill or the user did not tick, and never show the same analytic twice.

**Tactical tab.**
1. **Where <Brand> stands.** The scorecard against the competitor set: share of voice, share of content for the category's entry audience, share of paid ad-days and ads live, share of engagement, share of the brand's chosen pillars, shared = shares of owned posts. Then its monthly trend, and **How engagement is measured**: likes or reactions + comments + shares per platform, plays not counted, per-post mean and the competitors' median.
2. **Paid.** Channels and ad-days, ads live over time, new-ad spikes, Meta Diversity per advertiser (`content-diversity-scorer`, 0–100, higher is more varied).
3. **What brands say and offer.** Customer needs; incentive types; offer sections when the category runs offers (acquisition offers, discount sizes read from copy, fixed amount vs % off, voucher and offer ledger, message map, retention fits); offers and products by advertiser; the client's regulatory lens when there is one.
4. **What changed and launched.** What changed in the last 90 days; launch radar and first-seen table; latest competitor moves; <Brand> by market when there are several markets.

**Strategy tab.**
1. **Territories and open lanes.** Cohort read of territories (with the Audience tension column, section 4A); trending whitespace as one panel with a pillar switcher; the gap view, "What <competitor group> says that <Brand> doesn't": one dumbbell row per SOMIN concept value, driven by the concept filter, each row opening its posts.
2. **Audience.** Who we are talking to (section 4A). The client's demand spaces when given, each mapped to the pillars that make it up.
3. **Where to play.** Selected pillars, each followed by its insight chains, then the deep dive (section 4B).
4. **What to make.** Value proposition (SOMIN propositions: name + tagline, real facts only); creative concepts per pillar (section 4E), with predicted scores only on finished creatives the user supplied. Concepts keep their own proportions: never cropped or squeezed.

**Calendar tab.** The content plan as a Mon–Sun calendar of 12 weeks from the Monday after the build, with a header per month and the market's SOMIN moments marked. Each post sits on its day with its concept in the cell (schematic thumbnail, or the user's own finished creative when supplied), its funnel stage, pillar, hook, CTA on BOFU posts and channel, coloured by pillar. A click opens the post with its SOMIN rationale (the chain, moment and proposition it comes from), the full caption, the visual idea and a production brief. Add a funnel-mix and weekly-rhythm strip. On a phone it becomes a list of post days.

**Head-to-head tabs** (item 14): one tab per named rival, "<Brand> vs <Rival>", running the Strategy and Tactical views for just the two brands, plus the posts that answer the rival.

**Content decided automatically** unless the prompt sets it:
- **Pillars.** Detect 6–10 pillars from the brand's own posts and ads: product lines, recurring campaigns, audience groups, `concepts-search` themes. Confirm each against the brand's own website when the Website channel ran. Write one SOMIN advanced filter per pillar and check it on a sample: at least 80% of matched items must really be on the pillar. Merge or drop any pillar under about 2% of the brand's items.
- **Selected pillars.** Three per market, picked by the section 5 rules.
- **Chips.** Every section and panel gets two to six chips computed from the data (the leader, the fastest riser, the brand's rank, the gaps), so they update with every switch. Each chip lands on and outlines a real row, cell, bar or card. Chips are numbered in reading order, and a "Next insight · n of N" button steps through them (it also drives the walkthrough video).
- **Insight chains.** One per pillar lane that has a signal, up to about 9 per market, plus one per sub-direction in the deep dive. Each chain runs: **Signal** (counted, linked to its posts) → **Insight** (persona, tension, one quote word for word, angle and story, section 4A) → **Opportunity** (the verdict) → **What to build** (TOFU, MOFU, BOFU concepts: hook, caption, CTA, format, channel, visual idea, reason, reference posts).
- **Default view.** The opening screen, then the market with the most items, the Tactical tab, the last 90 days, all channels, Everyone.

## 4. Build the base dashboard

Build the dashboard yourself from SOMIN data. Save every SOMIN result to JSON files in the working folder, compute every figure with code you write for the run (never by hand in chat), and publish one self-contained page: the session's dashboard artifact type when it offers one, otherwise a single HTML artifact. Run-specific rules:

- **Tactical reads come from SOMIN concept breakdowns.** Offers and promotions from `posts-aggregate` with `breakdown: PERKS_INCENTIVE`; territories and customer needs from `TOPIC_CATEGORY`, `CUSTOMER_NEED` and `TACTICAL_BRAND`; products from `MAIN_PRODUCT`; tone from `TONES`. Run each per profile and month, paid (`ADS_LIBRARY`) and organic (`PAGES`) kept apart. A launch is an offer or product value first seen in the window; list its first-seen date and the posts behind it.

- **Harvest** month by month per profile from SOMIN (`PAGES`, and `ADS_LIBRARY` when paid exists; creators from their own workspace). Gate each profile against `posts-aggregate`; re-pull any profile more than 2% short. Move multi-country advertisers' ads to the market of each ad's own country.
- **Niche filter** from item 3, applied identically to brands and creators. Placeholder ad dates stay for content but are excluded from ad-day and new-ad counts.
- **Cohorts kept apart on every chart**: brand, competitors, creators (when present). Creators are never counted as competitors.
- **Shares** are shares of each cohort's own niche items carrying a SOMIN tag. A month with no content shows a dot, not 0%.
- **Framing**: SOMIN describes what was published and for whom. Never write "audience demand" or "what consumers want" from SOMIN data; only engagement reflects people's response, and only as volume.
- **A source line under every figure**: the SOMIN workspace link (and the website page for Website items).

### 4A. Strategy tab: SOMIN audience layer (per market)

Build this before the selected pillars and the insight chains, so chains follow the persona → tension → angle → story method. Run it per market and never copy anything from one market to another. Create nothing unless the audience layer was ticked or the run prompt asks for it.

1. **Windows.** Split the analysis window into trend windows (default: three two-month windows), plus one last-90-days study for the cohort read.
2. **Studies.** For each market and window, call `studies-create` in that market's workspace with `profileIds` [brand, ...competitors], the window's dates and `generationOptions` [{reportType: "persona", minClusters: 3}, {reportType: "tensions", minClusters: 4}] (use whichever second type the tool's schema lists, e.g. `pain_points`). Fire them in parallel and save the IDs to `studies_<market>.json`. With a creator panel, run the same windows on the creator workspace. For the whitespace read, add last-90-days cohort studies: brand only, competitors only, creators when present.
3. **Poll.** After about 90 seconds, call `studies-get` with every study ID in one call. Retry an unfinished study once later; re-create a failed one once with a wider window; never loop. Flag a theme as thin under about 10 posts and show that sample size wherever it is used.
4. **Trends and whitespace on the tensions.** Run `trend-analysis` (with its prior-year pass) and `whitespace-analysis` on the study themes. Map each tension to the pillar it fits and add an "Audience tension" column to the territory table.
5. **Insight creation.** For each selected pillar (default 3 per market), run `insight-creation-brand` on the best-fitting persona × tension: characters (`persona-create_characters`), angles (`theme-generate_angles`) and stories (`story-create`). Break pillar-ranking ties with tension support: RISING, EMERGING or WHITESPACE ranks higher.
6. **Feed the chains.** Write the personas, tensions, quotes, angles and stories into `somin_insights.json` so the chains quote them. Each chain's Insight step shows the persona and tension, one quote copied word for word, the angle and story, the sample size, and links to the study (`cloud.somin.ai/app/a/{ws}/studies/{id}`) and the story (`cloud.somin.ai/app/inspire/insights/story/{id}`). A chain whose lane has no matching tension says so; it never borrows one.
7. **Dashboard.** A "Who we are talking to" section before Selected pillars: one card per persona with its tensions, sample sizes, a quote and the study link.
8. **If it can't run**, build data-led chains, mark each Insight step "No SOMIN study covers this market yet", and list the gap in Sources and the hand-over.

### 4B. Deep dive: insight chains inside every communication direction (mandatory)

Runs on every build. A dashboard with only one chain per pillar is incomplete. If the user declined writing to SOMIN, build the chains from existing studies and counted data, and say so in Sources.

**Directions.** The brand's own recurring communication directions from its organic posts and paid media (normally 4 to 6).

**Inside each direction:**
1. **Split it.** Collect the direction's items (80% precision on a sample of 25) and find 4 to 6 sub-themes from SOMIN tags, copy, on-image text and study themes.
2. **Whitespace inside the direction.** Each sub-theme's share of the direction's items for brand, competitors and creators, with the section 5 bands and verdicts. Mark a cohort under 20 items as thin.
3. **Trends inside the direction.** Monthly share, with the section 5 trend words; skip months under 5 items; mark unverified without a prior year.
4. **Creator trends.** The same sub-themes in the creator workspace, if it really covers this audience.
5. **Keep at least three sub-directions**, ranked on verdict and trend, then paid evidence. List what was set aside and why.

**Each sub-direction gets its own:** insight chain (persona, tension, one verbatim quote, angle, story and proposition; sub-directions may share a persona, never the same tension, angle and story together) and creative concepts: at least one TOFU, MOFU and BOFU concept and one reel concept (first line within one second, under 10 seconds), written per section 4E.

**"Why run this" on every concept**: three reasons, each with its number: the direction (verdict and trend), the SOMIN insight (persona and tension, with sample size) and the paid evidence (what competitors' ads in the lane show, or "No ad on this idea yet").

**On the page.** A Deep dive part in the Strategy tab with a direction switcher: summary, whitespace and trend table, then each sub-direction with its chain and concepts.

### 4C. What works and what doesn't (when the user's own ad-account connector is connected)

Read only, and only through a connector the user has connected for their own ad account. Judge results on sales or lead campaigns; leave awareness campaigns out.
- **Concept matrix with a SOMIN concept switcher**: each concept value's CTR, CR, CPC, CPM and CPA, with a Helps, Leans or Hurts verdict against the rest of the account.
- Use a statistical check with a false-discovery correction, no verdict on fewer than 3 expected results, and say plainly when the account is too young. Delivery is chosen by the platform, so this is a screen, not an experiment.
- Feed the verdicts into the deep dive's "Why run this" panels. Never create, edit, publish or pause anything.

### 4D. SOMIN products, propositions and moments (per market)

When ticked: `products-list`, and `product-create` once per product line from the brand facts if missing; `propositions-create` from that market's stories × focus dimensions (singular `promotion`); `moments-create` for each persona × tension across moment types, enough triggers for the calendar's slots (`moment-generation`). Then build the 12-week calendar with `content-calendar-build`. Show every proposition by its real name and tagline (`propositions-list`), never as a bare ID.

### 4E. Creative concepts (Strategy "What to make", deep dive and every Calendar slot)

Follow the bundled `creative-concepts` skill. Every concept is written by Claude from SOMIN only: the pillar's chain (persona, tension, verbatim quote, angle, story), the slot's SOMIN moment and proposition, and the brand facts and service constraints. Each concept carries a hook (7 words or fewer, inside the measured word band), a caption in the brand's copy style, a real CTA on BOFU, a format, and a visual idea (layout, scene, subject, setting, mood, text zone, shots for reels), in each market's language.

- **Schematic (default).** Draw a wireframe per concept as the `creative-concepts` skill describes: layout, exact copy, logo zone and the scene in words. No image or video data. Label them "Schematic" everywhere.
- **Scoring.** Only the brand's own finished creative images, supplied by the user, and only when ticked: `creative-scoring` uploads them to the workspace as owned content and flags "Top performer potential" when the class is ABOVE_AVERAGE and the probability is ≥ 0.80. Never score schematics.

## 5. Rules for labels (fixed, checked in this order)

**Share bands**: LOW under 5%, MEDIUM 5 to 20%, HIGH 20% or more.

**Six-month trend** from monthly shares (e = mean of first 3 months, l = mean of last 3, last = final month, pk = max of last 3):
- SINGLE-SHOT: one month holds more than half of all activity.
- DECAYED: e at least 2% and l under 0.5%.
- If l is at least 1.5 x e and at least 1%: it is "up" when last is at least half of pk and (last at least 1.2 x e, or at least 0.5% when e was under 0.5%). Up: EMERGING if e under 0.5%, else RISING. Not up: PEAKED.
- FALLING: l at most 0.67 x e and last at most 0.8 x e, or e at least 2% and last at most a third of e.
- Otherwise SUSTAINED.
Compute lane trends from competitors only; territory trend words from the creator panel when it exists.

**Verdict** (brand vs competitors, first match wins): Leading (brand at least MEDIUM and at least 1.5 x competitors) · Hygiene (both at least MEDIUM) · Crowded (competitors HIGH) · Opportunity (competitors LOW and RISING or EMERGING) · Neutral.

Write a label audit script that re-derives every trend and verdict from the data and fails on any mismatch; run it for each market, tab and toggle state.

## 6. Optional deliverables

- **Briefing deck**: the bundled `somin-brand-deck`, styled from the same inferred guideline and reusing this run's studies, chains, propositions, moments, calendar and concepts.
- **Walkthrough video**: default about 3 minutes per market. Write the script first, one line per chip; cut any line that no chip or figure backs. Record the local site at 1920x1080, clicking each chip with the "Next insight" button in time with the script, one file per scene, then join, with the script as on-screen captions (one caption track per requested language). Open on the How it works screen. For email, also make a copy under 10 MB (720p, about 15 fps).
- **Methodology document**: what SOMIN read (this run's counts), the steps, the label rules with this brand's examples, the pillars with SOMIN story links, and how the creative concepts were made. Check every number against the build files.

## 7. Dashboard behaviour (all builds)

- Period switch on every tab; sections with a fixed window show a chip saying so.
- Every table sortable by any column; every section collapsible.
- Clicking a trend line or lane opens its detailed statistics plus the posts.
- Insight chips under every section title, numbered in reading order; "Next insight · n of N" steps through them.
- "Go to" buttons land on, and highlight, the section they name.
- Sources and scope panel: workspaces, window, niche rules, which layers are on, guideline provenance, creative mode, known gaps.
- Works on desktop and phone, light and dark.

## 8. QA, publish, hand over

1. Run the label audit, sort test, period test, switch test (every market × tab × channel × audience × scope state renders without errors), Go-to test, chip test and a desktop + phone render check (with `?nointro`); open the screenshots and look at them.
2. **Deep dive gate (the build fails without it):** every communication direction has at least three sub-directions; each has its own whitespace read, trend, persona, tension, angle, story and concepts including a reel concept; no story or hook repeats; every concept has all three "Why run this" reasons and names its SOMIN source. Every calendar slot has a concept. Every chain's study and story link opens the right record, and every quote appears word for word in its study theme.
3. Publish as an artifact (split uploads if large). Republish only changed files on updates. Once a dashboard is shared publicly, ask before republishing to the public link.
4. Hand over with the build line, three or four findings each tied to a clickable card, and the caveats (late paid tracking, thin territories, layers not possible or not ticked, schematic vs generated concepts).

## Non-negotiables

- Only SOMIN data, plus first-party website pages when the Website channel is on; nothing else estimated or typed in. Missing data is shown as missing (audit mode) or left off the page and listed in the hand-over (demo mode); never filled with an invented number.
- The skill does not run without the SOMIN connector.
- Nothing is created in SOMIN or uploaded before the user ticks it, unless the run prompt already says so. Unattended runs never upload.
- Never publish a dashboard without the deep dive (section 4B).
- Every number opens its posts. Quotes come word for word from SOMIN studies.
- Creative concepts come only from SOMIN chains, moments and propositions plus brand facts. Schematics are labelled as schematics; only finished creatives the user supplied are scored.
- Never enter passwords, never scrape platforms with a browser, and never create, edit, publish or pause ads or anything that spends money.
- Value proposition, offers and CTAs use only facts the brand or the user supplied.
