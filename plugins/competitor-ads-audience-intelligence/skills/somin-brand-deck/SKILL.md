---
name: "somin-brand-deck"
description: "Builds a SOMIN brand briefing deck (competitor creative diversity, whitespace and trend gate, SOMIN insight chains, propositions, moments, a content calendar with a creative concept on every post). Requires the SOMIN connector. Concepts are Claude-written copy plus schematic visuals. Use for a brand briefing, strategy deck or where-to-play deck."
---

# SOMIN Brand Deck — briefing orchestrator

Chains brand extraction, SOMIN studies, trend and whitespace analysis, insight chains, propositions, moments, a calendar and creative concepts into one **briefing deck** for the brand and its market leaders. The job is to help them decide where to play. A run takes 20–60 minutes, mostly waiting for SOMIN studies.

**Stance: rigour + audience.** The main section makes the case and the plan; an appendix proves it. Open with the competitor read and the whitespace-and-trend gate, show the persona → tension → angle → proposition chain as layers (one persona, many tensions, many propositions: that permutation is the credibility argument), carry share-of-voice and engagement rather than raw counts, add a brand-permission beat and an integration beat, rank markets by whitespace size, and show every calendar post with its creative concept.

**Don't call** for partial requests: for whitespace only, call `whitespace-analysis` directly.

## Step 0 — Connections

