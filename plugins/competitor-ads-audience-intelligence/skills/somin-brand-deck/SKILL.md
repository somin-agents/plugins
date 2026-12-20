---
name: "somin-brand-deck"
description: "Builds a SOMIN brand briefing deck (competitor creative diversity, whitespace and trend gate, SOMIN insight chains, propositions, moments, a content calendar with a creative concept on every post). Requires the SOMIN connector. Concepts are Claude-written copy plus schematic visuals. Use for a brand briefing, strategy deck or where-to-play deck."
---

# SOMIN Brand Deck — Cross-Market Briefing Orchestrator

Chains every SOMIN analysis layer + brand extraction + calendar build + deck rendering into a single **cross-market briefing** for the brand/client. A successful run takes 20–60 minutes elapsed (most of it SOMIN study generation, which is async).

## Deck stance — this is the briefing, not the pitch

This variant produces the **brand-facing cross-market briefing**: the audience is the client and its market leaders, and the job is to help them decide *where to play across markets*. Its posture is **rigour + audience**, and that posture drives every structural choice below.

**Ordering, v3 (current default) — a main section that makes the case, and an appendix that proves it.** The reader gets the decision, the reason for it, and the executable plan in the main section; every supporting chart that repeats a point already made lives in the appendix. See **§ "Deck structure — v3"** below for the slide-by-slide order. This supersedes v2 (Setup & Method → Whitespace & Trends → prioritisation → Audience → Engine → Calendar → Proof, with six section dividers), which is described in `references/slide-blueprint.md` § "Ordering principle, v2" and **remains a legitimate opt-in** when a client explicitly asks for it — ask and record the choice (`scope.ordering: "v3"|"v2"`), don't silently pick one.

**Why v3.** Client reviews of v2 briefings found "tons of plots that repeat the same point" — five slides restated that one territory qualified, and the calendar, the creatives and the insight chain were separated from each other. v3 keeps the justification (competitor diversity, the three-cohort whitespace read, the trending-AND-whitespace gate, prioritisation) and the execution (chain → stories → creative → permission → integration → calendar with a creative on every post → briefs) together, and moves method, market sizing, trend lines, excluded territories, persona detail, proposition plates, brand rules, predicted performance, the full creative library and the audit trail behind an appendix divider.

- **Open with the competitor read, then the gate.** The first content slide after the hero is the competitor creative-diversity comparison (brand vs every competitor — see Step 12A), followed by the three-cohort whitespace read and the trending-AND-whitespace gate. Those three slides are the justification for the territory; the prioritisation slide then states the choice. Setup & Method material (audience definition, share of voice, product reality, method notes) moves to the appendix.
- **Show the engine as proof of coverage.** The persona→tension→angle→proposition chain is presented as layers — one persona maps to many tensions, each yielding different propositions — because the systematic permutation IS the credibility argument for a skeptical buyer. Personas remain the organizing layer *within* this section: persona → tension → post evidence, never a wall of disconnected tensions.
- **Carry the depth.** Share-of-voice + engagement (not raw post counts), prior-year verification on every directional trend, a brand-permission beat (why the brand credibly belongs in a space), an integration beat (how this extends what the brand already does), and a full audit trail. Everything traces to data.
- **Prioritise.** Rank markets by whitespace size rather than treating all markets as equal priority.
- **Keep provenance one click away, not in the way.** Method Notes open the appendix (first slide after the appendix divider), and the audit trail closes it. Under v3 they no longer sit in front of the analysis; under v2 they still do.
- **Execution is shown, not described.** Every calendar post appears with the creative concept that runs on it (copy plus a schematic visual); every story in the insight chain is shown with its concept; every pillar gets a slide of its concepts per funnel stage.

## When to call

- The brand/client wants a cross-market briefing or internal strategy deck
- The user names a client + workspace + asks for "the briefing", "the strategy", or "where to play"
- All preconditions exist: workspace ID, profile IDs for brand + competitors, a known time interval

**Don't call** for partial requests — if the user only wants the whitespace analysis, call `whitespace-analysis` directly. This skill is the full briefing orchestration.

## Step 0 — Connections (run first, every time)

1. **SOMIN is required.** Load the SOMIN connector's tools with ToolSearch (`+somin workspaces-list`) and call `workspaces-list`. If no SOMIN tool loads, or the call fails with an authentication error, **stop**. Do not build any part of the deck from web search, memory or general knowledge. Tell the user in plain words that this skill runs on SOMIN data and needs the SOMIN connector (https://cloud.somin.ai/mcp) connected and signed in, then wait.
2. Every concept ships as Claude-written copy plus a schematic visual; record `creative_mode: "schematic"` in `scope.json` (or `"supplied"` when the user provides finished creatives for some concepts).
3. Never use a browser to scrape ad libraries, social platforms or listening tools as a substitute for SOMIN data.

## What SOMIN measures — read this before writing any slide copy

SOMIN detects **concepts from content** — it classifies what posts are *about* and what audience they were *created for*. It does **not** observe the audience directly.

This has hard consequences for every word in the deck:

- An "audience" tag (e.g. "Foodies") is a property of the **content** — it means *content created for that audience by a creator or brand*. It is **not** a measured group of people, and it is **not** a record of what those people did, said, or wanted.
- Therefore the deck must **never** say "audience demand", "what Foodies want", "what the audience is asking for", "what Foodies talk about", "demand-side", or "consumers want". None of that was measured.
- The correct framing is **content supply**: "content made for Foodies", "Foodie-directed content", "what creators publish toward this audience", "the content focus". A trend chart shows how the *content mix* moved, not how *demand* moved.
- A whitespace "gap" is a **content-supply gap** — creators publish heavily toward a theme, cola brands do not — **not** an unmet audience demand. The strategic conclusion (open editorial territory) still holds; the claim is just honestly scoped to content.
- The **only** audience-side signal SOMIN has is **views and engagement volume**. Even that tells you only *that a reaction of some size occurred* — never *who* reacted, and never that the reaction came from the audience the content was built for. Only when citing a view/engagement figure may the deck say an audience "reacted", and only as volume.

When in doubt: describe what was *published*, not what anyone *wants*. The influencer/creator panel is a **content proxy** — a sample of content made for the target audience — never an "audience proxy" in the sense of the audience itself.

## Required inputs

1. `workspaceId` — primary SOMIN workspace (brand + competitors)
2. `brandProfileId` — the client's own profile
3. `competitorProfileIds` — list of competitor profile IDs (no upper limit; SOMIN handles 3–20+)
4. `clientWebsiteUrl` — for brand-extraction-from-web
5. `publishStartDate` — first calendar publish date (ISO, e.g. 2026-08-03)
6. `publishEndDate` — last calendar publish date (ISO); calendar week count derived automatically

## Optional inputs

- `clientScreenshot` — for pixel-accurate palette
- `analysisStartDate` — defaults to 12 months before `analysisEndDate`
- `analysisEndDate` — defaults to today
- `cadence` — posts per week, default 3
- **`influencerWorkspaceId`** — separate workspace of content-proxy profiles (e.g. an influencer/creator panel — a sample of content created for the target audience). When provided, the orchestrator runs parallel trend + whitespace cohort studies on this workspace for topicality and emerging content-trend signal.
- `influencerProfileIds` — required if `influencerWorkspaceId` set
- `influencerFilters` — optional concept filters on the influencer panel (e.g. `[{"key": "AUDIENCES", "values": ["Car Lovers"]}]`) to scope to content created for that audience segment
- `pillarCount` — number of editorial pillars (default 3)

## Two measured rules from the brand's own organic timeline — required on EVERY run