1. **SOMIN is required.** Load the SOMIN tools with ToolSearch (`+somin workspaces-list`) and call `workspaces-list`. If none load, or the call fails with an authentication error, stop: tell the user this skill runs on SOMIN data and needs the SOMIN connector (https://cloud.somin.ai/mcp) connected and signed in. Never build any part of the deck from web search, memory or general knowledge.
2. Concepts are Claude-written copy plus a schematic visual; record `creative_mode: "schematic"` in `scope.json` (or `"supplied"` when the user provides finished creatives).
3. Never use a browser to scrape ad libraries, social platforms or listening tools in place of SOMIN data.

## What SOMIN measures — read before writing any slide copy

SOMIN detects concepts from **content**: what posts are about and who they were made for. It does not observe the audience. So the deck never says "audience demand", "what X want", "what the audience is asking for" or "consumers want". Say "content made for X", "X-directed content", "what creators publish toward this audience". A whitespace gap is a **content-supply gap**, not unmet demand. The only audience-side signal is engagement volume, and only when citing it may the deck say an audience "reacted". A creator panel is a content proxy, never the audience itself.

## Inputs

Required: `workspaceId`, `brandProfileId`, `competitorProfileIds`, `clientWebsiteUrl`, `publishStartDate`, `publishEndDate` (calendar weeks are derived).
Optional: `clientScreenshot`, `analysisStartDate` (default 12 months before end), `analysisEndDate` (default today), `cadence` (default 3 posts/week), `influencerWorkspaceId` + `influencerProfileIds` + `influencerFilters` (a creator panel for the third cohort), `pillarCount` (default 3).

Derived: `publishWeeks = ceil((publishEndDate − publishStartDate) / 7)`; trend windows per `references/interval-splitting.md`.

## Two rules measured from the brand's own organic timeline (every run)

1. **Palette.** Pull the brand's recent organic posts (`posts-search`, `source: PAGES`, `sortBy: "date"`, `sortDir: "DESC"`, `LAST_90_DAYS`, widening in fixed steps only if thin), download the thumbnails at `creatives[].images[].url` (and `children[]`), flatten transparency onto white, and sample dominant colours (k-means). This palette drives the schematics and the deck chrome. Record `palette_provenance: "pixel_sampled_organic"`, the post count and the window.
2. **On-image word band.** OCR the brand's designed organic creatives (confidence ≥ 70, at least 4 words, brand-lockup words excluded) and record the median and a band (e.g. median 10, band 7–14); measure paid the same way when the brand advertises. Every concept's headline plus CTA sits inside this band.

Persist both in `inferred_guideline.json` and merge into `brand.json`. Disclose both on the Method Notes and Brand Rules slides.

## Brand guideline and creative conventions

In priority order: (1) a dedicated `<brand>-brand-guideline` skill if one exists; (2) `brand-extraction-from-web` (always run: the only source of verified facts, offerings and real taglines); (3) when no guideline skill exists, infer conventions from the brand's own SOMIN content: tone words from `concepts-search` (`TONES`, `source: PAGES`, `LAST_YEAR`); from a recent `posts-search` sample (read captions at `creatives[].texts[].content`), measure caption length (minimal / moderate / dense), the real recurring CTAs (organic and paid kept apart: organic CTAs are usually engagement prompts, paid CTAs transactional), hashtag and emoji habits and dominant format. Record the real sample size and window; never pad it. Save as `brand.inferredGuideline` and say on Method Notes that the guideline was inferred from N organic + M paid posts.

**Service constraints.** Before writing any concept, record in `brand.json → service_constraints[]` what the brand does not offer that a scene could imply (e.g. a clinic with no home visits: no clinician shown inside a home). A concept that implies such a service is a defect.

## Multi-market runs

One full run of Steps 1–13 **per market**. Each market derives its own pillars, chains, characters, products, propositions, moments, calendar and deck from its own data; never copy any of them across markets. Convergence is an output, never an input: if two markets independently land on the same territory, say so as an observed finding and don't extend it to a market that diverged. A cross-market summary deck shows each market's own lead pillar (N columns), never one shared frame, and a market that didn't surface a territory gets its own cell value (e.g. "NOT SURFACED").

## Scope discipline

The default deliverable is the **full** briefing: trend windows with prior-year verification, whitespace, insight chains, propositions, moments, the dated calendar and every briefing beat (competitor diversity slide, audience definition, share of voice + engagement, brand permission, integration, market prioritisation, audit trail), about 35–45 slides for one pillar across main section and appendix. If inputs are missing, use the defaults and run the full chain. If any layer will be skipped, tell the user first (which layers, why, the slide-count consequence) and record the agreed scope in `scope.json`. Never present a reduced deck as the complete briefing.

## The workflow

1. **Brand extraction + guideline** (above). Output `brand.json`.
2. **Trend windows** per `references/interval-splitting.md`. Output `trend_windows.json`.
3. **Trend studies.** For each window, `studies-create` with `profileIds: [brand, ...competitors]`, the window's dates and `generationOptions: [{reportType: "persona", minClusters: 3}, {reportType: "tensions", minClusters: 4}]` (some connectors name the second type `pain_points`). Fire all in parallel; save IDs to `studies_primary.json`. With a creator panel, run the same windows on it plus one last-30-days study.
4. **Read the studies** with one `studies-get` call after about 90 seconds; re-read only the pending ones.
5. **Trend analysis** with `trend-analysis` (once per cohort). Run its **prior-year pass** before any tension is called RISING or FALLING; otherwise label it UNVERIFIED.
6. **Whitespace cohorts**, last 90 days: brand only, competitors only, and the creator panel when present.
7. **Whitespace analysis** with `whitespace-analysis` (3 cohorts = full mode; 2 = partial, where the strongest verdict is "possible whitespace — unverified").
8. **Insight chains.** For the top `pillarCount` tensions (ideally one WHITESPACE, one PARTIAL/claimable, one EMERGING), run `insight-creation-brand` once per pillar. Persona names and theme IDs stay visible: traceability is part of the briefing.
9. **Products + propositions.** `products-list`; if missing, `product-create` per product line from `brand.offerings`. `propositions-create` with every story × focus (singular `promotion`; see `references/somin-tool-notes.md`). Show every generated proposition by its real name and tagline from `propositions-list`, never as a bare ID.
10. **Moments.** `moments-create` for each persona × tension across moment types, enough triggers for `publishWeeks × cadence` (see `moment-generation`).
11. **Calendar** with `content-calendar-build` (cadence, weeks, start date, pillar weights from the whitespace verdicts, cultural anchors from the seasonal moments and locale).
12. **Competitor creative diversity** (always; a main-section slide). For the brand and every competitor, take the most recent 28 organic posts (`PAGES`, `LAST_90_DAYS`, explicit `profileIds`, and keep only items whose `profile.id` matches). Represent each post by its SOMIN concept tags (topic, content type, tones, image objects, composition, visual representation) plus its caption, collapse cross-posts of the same creative, and score **Meta Diversity = (1 − mean pairwise similarity) × 100** (Jaccard over tag sets; higher is more diverse — say so on the slide). Report n per entity, and add an image-only score when video shares differ. Main section: one table, the brand's row highlighted, one note on what drives the ranking. Appendix: the worked calculation with the brand's most similar and most distinct pair.
13. **Creative concepts on every calendar post** with `creative-concepts`: stage from the trigger (emotional / life / seasonal → TOFU; search / micro → MOFU; purchase → BOFU), a hook of 7 words or fewer inside the word band, a caption in the brand's copy style, a real CTA on BOFU, the brand's format, and a visual idea that respects every service constraint. Schematics are labelled "Schematic"; supplied creatives "Supplied creative". Reel concepts can also get a schematic animatic (see `creative-concepts`), delivered beside the deck when the user wants one. At least one TOFU, MOFU and BOFU concept per pillar. Save `creatives/concepts.json` and one visual per concept in `creatives/`, named by its key.
14. **Briefs** for each calendar slot with `content-brief-brand`.
15. **Build the deck** with the session's own slide tools (a slide-deck artifact when offered, otherwise a PowerPoint file via the pptx skill), in the order below. Every figure, label and ID comes from the analysis JSONs. No overlapping text: a headline fits one line, value labels sit by their own bar or point, nothing enters the footer band; render and look at every slide. Link SOMIN references: studies → `/app/a/{ws}/studies/{id}`, stories → `/app/inspire/insights/story/{id}`, personas and tensions → their source study, workspace → `/app/a/{ws}`. Export a PDF alongside.

**Supplied creatives only.** When the user supplies finished creatives: check them against the brand's last-6-month looks (palette, photo treatment, brightness, format, logo size and position, words on image, offer badges only where a verified offer is stated) and tell the user which miss; and, if they agree, upload them with `posts-upload` and read the predicted clickability from `posts-search` (it arrives asynchronously). Flag "Top performer potential" only when the class is ABOVE_AVERAGE **and** the probability is ≥ 0.80, call scores predictions, never results, and skip the summary slide when none qualify. Schematics are never uploaded or scored.

## QA gate (the deck is not deliverable until this passes)

Check each item against the source data, fix at the source, rebuild and re-run the whole list until nothing fails.

1. **Data tracing.** Every figure, label, trend word and verdict matches the JSONs; trend words are computed from the series; the summary slide agrees with the detail slides.
2. **Charts.** Labels sit on their own mark; axis maxima come from the data (about max × 1.15); legends match; a first-time reader can quantify every chart; deltas read start → end ("23 → 55 · peak 89"), never start → peak.
3. **Layout.** No overlaps, no headline wrapping into the subtitle, nothing in the footer band.
4. **Completeness.** The diversity slide is in the main section; every generated proposition, chain and moment in scope reaches the deck; every calendar post shows its concept; the delivered scope matches `scope.json`.
5. **Quotes and IDs.** Every quote appears word for word in its study theme; every linked reference opens the right record; IDs without a public page are plain text, and the caption claims only what is clickable.
6. **Brand rules.** Palette and word band measured from the organic timeline; copy respects `service_constraints`; one colour and label per category across the deck.
7. **Honest claims.** Content supply, never audience demand; brand-LOW alone is not whitespace; UNVERIFIED trends stay labelled; no slide narrates a step that failed or was skipped (that goes in the chat reply); headlines state the finding, not framework filler.
8. **Multi-market.** No market deck inherits another's figures or objects; a cross-market summary shows per-market divergence.

## Deck structure — v3 (default)

**Main section** (about 16 pages for one pillar; no slide repeats another's point):
1. Hero — the finding in one sentence, three numbers from the data.
2. Competitor creative diversity — brand and every competitor.
3. Whitespace, three cohorts — creators / brand / competitors per territory, with verdicts (dual proportional charts when cohort sizes differ).
4. The gate — trending AND whitespace; which territories clear both.
5. Where to invest first — the ranked pillar(s) and nearest misses (one ranking slide only).
6. The insight chain — persona → tension → angles → stories, as layers.
7. The stories, each with its concept.
8. The pillar in creative — TOFU, MOFU and BOFU concepts; one slide per pillar.
9. Brand permission — why the brand credibly belongs here.
10. Integration — how this extends what the brand already publishes.
11. Calendar overview — every slot on one grid, coloured by trigger type.
12. Calendar, one page per month — every post as its concept with hook, date, stage, anchor and trigger.
13. Lead-post briefs — channel, message, CTA, audit chain and that day's concept.
14. Recommendations — three, ranked by what the data supports, plus the one number to re-check.

**Appendix** (one divider; every eyebrow prefixed "Appendix ·"): method notes (including the named creator panel when one was used) · audience definition · share of voice + engagement · product reality · paid vs organic mix + clickability lift · creator trend line · territories set aside · persona + character · all propositions · excluded moment types · brand rules · diversity worked calculation · predicted performance (supplied creatives only) · full creative library · audit trail (every study, character, story, product, proposition and moment ID).

A slide belongs in the main section only if removing it would leave the decision unjustified or the plan unexecutable. A v2 order (setup and method first, six section dividers) is available only when the client asks for it; record `scope.ordering`.

## Notes

- Always pass explicit `profileIds` to `posts-search` / `posts-aggregate`.
- Check moment supply against calendar slots before building the calendar.
- Every CTA traces to `brand.facts` or `brand.offerings`; never invent one.
- Never merge creator-panel signals with brand signals.
- Keep every intermediate JSON on disk; each step reads the files the previous step wrote.