These two values are **always measured from `brandProfileId`'s own organic timeline** (`source: PAGES`), on every run, whether or not a dedicated `<brand>-brand-guideline` skill or a website palette exists. They describe what the brand actually publishes today, which is what new creative has to sit beside in the feed.

1. **Palette = pixel-sampled from the brand's organic creatives.** Pull the brand's recent organic posts (`posts-search`, `sortBy:"date"`, `sortDir:"DESC"`, `LAST_90_DAYS`, widening in fixed steps only if the sample is thin), download the thumbnails at `creatives[].images[].url` (recurse into `children[]` for carousels), and run `extract_palette.py` over them. **Flatten RGBA onto white before sampling** — a transparent PNG read as-is samples its empty pixels as black. Cross-check against the supplied logo. The resulting palette drives **both** the creative concepts (schematic colours) and the deck chrome. Record `palette_provenance: "pixel_sampled_organic"`, the post count and the window.
2. **On-image word count = measured from the brand's organic designed creatives.** SOMIN's `ocrText` is frequently empty for organic images, so **download the creatives and OCR them directly**: `tesseract <img> - --psm 11 tsv`, keep only words with confidence ≥ 70, exclude the brand-lockup words (brand name, tagline words), and count only *designed* creatives (≥ 4 confident words — plain photos are not banners). Report the median and a band (the brand's own interquartile-ish spread; e.g. median 10, band 7–14). Measure paid the same way when the brand advertises and report both medians. **Every concept's on-image copy (headline plus CTA) must sit inside this band** (count the authored hook; rewrite any that fall outside). A CTA button counts toward the total — prefer the brand's shortest real CTA on cells where the headline is already near the top of the band.

Persist both in `inferred_guideline.json` as `palette{…}` + `banner_rule:{band_lo, band_hi, target, median_organic, median_paid, method, n_designed}` and merge into `brand.json`. **If a dedicated brand-guideline skill also exists** and disagrees, the organic-timeline measurement still governs the creatives (it is what the feed looks like now); use the guideline for anything it specifies that the timeline can't show (type, wordmark construction, spacing), and state the disagreement on the Method Notes slide. Disclose both measurements on the deck (Method Notes and the "Brand rules" appendix slide): "palette pixel-sampled from N organic creatives; on-image copy band measured by OCR of M designed creatives".

## Brand-guideline resolution — when no client guideline skill exists

Visual identity AND creative conventions (copy length, CTA phrasing, hashtag/emoji habits, dominant format) for this deck come from, in priority order:

1. **A dedicated `<brand>-brand-guideline` skill**, if one exists for this client (named like `<brand>-brand-guideline`) — check the available-skills listing for the client/brand name before assuming none exists. When found, it is the primary source of palette, type, wordmark and layout patterns.
2. **`brand-extraction-from-web`** (Step 1) — pixel/CSS palette + voice/taglines/verified facts from the client's public site. Always run this regardless of (1) or (3); it's the only source for verified facts (phone/email/addresses/offerings) and real taglines.
3. **Content-inferred guideline — run whenever Step 1 found no dedicated guideline skill for this brand.** A website gives colour and voice but not the brand's *actual creative conventions* — how much copy it runs per post/ad, its real CTA phrasing, its hashtag/emoji habits, its dominant format. Infer these from `brandProfileId`'s own SOMIN data (its paid and/or organic content), never from training-data assumptions about the category. 
   - **Organic signature:** `concepts-search` with `key: "TONES"`, `source: PAGES`, `profileIds:[brandProfileId]`, a `datePreset` such as `LAST_YEAR` for a stable ranked tone list (e.g. Informal > Supportive > Warm > Playful…). This is a real, reliable signal — use it as the tone-word source.
   - **Real captions and thumbnails — pull from `posts-search`, not a separate scrape, and bias the sample toward NOW, not the brand's history.** Each returned item carries the actual creative under `item.creatives[].texts[].content` (the real caption/on-post text — read it directly, don't assume a top-level `caption` field) and `item.creatives[].images[].url` (a real hosted thumbnail URL — usable directly, no separate screenshot step needed). **Explicitly set `sortBy: "date", sortDir: "DESC"` (this is the tool's default, but state it — don't rely on an unstated default) and prefer a short, recent window (`datePreset: "LAST_90_DAYS"`, or `LAST_30_DAYS` for a fast-moving account) for the sample that drives palette/copy-density/CTA inference** — the wider `LAST_YEAR` window above is for the TONES aggregate only, which benefits from more data; the copy/palette sample should reflect what the brand looks like *today*, not a year-blended average that can under-weight a recent rebrand or over-weight a stale campaign. If `LAST_90_DAYS` returns too few posts to be a usable sample, widen the window in fixed steps (`LAST_90_DAYS` → last 6 months via explicit `startDate` → `LAST_YEAR`) rather than jumping straight to a year, and record which window was actually used. **Pull whatever `posts-search` actually returns for that window (often a small sample, e.g. a dozen posts, not 20–40) and record the real count — never pad the number or imply a bigger sample than was pulled.**
   - **Paid signature (if the brand advertises):** `concepts-search`/`posts-search` with `source: ADS_LIBRARY`, `profileIds:[brandProfileId]` — **`datePreset` (or explicit start/end dates) is required whenever paid/`clickability` fields are queried** (see `references/somin-tool-notes.md`). Same field paths as above for text and thumbnails.
   - **Measure, don't guess, from the pulled sample:** average caption length (characters + words, computed from `creatives[].texts[].content`) → label **minimal / moderate / dense**; the brand's actual recurring CTA phrases, verbatim, extracted by scanning caption text for imperative call-outs — and note **organic CTAs are usually engagement actions** ("comment X", "tag a friend", a hashtag-challenge prompt), while **paid CTAs skew transactional** ("Shop Now" / a checkout phrase) — keep the two lists separate, don't merge them into one generic CTA set; hashtag count/style; emoji usage; dominant format (single image / carousel / short-form video/Reel).
   - **Palette cross-check — do this, don't skip it for lack of a source image.** `posts-search` results already carry real thumbnail URLs at `creatives[].images[].url`; run a representative handful through the same `extract_palette.py` used by `brand-extraction-from-web`. **On the validated run this step was skipped and the palette fell back to a category-typical guess even though real thumbnail URLs were sitting in the already-pulled `posts-search` data** — that is the single biggest concrete gap to not repeat. Only fall back to an ESTIMATED/category-typical palette (clearly labelled as such) if `posts-search` genuinely returns no usable thumbnails.
   - Persist as `inferred_guideline.json`: `{palette, palette_provenance: "pixel_sampled"|"estimated", copy_style: {avg_caption_length, text_density, common_ctas_organic[], common_ctas_paid[], hashtag_style, emoji_usage}, creative_conventions: {dominant_format, dominant_composition}, sample: {organic_n, paid_n, window, sort: "date_desc"}, provenance: "somin_content_inferred"}` — carry the actual `window` used (e.g. `LAST_90_DAYS`) so a reviewer can tell the guideline reflects current content, not a year-blended one. Merge into `brand.json` as `brand.inferredGuideline` — never silently overwrite the web-extracted palette; where they disagree, prefer the content-inferred (pixel-sampled) palette for in-feed creative rendering and the website palette for the deck's own chrome.
   - **This is a fallback, not a substitute for a real guideline.** If a dedicated brand-guideline skill turns up later in the engagement, switch to it and note the change in the audit trail rather than continuing on the inferred one.
   - **Disclose it on the deck, not just in the JSON.** Whenever `brand.inferredGuideline` is the styling source (and especially when `palette_provenance` is `"estimated"` rather than `"pixel_sampled"`), the Method Notes / audit-trail slide must say so explicitly — "brand guideline inferred from N organic + M paid posts, palette pixel-sampled from real thumbnails / palette estimated pending client confirmation" — the same disclosure discipline the deck already applies to reduced-scope trend windows and reconstructed whitespace verdicts. A client asking "where did these colours come from" must be answerable from the deck itself.

**Service constraints — record what the brand does NOT offer.** Before any creative is authored, record in `brand.json` → `service_constraints[]` the services the brand does not provide that a scene could otherwise imply (e.g. a clinic with no home visits: "no clinician may ever be shown inside a home"). Every concept hook and visual idea must respect them: a scene set at home shows only family members; a service is only ever shown as somewhere the family goes. This is brand data, not skill logic — never hardcode one brand's constraint into the builder or the concept template. A concept that implies a service the brand does not offer is a defect even when it is otherwise on-brand.

Whichever source wins, its `copy_style.text_density` and `common_ctas_organic`/`common_ctas_paid` govern two downstream things: brief copy generated in Step 12 (`content-brief-brand`) should match the brand's real brevity/density instead of a generic house style, and every creative concept in Step 12B follows the same copy density and CTA list.

## Derived values (orchestrator computes automatically)

- `publishWeeks` = ceil((publishEndDate − publishStartDate) / 7)
- `analysisIntervalDays` = (analysisEndDate − analysisStartDate)
- Trend window count and size: see `references/interval-splitting.md`

## Multi-market runs

When an engagement spans more than one market (e.g. UK + JP + US, or a four-market global brief), the unit of work is **one full run of Steps 1–13 per market** — not one run with shared outputs. Each market has its own workspace, brand profile, competitor set, website and locale, and the markets are genuinely different competitive landscapes. Treat them that way.

**Each market derives its own pillars.** Steps 2–11 — trend studies, trend analysis, whitespace, insight creation, product + propositions, moments, calendar — run independently against that market's own data. A market's editorial pillars come **only** from that market's own whitespace verdicts + trend status. Never copy pillars, insight chains, characters, products, propositions or calendar from one market to another, and never seed one market's analysis with another market's themes.

**Convergence is an output, never an input.** Two markets may independently land on the same strategic territory — that is a finding, and a strong one. But it must emerge from each market's own data. A territory that is WHITESPACE in one market can be CONTESTED, BLOCKED or absent in another; assuming a shared pillar hides exactly the divergence the client is paying to see. Do not pre-decide that "pillars 1–2 are shared, pillar 3 is local" — derive every pillar per market and let any overlap fall out on its own.

**Per market, produce its own:** pillar set (from that market's whitespace + trend output) · insight chains — characters, angles, stories — from that market's personas and tensions · product, created on that market's own brand profile, with propositions generated from that market's own stories · moments and content calendar · deck, rendered and individually QA'd.

**A market with no brand-side data still gets its own run.** If an owned channel is dormant, that market's pillars are derived from its competitor and creator cohorts and the absence is reported as a finding — it is never a reason to borrow another market's pillars or propositions.

**The cross-market summary deck must show divergence, not manufacture a single idea.** A multi-market engagement often also produces one *cross-market* (portfolio) deck that summarises all the per-market analyses side by side. This deck is uniquely prone to one failure: because a summary invites a unifying narrative — and reference decks often supply a single shared "big idea" — the builder collapses the independent per-market analyses back into one shared pillar or "strategic frame." Do not. Specifically:
- The cross-market deck's strategy slide is **per market, not one shared card set.** A "strategic frame" / "where to play" slide must present each market's *own* lead pillar (e.g. UK community, JP frontier, US capability) — never one territory + one gap applied to all. If a slide would carry a single shared pillar for every market, it is wrong; rebuild it as N columns, one real lead pillar each.
- **Convergence is shown only where it independently emerged, and labelled as an observed output.** If two of three markets' analyses both selected the same territory, the deck may note that — explicitly as "two independent analyses converged here," and explicitly *not* extended to the market that diverged.
- **A verdict/whitespace matrix must not imply a shared pillar.** If a territory shows the same verdict in every market column, check it was genuinely selected as a pillar by every market. A market that did not surface or select a territory gets a distinct cell value (e.g. "NOT SURFACED"), never the same verdict as the markets that did — and the caption must not claim a universal opening.
- **Internal consistency.** The cross-market deck's pillar-architecture slide (distinct per-market pillars) and its strategic-frame slide must agree. A deck that shows three different pillar sets on one slide and one shared pillar on another is self-contradictory — fix the frame slide.
- Headlines and closing copy must not imply one shared pillar. "One audience, one conversation" is fine when the trend data shows a shared *conversation*; "one frame / one gap / one pillar" is not, unless every market's own analysis independently selected it.

**Cross-deck QA.** `deck-qa-brand`'s cross-deck check (C12) confirms no market deck inherited another's figures **or** another's pillars, stories, characters, products or propositions, **and** that any cross-market summary deck presents per-market divergence rather than one imposed shared pillar. Identical pillar names or proposition text appearing in two market decks, or a cross-market frame slide asserting one pillar for all markets, is a FAIL.

## Scope discipline — the full briefing is the default

This skill's deliverable is the **complete** cross-market briefing: every analysis layer in *The workflow* below, producing the v3 main section plus the full evidence appendix (roughly 35–45 slides in total for one pillar; the main section grows by one "pillar in creative" slide per additional pillar). Completeness is counted across main section **and** appendix — moving a slide to the appendix is never dropping it. Running a reduced subset is allowed, but it is a deliberate, declared decision — never a silent default.

- **Default to the full chain.** Trend windows (Step 2–5) with prior-year verification, moments (Step 10), the dated content calendar (Step 11) and per-insight proposition plates are part of the deliverable, not optional extras. A deck built from only persona/whitespace/insight/proposition steps is a **reduced-scope deck** — typically ~14 slides, roughly half the standard — and looks materially thinner than a normal briefing.
- **The briefing-specific beats are required, not optional.** Beyond the analysis chain, a briefing MUST include: **the competitor creative-diversity slide in the main section (Step 12A)**, a competitive-landscape scene-setter (share of voice — appendix under v3), a plain audience definition, the persona-led permutation engine shown as layers, share-of-voice + engagement (not raw counts), a brand-permission beat, an integration-with-existing-effort beat, market prioritisation by whitespace size, and a full audit trail. Dropping these turns the briefing into a pitch.
- **Missing inputs are not a reason to silently shrink the deck.** If `publishStartDate`/`publishEndDate` or an analysis interval were not supplied, do not quietly skip the calendar and trend layers. Use the documented defaults (`analysisStartDate` = 12 months back; calendar = next quarter) and run the full chain, or — if the omission is deliberate — declare the reduced scope.
- **Declare reduced scope up front.** If any layer will be skipped, tell the user before building: which layers are omitted, why, and the slide-count consequence (e.g. "snapshot only — no 12-month trend, no calendar; ~14 slides, not the usual 35–45"). Offer the full build. Never present a reduced-scope deck as if it were the complete briefing.
- **Record the scope.** Whatever scope is run, note it in the data passed to `deck-qa-brand` (see Step 13) so QA's completeness check (C13) measures the deck against the scope that was actually agreed, not against a guess.

## The workflow

### Step 1 — Brand extraction + guideline resolution
Call `brand-extraction-from-web` with `clientWebsiteUrl` (+ screenshot if available). Output: `brand.json`. Then resolve the full styling/creative-conventions source per "Brand-guideline resolution" above — check for a dedicated `<brand>-brand-guideline` skill first; if none exists, run the content-inference fallback against `brandProfileId`'s own SOMIN paid/organic content and merge the result into `brand.json` as `brand.inferredGuideline`. Do not proceed to Step 12's build with only neutral/generic defaults when real content to infer from exists.

### Step 2 — Interval splitting
Compute trend-window count and size from `analysisIntervalDays`. See `references/interval-splitting.md`. Output: `trend_windows.json` with N window definitions.

### Step 3 — Trend studies on primary workspace
For each window, call `SOMIN:studies-create` with:
- `profileIds: [brandProfileId, ...competitorProfileIds]`
- `startDate`/`endDate`: the window
- `generationOptions: [{reportType: "persona", minClusters: 3}, {reportType: "tensions", minClusters: 4}]`

Fire all N studies in parallel (each returns immediately with a study ID). Capture IDs into `studies_primary.json`.

### Step 3B — Trend studies on influencer workspace (IF provided)
If `influencerWorkspaceId` is set:
- Run the same window cuts on the influencer workspace with `influencerProfileIds` + `influencerFilters`
- ALSO run one "live" study (last 30 days, separate from window cuts) for topicality signal
- Capture into `studies_influencer.json`

Both sets of studies fire in parallel. Total study count: N (primary) + N+1 (influencer, if provided).

### Step 4 — Poll all studies
After ~90 seconds, call `SOMIN:studies-get` with ALL study IDs in one batch.

### Step 5 — Trend analysis
Run the `trend-analysis` skill TWICE if influencer workspace exists:
- Primary trend (brand+comp cohort) → `trends_primary.json`
- Influencer trend (Foodie-directed content cohort) → `trends_influencer.json` — surfaces EMERGING + RISING content signals that the brand+comp side reacts to lagged

Otherwise once on primary. The dual-cohort case contrasts brand-published content with creator-published content — see `references/dual-cohort-trends.md`.

**Prior-year verification (required):** before any tension is presented as RISING or FALLING, run `trend-analysis`'s prior-year pass (same windows, one year earlier) to confirm the direction is a real trend and not a seasonal slope. Carry the UNVERIFIED flag into the deck where the prior year can't be obtained — never render an unverified single-cycle decline as a confident one.

### Step 6 — Whitespace cohort studies
- Cohort A (brand voice): `profileIds: [brandProfileId]`, last 90 days
- Cohort B (competitor coverage): `profileIds: [...competitorProfileIds]`, last 90 days
- **Cohort C (Foodie-directed content proxy)** — IF `influencerWorkspaceId` set: `profileIds: influencerProfileIds`, `filters: influencerFilters`, last 90 days

### Step 7 — Whitespace analysis
Call `whitespace-analysis`. With 3 cohorts → FULL coverage mode; with 2 → PARTIAL. Output: 6-verdict map.

### Step 8 — Insight creation
For top `pillarCount` tensions (typically 3) from whitespace + trend output, call `insight-creation-brand` once per pillar. Pick mix of one WHITESPACE, one PARTIAL/CLAIMABLE, one EMERGING. In a multi-market run this runs **per market** against that market's own whitespace + trend output (see *Multi-market runs*) — pillars are derived independently and are never shared or copied across markets.

**Brief stance:** render the result as the persona→tension→angle→proposition chain in layers (slide blueprint Section 3/5) — persona names and theme IDs are KEPT and shown, because traceability is part of the briefing's credibility. The one-persona-maps-to-many-tensions structure is the point, not an implementation detail.

### Step 9 — Product + propositions
- `SOMIN:products-list` to check; if missing, `product-create` once per product line from `brand.offerings`
- `SOMIN:propositions-create` with all story IDs × focus dimensions. Use singular `promotion` not plural (see `references/somin-tool-notes.md`).
- In a multi-market run, create the product on **that market's own brand profile** and generate propositions **only from that market's own stories** — never reuse one market's product or propositions in another market's deck.
- **Render propositions by their actual content, not by ID.** When a proposition reaches a slide it must show the real fields from the SOMIN record: the **proposition name** (its focus line — what the post executes) and the **insight tagline** (the story line it integrates). A card that reads only "Proposition 1578" is an ID reference, not the proposition — it fails `deck-qa-brand` C8. Retrieve the text with `SOMIN:propositions-list` and print the name + tagline; the ID is supporting metadata, never the whole card.
- **Show every proposition that was generated.** If Step 9 created 9 propositions (3 stories × 3 focuses), all 9 appear in the deck — on dedicated proposition-plate slides per `references/slide-blueprint.md` — not a 3-of-9 subset. A deck that silently drops generated propositions fails `deck-qa-brand` C13.

### Step 10 — Moment generation
Call `SOMIN:moments-create` for each (persona, tension) pair across moment types. Default mix: 3 types per pair → 5 triggers × N pairs × 3 types. Adjust based on supply math against `publishWeeks × cadence`.

### Step 11 — Calendar
Call `content-calendar-build`:
```
--moments moments.json
--cadence <cadence>
--weeks <publishWeeks>     # derived, not user-supplied
--start-date <publishStartDate>
--pillar-weights <derived from whitespace verdicts>
--cultural-anchors <pulled from seasonal moments and locale>
--lead-day tuesday
```

### Step 12A — Competitor creative diversity (STANDARD — always runs, always a main-section slide)

Score creative variety for the brand **and every competitor** with the `content-diversity-scorer` skill in its **cohort mode** (see that skill's § "Cohort mode — brand vs competitors"). Default cut: organic (`PAGES`), `LAST_90_DAYS`, the most recent 28 extraction-successful posts per entity, explicit `profileIds` **and** a per-item `profile.id` purity check. Report, per entity: Meta Diversity (0–100, **higher is more diverse — say so on the slide**), the image-only control, EEC out of n, structural coverage with the < 0.60 "message-only" gate, and cross-posts collapsed. Sort the table by the image-only control when video shares differ. Output `content_diversity.json` + `diversity_worked_example.json` (the brand's most-similar and most-distinct pair, broken out by axis group).

- **Main section:** slide 2 — "Brand and N competitors, scored", every entity on one table, the brand's row highlighted, one note on what drives the ranking (usually media mix — headline vs image-only).
- **Appendix:** the worked calculation (formula, the two extreme pairs by axis group, concept-unification collapse rate).
- **Optional extensions, only when asked:** the paid cohort (`ADS_LIBRARY`, 12 months; Google search text ads score "message-only"; watch sampling windows — a brand whose latest 28 ads sit in one short burst needs a year-spread control beside it) and the in-pillar cut (organic and paid, pillar membership tested on each post's stated `topic`). Never compare a paid score with an organic one.

### Step 12B-pre — Map a creative to every calendar slot

Every calendar slot gets its own concept in Step 12B (below). When concepts are written per pillar rather than per slot, assign each calendar slot the concept that runs on it: best text similarity (all-mpnet-base-v2 cosine) between the slot's trigger + brief message and the creative's hook + home occasion, funnel stage matched to trigger type (emotional / life / seasonal → TOFU, search / micro → MOFU, purchase → BOFU), each creative used at most twice (optimal assignment, `scipy.optimize.linear_sum_assignment`). **Pin by hand** any slot whose cultural anchor or trigger names a specific occasion (a festival, a holiday trip, a school event) to the creative showing that occasion, and **read the result** — the matcher will happily put a lactation creative on a car-seat post. Persist as `calendar_creatives.json` (slot → concept key) with the method string and which slots were pinned. The calendar month pages, the lead-post briefs and the story slide all read from it.

### Step 12 — Brief generation + deck rendering
- For each calendar slot, call `content-brief-brand`. Output: N briefs.
- **Builder order.** `scripts/build_deck.js` renders the **v2** order with six section dividers and reads up to four trend themes as slots (`brand.theme_order`, else the series order). To ship v3, wrap each slide block in its own function and call them in the § "Deck structure — v3" order, and add the v3 slides (story + concept, pillar in creative, calendar month pages, briefs with concept). Whatever builder is used, every figure and label must come from the analysis JSONs — no theme IDs, post counts or study IDs typed into slide code.
- Render the deck. **`scripts/build_deck.js` is intended to be brand-agnostic and data-driven** — it reads `brand.json`, `scope.json` and the analysis JSONs **from the current working directory** (no CLI flags). Put the engagement's JSONs in one directory and run it there:
  ```bash
  cd <engagement-dir>   # holds brand.json scope.json studies_primary.json trends_primary.json
                        # whitespace.json pillars.json personas.json paid.json insights.json
                        # propositions.json calendar.json   (+ optional creatives/ for the Creative Library)
  node /path/to/somin-brand-deck/scripts/build_deck.js
  ```
  Identity (wordmark, palette, audience, market, workspace) comes from `brand.json`/`scope.json`; **every figure** comes from the analysis JSONs; **bespoke copy is data-derived** and can be overridden per slot via an optional `brand.narrative` block. With no `narrative` the deck still renders cleanly and generically. Output path = `scope.output` (else `<Brand>_<Market>_Briefing.pptx`).
  - **Full input + `brand.narrative` override schema:** `references/data-contract.md`.
  - Do **not** copy a prior engagement's *output* deck and string-patch the copy — author voice through `brand.narrative`, never by editing the builder.
- **Layout gates — STRICTLY no overlapping text anywhere, on every deck.** (1) Install the deck's real fonts before rendering any PDF (`fc-list | grep -i <font>`; Google families from npm `@fontsource/<family>`, `.woff` → `.ttf` with fontTools, `fc-cache -f`) — a fallback font re-wraps every line. (2) Wrap `slide.addText` with a fit guard that measures text with the real font's advance widths: a slide headline must fit ONE line (shrink toward ~20pt, else reword), any multi-line box must fit its frame (shrink no further than 85%), otherwise the build refuses to write the deck and names the box. (3) Place value labels relative to their own mark (`bar_x + bar_w + gap`), never at a fixed column x; no per-point data labels on line charts whose series converge; diagram titles outside the shapes. (4) Run `deck-qa-brand`'s C7 overlap gate on the rendered PDF — the deck is not deliverable until it prints `PASS — 0 overlap(s)`. Embed concept visuals as ~640×800 JPEG thumbnails so a deck with a concept on every calendar post stays under the 30 MB delivery limit.
- **Make the SOMIN IDs clickable — required, run after the deck is fully assembled (after the Creative Library slides are in).** The builder renders every study/story/persona/tension/workspace ID as **plain text** on purpose: pptxgenjs emits broken hyperlink relationships (`r:id="rIdundefined"`) on multi-link slides, which fail OOXML validation and make PowerPoint report the file as corrupt. So inject **valid** hyperlinks as a post-build step with `scripts/link_somin.py` (python-pptx, which writes correct relationships) — it builds the ID→URL map from the same working-directory JSONs and links each ID to its own SOMIN record (studies → `/app/a/{ws}/studies/{id}`, stories → `/app/inspire/insights/story/{id}`, persona/tensions → their source study, workspace → `/app/a/{ws}`; angles/product/propositions have no public per-object URL and stay as traceable text):
  ```bash
  python3 /path/to/somin-brand-deck/scripts/link_somin.py \
    --deck <assembled_or_built>.pptx --inputs-dir . --out <final>.pptx
  ```
  Do this on the assembled deck **before** converting to PDF. (The audit-trail caption already states which IDs are linked, so the claim stays true.)
  - **`--inputs-dir` must be the SAME directory `build_deck.js` was run from** (the one holding `studies_primary.json`, `scope.json`, `insights.json`, etc.) — not the engagement's project root one level up. `link_somin.py` now checks for `studies_primary.json`/`scope.json` in `--inputs-dir` and **exits loudly** if either is missing, and prints a warning if the resolved ID map has fewer than 3 tokens. This closes a real regression observed once: pointing `--inputs-dir` at the wrong directory produced no error, just a near-empty token map and a link count that silently dropped from 47 to 18. Don't silence or work around the check — if it fires, the fix is to pass the correct directory.
- Convert to PDF (on the linked deck):
  ```bash
  python /mnt/skills/public/pptx/scripts/office/soffice.py \
    --headless --convert-to pdf /tmp/strategy_deck.pptx
  ```

### Step 12B — Creative concepts on every calendar post (copy + visual, from the SOMIN chains)

Follow the bundled **`creative-concepts`** skill. In short:

1. **Source.** For each calendar slot, take its SOMIN moment trigger, the proposition it executes (name + tagline from `propositions-list`) and its pillar's chain (persona → tension → angle → story, with the verbatim quote). Write nothing that is not supported by these and by the brand facts (`brand.facts`, `brand.offerings`, `service_constraints`).
2. **Write the concept.** Funnel stage from the trigger (emotional / life / seasonal → TOFU, search / micro → MOFU, purchase → BOFU), a subtype from the creative-concepts funnel taxonomy, a hook (7 words or fewer, inside the measured word band), a caption in the brand's measured copy style, a real CTA for BOFU (from `common_ctas_organic` / `common_ctas_paid`), the format the brand's timeline uses, and a **visual idea**: layout (photo, card, split or reel), scene, subject, setting, mood, text zone, an offer badge only where a verified offer number is stated, and shot list for reels. Respect every service constraint.
3. **Visual — schematic (`creative_mode: schematic`).** Draw one schematic per concept with `creative-concepts/scripts/schematic.py`, in the brand palette: the layout, the exact copy, the logo zone (never a drawn logo) and the scene described in words. Label each one "Schematic" wherever it appears. No image or video is generated.
4. **Supplied creatives (`creative_mode: supplied`).** When the user provides finished creatives for some concepts, use them in place of the schematic, labelled "Supplied creative", and apply Step 12B-fit.
5. **Persist** `creatives/concepts.json` (creative-concepts schema; `generated: true` on supplied creatives) and `creatives/<key>.png`. The calendar month pages, the lead-post briefs, the story slides and the Creative Library slides (`build_deck.js`) all read from it.

**Volume.** One concept per calendar post, and at least one TOFU, MOFU and BOFU concept per pillar for the Creative Library. Do not pad with extra subtypes the calendar does not use.

### Step 12B-fit — Creative brand-fit (only when the user supplied finished creatives)

Supplied creatives must sit in the brand's feed without looking foreign; a palette lock and a composited logo are necessary but not sufficient.

**A — Read the brand's current creatives first.** Pull the brand's own organic timeline for the last 6 months (`posts-search`, `source: PAGES`), download every image (`creatives[].images[]` and children), and measure: HSV pixel classes (brand colour, badge colours, neutral, skin, off-palette), median brightness, OCR word count on designed images (4+ words), aspect ratio, and logo size and position. Build a contact sheet of the latest ~48 images, **look at it**, and name the recurring looks (e.g. flat brand-colour card with 3D objects; natural-colour photo; info card) with their share, headline case, text zone, badge style and photo treatment. Persist `creative_style.json` (`looks[]`, `logo`, `badge`, `format`, `words_band`, `font`, `sample`).

**B — Match each supplied creative to an observed look.** Place every supplied creative against the looks named in A (exact hex colours, background, photo colour treatment). Offer, product and price concepts usually belong to the card look; emotional and TOFU concepts to the photo look. Build a contact sheet per pillar, TOFU → MOFU → BOFU, and log `{key: asset_url}` for the audit trail.

**C — Brand-fit QA (gate).** Measure the supplied set with the same metrics and add a "Brand-fit check" appendix slide (criterion · timeline · supplied set · verdict):

| # | Check | Pass when |
|---|---|---|
| C1 | Look mix | Each look's share within ±20 pp of the timeline's |
| C2 | Photography | Photo-look images are natural colour; no brand-colour cast on people |
| C3 | Brightness | Median per look within ±0.15 of the timeline's |
| C4 | Palette | Off-palette share ≤ timeline p90 |
| C5 | Logo | Real asset only; measured size and position |
| C6 | Headline | Copy exact incl. diacritics |
| C7 | Format | The timeline's dominant format |
| C8 | Copy amount | Words on image within the measured band |
| C9 | Offer badge | Only where a verified offer number is stated; claims listed for legal |
| C10 | Clean art | No stray text, digits, logos, signage or third-party brands |

Write `brandfit_qa.json` and tell the user which supplied creatives miss which checks; fall back to the schematic for any they choose not to fix.

### Step 12C — Predicted-performance scoring (only for supplied creatives)

Schematics are layouts, not creatives: **never upload or score them**, and never show a "Predicted performance" slide over schematics. Record `scoring_ran: false, reason: "schematics only"`.

When the user supplied finished creatives, offer to score them: the **`creative-scoring`** skill uploads each image + hook to the user's SOMIN workspace with `posts-upload` (owned content; nothing is published), polls `posts-search` until the asynchronous scoring lands, and flags "Top performer potential" only when the class is ABOVE_AVERAGE **and** the probability is ≥ 0.80. Upload only after the user says yes. If per-asset scores do not land, grade concepts against the brand's own paid corpus (High-minus-Low clickability lift) and label it a corpus-pattern proxy (`score_annotate.py --method corpus_lift`). Record `scoring_ran` / `creatives_scored` / `top_performers` / `scoring_method` in the scope passed to Step 13.

### Step 13 — QA gate (mandatory — deck is not deliverable until this passes)
**Creative brand-fit first.** When the user supplied finished creatives, Step 12B-fit's C1–C10 must PASS before QA is invoked; pass `creative_style.json` and `brandfit_qa.json` to `deck-qa-brand` with the other inputs, and treat any C1–C10 failure as a QA FAIL.
The deck is NOT finished when the PDF renders. It is finished when it has passed QA.

Invoke the **`deck-qa-brand`** skill on the rendered deck. QA is a separate skill with its own responsibility — verifying a finished deck against its own source data — so this orchestrator does not re-implement the checklist; it calls `deck-qa-brand` and passes:
- the rendered PPTX/PDF
- the deck's source data (`whitespace.json`, `trends_*.json`, `studies_*.json` / study registry, `brand.json`, `insights.json`, `calendar.json`)
- the configuration: single vs multi-market, influencer workspace present or not, extra category workspaces or not, and whether this deck was adapted from another market's deck
- the builder source, so QA can separate data-driven slides from hardcoded literals
- the ordering recorded (`scope.ordering`: `v3` default, or `v2` if the client chose it), `content_diversity.json`, `calendar_creatives.json` and `inferred_guideline.json` (palette provenance + banner rule), so QA can check the competitor slide, the creative-per-post calendar and the two organic-timeline rules

`deck-qa-brand` runs its core checklist plus the conditional sections the configuration activates and returns a **PASS** or **FAIL** verdict with a defect list.

- **PASS** → the deck is deliverable. Proceed to delivery.
- **FAIL** → the deck is NOT deliverable. Enter `deck-qa-brand`'s rebuild loop: for every defect, fix the **source JSON or the builder code** (never hand-edit the rendered PPTX/PDF and never patch a lone literal — a hardcoded value that was wrong once must be made data-driven), rebuild the whole deck from Step 12, then re-invoke `deck-qa-brand` and re-run its FULL checklist. Repeat the fix → rebuild → re-QA loop until the verdict is PASS. There is no iteration cap.

Do not deliver, present, or describe a deck as finished before `deck-qa-brand` returns PASS. In a multi-market run, every market's deck runs its own rebuild loop and must individually reach PASS, and `deck-qa-brand`'s cross-deck check confirms no deck inherited another's figures.

## Deck structure — v3 (current default)

**Main section — makes the case and the plan (~16 pages for one pillar; no hard cap, but no slide may repeat a point another main slide already makes):**

1. **Hero** — the finding in one sentence, three numbers read from the data.
2. **Competitor creative diversity** — brand + every competitor (Step 12A). *Standard slide.*
3. **Whitespace, three cohorts** — creators / brand / competitors per territory, with verdicts.
4. **The gate** — trending AND whitespace; which territories clear both.
5. **Where to invest first** — the ranked pillar(s) and the nearest misses.
6. **The insight chain** — persona → tension → angles → stories, as layers.
7. **The stories, each with its concept** — every story card carries the concept the calendar runs most for it.
8. **The pillar in creative** — its TOFU, MOFU and BOFU concepts (schematic or generated); **one slide per pillar**.
9. **Brand permission** — why the brand credibly belongs here.
10. **Integration** — how this extends what the brand already publishes.
11. **Calendar overview** — every slot on one grid, colour-coded by trigger type.
12. **Calendar, one page per month** — every post as its concept thumbnail with hook, date, stage, anchor and trigger; lead posts framed.
13. **Lead-post briefs** — channel, message, CTA and audit chain, with the concept that runs that day.
14. **Recommendations** — three, ranked by what the data supports; the one number to re-check.

**Appendix — the evidence (opens with a single appendix divider; every appendix eyebrow is prefixed "Appendix ·"):** method notes · audience definition · share of voice + engagement · product reality · paid vs organic content mix + clickability lift · the creator trend line · territories examined and set aside · persona + character · all propositions (dedicated plates) · the excluded moment type · brand rules (organic-timeline palette + word band) · diversity worked calculation · predicted performance · the full creative library (every concept, 6 per page) · audit trail.

**No section dividers under v3** (only the appendix divider). The v2 six-part dividers remain available via `scope.ordering: "v2"`.

**What goes to the appendix — the test.** A slide belongs in the main section only if removing it would leave the decision unjustified or the plan un-executable. Charts that restate a point already made on a main slide (a trend line when the gate slide already carries the trend verdict; a share-of-voice chart when the diversity slide already carries the competitor comparison) go to the appendix.

### v2 reference (opt-in)

See `references/slide-blueprint.md` — the **briefing** blueprint. Per the v2 ordering, it opens with Method Notes + Additional Content Territories, then Setup & Method (competitive landscape, audience definition), then Whitespace & Trends (the diagnosis) and selection logic, THEN personas, then the permutation engine as layers. It carries share-of-voice + engagement and prior-year verification, and adds a brand-permission beat and an integration beat. When `influencerWorkspaceId` is provided the deck gains:
- A content-trend chart (emerging signals in Foodie-directed content)
- A 3-cohort whitespace dual-chart (Foodie-directed content + brand + competitor)
- A topicality callout slide from the live-30D influencer study

When the analysis interval is shorter than 90 days, the trend section collapses to a single delta-chart slide (not a 12-month line chart).

**Section dividers (v2 only — OFF under v3; 6 as of v2 ordering — was 5).** `build_deck.js` inserts 6 full-bleed dark title cards splitting the body into named parts — "Setup & Method", "Whitespace & Trends", "The Audience", "The Engine", "Calendar & Execution", "Proof & Recommendations" — each stating the part number, a one-line summary, and 2–4 bullets on exactly what's inside. They are entirely data-driven (brand/audience names interpolate; no hand-tuning per engagement) and sit at the blueprint's own section boundaries, so they hold up regardless of market or pillar count. Disable per-engagement with `scope.section_dividers: false` if the client explicitly doesn't want them — do not hand-edit the generated PPTX to remove them, and do not hand-roll a one-off divider scheme for a single engagement; if the default 6-part grouping genuinely doesn't fit a deck's structure, change `sectionDivider()`'s call sites in `build_deck.js` itself (updating every call's `total` argument together) so every future deck benefits.

**No duplicate pillar-ranking slide (fixed default).** `build_deck.js` renders exactly ONE ranked "Where to invest first" slide, sized dynamically to `pillars.length`. This replaced two separate slides — "market prioritisation" and "whitespace strategic frame" — that showed the identical pillar/verdict data twice back to back, and whose strategic-frame card grid hardcoded exactly 3 fixed-width columns (a real bug for any other pillar count). Do not reintroduce a second pillar-ranking slide in a single-market deck; the merge is a template default, not an engagement-specific edit. (The multi-market *cross-market summary* deck's own per-market strategic-frame slide is a distinct object and still required there — see *Multi-market runs* above.)

**Named creator/influencer panel disclosure (fixed default).** Whenever `scope.influencer_panel.profile_names` is populated, the Method Notes appendix slide adds an "Audience panel" row naming every creator in full (count + names + workspace ID), and the Audit Trail slide's traceability note points to it. A client asking "which creators did you actually analyze?" must be answerable from the deck itself — never leave the panel as an unnamed "content-proxy" black box when real names exist in scope. The row is entirely conditional and omitted (not shown blank) when no panel was used.

## Workflow map

See `references/workflow-map.md` for the full dependency graph.

## Common failure modes

**Briefing-specific (this variant) + shared correctness:**
- **Supplied creatives on palette but not like the brand's feed** — palette match plus a logo is not brand fit. Creatives in a look the brand does not use (brand-colour-drenched scenes, an off-brand headline face, an oversized logo, the wrong format, offers without the brand's badge) fail Step 12B-fit's C1–C10. Measure the brand's own last-6-month timeline and flag the gaps to the user.
- **Writing unaccomplished process steps into the deck** — a deck states findings; it never narrates work that could not be done. Blocked tools, refused uploads, skipped steps and reworded prompts go in the chat reply to the user, never on a slide and never in a headline (e.g. "no creative carried top-performer potential" when per-asset scoring was simply unavailable). Evidence limits that qualify a claim (an UNVERIFIED trend, a small cohort, a proxy score) DO stay on the slide as a qualifier — name the method used ("corpus-lift pattern read"), not the blockage ("per-asset upload blocked").
- **Repetitive main section** — five slides that each restate "one territory qualifies", or a trend line, a verdict table, a Venn and a ranking that all make the same point. Keep the gate and the ranking in the main section, move the rest to the appendix (§ "Deck structure — v3").
- **Calendar without concepts** — a calendar grid of trigger names alone makes the reader cross-reference a library 20 slides later. Every calendar post shows its concept: hook, caption, CTA and visual (Step 12B).
- **Schematic presented as a finished creative** — a schematic is a layout and a written scene, not an image. Label it "Schematic" everywhere; never score it, never call it a render.
- **Creative scene implies a service the brand does not offer** — e.g. a clinician visiting a family home for a hospital that does no home visits. Record `brand.service_constraints[]` before authoring concepts and check every visual idea against them.
- **Palette or copy length taken from anywhere but the brand's organic timeline** — a website palette or a category-typical word count produces creatives that don't match the brand's feed. Both are measured, every run (§ "Two measured rules").
- **Omitting `profileIds` in `posts-aggregate` / `posts-search`** — it does NOT mean "all profiles"; it silently returns a partial workspace (observed: 1,935 posts vs 3,082 for the seven explicit profiles). Always pass explicit IDs for share-of-voice denominators. And the reverse leak: an explicit `profileIds` can still return another profile's items (observed: a Mount Elizabeth query returned 17 Gleneagles ads, and `posts-aggregate` leaked identically) — verify `profile.id` on every item.
- **Headline wraps into the subtitle, or labels overprint marks** — see Step 12 "Layout gates"; `deck-qa-brand` C7 fails any overlap.
- **Personas buried instead of leading the Engine section** — under v2 ordering, personas lead The Audience + The Engine sections (not the whole deck — see "Ordering, v2" above), and within those sections the order is still persona → tension → post evidence. A wall of disconnected tensions with no persona to hang them on reads as implausible to the client, regardless of which section it's in.
- **v2 ordering applied inconsistently (v2 opt-in only)** — a deck where Method Notes/Territories sit at the front but personas are STILL ordered before Whitespace & Trends (or vice versa) is a half-applied reorder, not a deliberate choice. Apply both changes from "Ordering, v2" together, or neither (if the engagement explicitly wants the old personas-first order).
- **Permutation engine hidden** — the persona→tension→angle→proposition chain must be shown as *layers* (one persona → many tensions → many propositions). A flat insight list throws away the coverage/credibility argument the briefing exists to make.
- **Raw post counts on the money slide** — show **share-of-voice + engagement**, not raw counts; raw counts mislead about who is under- vs over-indexing.
- **Directional trend shown as fact without the prior-year pass** — every RISING/FALLING claim needs `trend-analysis`'s prior-year verification; an unverified single-cycle "decline" may be a seasonal downslope. Render UNVERIFIED honestly rather than as a confident decline.
- **Brand inactivity sold as whitespace** — brand-LOW alone is not open ground (it may be a deliberate choice and competitors may be present). See `whitespace-analysis` → "Brand inactivity is NOT whitespace."
- **No brand-permission or integration beat** — competitor absence is not permission to enter. The briefing must say *why the brand credibly belongs* in a space and *how the recommendation extends what the brand already does* — not present a from-scratch plan.
- **Markets treated as equal priority** — rank markets by whitespace size; don't present three markets as one undifferentiated priority.
- **Website-analysis thread on a low-involvement client** — cut the brand-site/traffic thread for FMCG (nobody visits the site; performance marketing routes to sale). Keep it only for high-involvement categories (autos, considered purchases).
- **No post evidence before the recommendations** — show real example posts inline; clickable story links won't be opened.
- **Seasonal triggers invented for year-round pillars** — see `moment-generation` → "Seasonal trigger discipline"; a year-round behaviour (home cooking) carries no Oct/Nov season.

- **Audience-as-demand overclaim** — writing "audience demand", "what Foodies want", "what the audience is asking for", "what Foodies talk about", or "demand-side" anywhere in the deck. SOMIN measured content, not the audience (see "What SOMIN measures" above). Every such phrase is a factual overclaim and must read as content supply: "content made for Foodies", "Foodie-directed content", "what creators publish toward this audience". The `deck-qa-brand` skill's C10 check fails this.
- **Skipping brand extraction** — deck looks generic without real palette
- **Neutral/generic styling defaulted when no brand-guideline skill exists** — absence of a dedicated `<brand>-brand-guideline` skill is not licence to fall back to plain defaults or invented copy conventions. Run the content-inference fallback in "Brand-guideline resolution" against the brand's own SOMIN paid/organic content on `brandProfileId` before ever defaulting to neutral — the brand's real text density, CTA phrasing and format habits are almost always recoverable from its own published content.
- **Comparing cohorts of different sizes at shared % axis** — slide 12 uses dual proportional charts (whitespace-analysis handles; don't override)
- **Calendar size > moment supply** — check supply equation BEFORE calendar-build; add moment types if short
- **Inventing CTAs** — every CTA traces to `brand.facts` or `brand.offerings`
- **Forgetting audit trail slide** — final slide MUST list every study, character, story, product, proposition, moment ID across BOTH workspaces if influencer panel was used
- **Treating influencer signals as brand signals** — the influencer panel is content made FOR the audience by creators; the brand cohort is what the brand published. Different content, never merge them
- **Trend windows too small** — if `analysisIntervalDays / windowCount < 21`, themes won't stabilise; orchestrator rebalances per `references/interval-splitting.md`
- **Hardcoded numbers on summary/headline slides** — every figure shown on a slide (especially the one-page-read / "three numbers" slide and any headline stat) MUST be read from an analysis JSON (`whitespace.json`, `trends.json`), never written as a literal in the builder. A hardcoded stat silently survives market-to-market reuse and goes stale while the data-driven charts update correctly. If a literal must exist, it has to be re-derived per run.
- **Summary slide contradicts detail slides** — the headline/one-page-read slide and the detail slides (whitespace bars, verdict map, cohort cross-check) draw on the same underlying numbers; they must agree. After every build, cross-check the summary slide's figures against the detail slides. A mismatch means a stale literal somewhere.
- **Reusing the builder across engagements** — `scripts/build_deck.js` embeds no client and reads everything from the working-directory JSONs, so reuse is the intended path: point it at the new brand's `brand.json`/`scope.json`/analysis JSONs (see `references/data-contract.md`). Author the new voice through `brand.narrative`, never by editing the builder. Do **not** instead copy a prior engagement's *output* deck and patch its copy strings — patched copy leaves stale figures behind the new words.
- **Chart status labels not derived from the data** — a trend status (Rising / Falling / Sustained) is a claim about a line. Compute every status label from the series' actual values; never assign it independently. A "Rising" label on a falling line is a defect the `deck-qa-brand` skill will fail.
- **Chart axis maximum hardcoded** — never type a fixed `valAxisMaxVal` (e.g. 60, 80) into the builder. Compute every line/bar chart's axis maximum from the data: `max(all series values) × ~1.15` for headroom. A hardcoded axis fits the deck it was written for and silently clips the next market whose data runs higher — peaks shoot off the top of the chart. `deck-qa-brand` C4 fails this.
- **Reference URLs not clickable** — the brief requires every SOMIN insight/study/story/post to be referenced by its URL. Emit each reference as a real hyperlink in the PPTX, not plain text. Post references must resolve to the specific post, with its visual where layout allows. On the **audit-trail slide**, link every ID **that has a public SOMIN URL**: workspaces (`cloud.somin.ai/app/a/{wsId}`), studies (`…/a/{wsId}/studies/{studyId}`) and stories (`…/inspire/insights/story/{storyId}`). Persona, tension, angle, character, **product, proposition and moment** IDs have **no per-object public URL** — render them as plain IDs and note they are *traceable inside the workspace* (the builder does this automatically). Do **not** place a blanket "every ID is a live link" caption above plain-text IDs; scope the caption to what is actually clickable. The **page footer** "somin.ai" must be a live link on every slide. A traceability slide whose *linkable* IDs are styled-but-dead text fails `deck-qa-brand` C5.
- **Chart unreadable without context** — a line or bar chart must let a first-time reader quantify it. Either show a labelled axis or put a value label on each data point. A chart with a hidden axis AND no data labels — bare shapes the reader cannot put a number to — is a defect even if the geometry is accurate. Small-multiple panels especially: a row of mini-charts on a shared hidden axis needs point labels on every panel so levels can be read and compared. `deck-qa-brand` C4 fails this.
- **Delta notation that cherry-picks the peak** — writing a trend as "X → Y" where Y is the series' high point rather than its final value. The arrow implies an endpoint; using the peak misrepresents the trajectory. Show the true start→end and note the peak separately ("23 → 55 · peak 89"). `deck-qa-brand` C4 fails this.
- **Headline is consultant-register filler, not the finding** — every slide headline should state what the slide actually shows, in plain words. Do not reach for borrowed strategy-framework phrases ("where to play / how to play", "win the right to play", "north star", "the X imperative", "unlock / unpack / double-down") — they sound strategic but carry no specific finding and could sit on any deck. The same applies to on-slide card labels and eyebrows: "THE TERRITORY", not "WHERE TO PLAY". A punchy headline is fine when it states a real finding; it fails when cleverness substitutes for substance. `deck-qa-brand` C9 fails this.
- **Logo / wordmark rendered off-spec** — the SOMIN wordmark is the single word "SOMIN" as two tight tonal groups: "SO" teal `#2DBF9C`, "MIN" `#16201F` on light / `#FFFFFF` on dark, with NO space and NO wide tracking. Never render it in one flat colour, never space the letters out, never write "S O MIN". In PPTX, use two text runs (`"SO"` + `"MIN"`, no space) with small `charSpacing` (~0.4). 
- **Supplied creative carries a wrong logo or off-palette colour** — every supplied creative must use the brand's real logo and only the brand's palette; flag any that do not (Step 12B-fit).
- **Comparison slide whose columns do not differ** — an N-up slide that sets out to compare markets (or pillars, segments, periods) must make the compared dimension actually vary. Two failure shapes: (1) the hero stat or label is identical across every column — three "1 of 6" tiles read as a layout error and carry no information after the first; the varying dimension should BE the hero number. (2) columns mix incompatible metrics or units under one headline — e.g. three columns showing a ratio and the fourth a raw count — so nothing is comparable. Before shipping a comparison slide, check: does the hero number differ column to column, and is it the same metric and unit everywhere? If a stat genuinely is uniform across all columns, that uniformity is the story — state it once in prose, do not repeat it as N identical tiles. `deck-qa-brand` C11 fails this.
- **Inconsistent category colour-coding** — every recurring category (each whitespace verdict, each pillar) must use ONE colour and ONE unambiguous label everywhere it appears across the deck. Define the colour-to-category map once and reuse it; never let a category change colour between slides.
- **Platform objects shown without their real fields** — when a slide presents a SOMIN object (proposition, study, moment), render that object's actual fields retrieved from the API. Never invent content for it or silently drop its defining fields.
- **Propositions shown as bare ID references** — a proposition card that prints only "Proposition 1578" (or just the focus type) shows the ID, not the proposition. Every proposition on a slide must carry its real name (focus line) and its insight tagline, retrieved via `propositions-list`. The ID is metadata, not the content. `deck-qa-brand` C8 fails an ID-only card.
- **Only a subset of generated objects reaches the deck** — if the analysis generated 9 propositions, 3 insight chains and N moments, the deck must show all of them (propositions on dedicated plate slides per the blueprint). Quietly displaying 3 of 9 propositions, or dropping a pillar's chain, is a completeness defect — `deck-qa-brand` C13 fails it.
- **Reduced-scope deck shipped as the full deliverable** — skipping the trend windows, moments or content calendar produces a ~14-slide deck, far short of the standard 35–45 (main section + appendix). That is a legitimate option only when *declared to the user up front* with the slide-count consequence (see *Scope discipline*). Building the short deck silently — especially because publish dates or an interval were not supplied — and presenting it as the complete strategy deck is a defect; `deck-qa-brand` C13 fails a deck whose section coverage is below its agreed scope.
- **Body content colliding with the footer band** — the page footer and page number occupy a reserved strip at the bottom of every slide. Captions, footnotes, chart labels and the last row of any card grid must clear it. Recurring overflow into the footer is a layout defect; size card grids and place footnotes against the footer band's top edge, not the slide edge. `deck-qa-brand` C7 fails footer collisions.

- **Predicted-performance step mishandled** — (a) showing a "Top performer potential" summary slide when **no** creative scored above-average ≥ 0.80 (skip it; `score_annotate.py` enforces this). (b) Scoring schematics — only finished creatives the user supplied can be scored. (c) Calling the scores "results" — they are pre-launch *predictions*. (d) Enumerating winners with the `clickability:"High"` filter instead of retrieving every uploaded postId and thresholding. (e) Giving up when `posts-search` returns empty — scoring is asynchronous; poll patiently. (f) Uploading images to the user's workspace without asking. See the `creative-scoring` skill.

## Token discipline

- Most token-expensive skill in the library — use deliberately
- All intermediate JSONs on disk; pass paths between scripts
- `build_deck.js` (data-driven pptxgenjs, ~750 lines) and `creative-concepts/scripts/schematic.py` execute via bash — never read them into context