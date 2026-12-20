---
name: "competitor-product-market-insights"
description: "Builds a multi-market competitor product, offer and marketing-insights dashboard from SOMIN data, with competitor websites as an optional extra channel: offers, discounts, launches, a launch radar, customer needs, incentive types, monthly trends, advertiser deep-dives, trending whitespace and TOFU/MOFU/BOFU insight chains with creative concepts. Every insight opens the real posts behind it. Requires the SOMIN connector. Use to monitor competitors' offers, promotions or launches across markets, for a regional competitor or product dashboard, or as the engine behind somin-strategy-and-tactical-insights."
---

# Competitor product & market insights dashboard

> **Requires the SOMIN connector.** Before anything else, load the SOMIN tools with ToolSearch (`+somin workspaces-list`). If none load, stop and tell the user this skill runs on SOMIN data and needs the SOMIN connector (https://cloud.somin.ai/mcp) connected and signed in. Never substitute web search, scraping or general knowledge for SOMIN data.

This skill builds one published dashboard for a regional team. It has two views, each split by vertical (e.g. mobility vs food) and by market:

- **Product & market insights**, for analytics, product and market-insights teams.
  - KPIs and computed insight cards for the recent period and for month-on-month trends.
  - The advertiser table. Each row opens an advertiser dashboard with its products, offers, incentives, needs, content types, channels, monthly trends and content.
  - Share of paid presence and of organic response.
  - Customer-need and incentive distributions, with the focal brand's own share against its rivals'.
  - Offer and product heatmaps by advertiser, each with a row of rivals' organic change against the previous 90 days.
  - "Companies named in content": which competitors, tech partners and industry bodies each advertiser names.
  - A weekly and monthly launch radar.
  - A first-seen table of new offers and products.
  - Monthly trend heatmaps.
  - The latest competitor moves.
- **Marketing**, for marketing teams.
  - A monthly whitespace map per market and vertical, with trending lanes.
  - Insight chains per market × vertical × paid/organic, plus one per trending whitespace lane: signal → SOMIN insight → opportunity → What to Build (TOFU / MOFU / BOFU).
  - Each stage carries a creative concept (copy plus a schematic visual) and the real posts it learns from.

Each advertiser dashboard also carries an "On its website" block (main promise, AI claims, pricing, call to action, proof point, capabilities claimed, page previews) when the website step ran.

The page has global filters for channels (paid and organic tick boxes, plus a Website tick box, off by default, when the website step ran), period (recent vs full window), offering type (products vs services), segment (B2C vs B2B) and incentive type. Every insight, bar, cell and row opens a content plate of the posts and ads that produced it.

## Non-negotiables (why the dashboard is trusted)
1. **Only SOMIN data, plus the vendors' own websites when the Website channel is on.**
   - Website items come only from first-party pages an agent actually fetched. Each one opens its page, and the Website channel is off by default, so every default number stays SOMIN-only.
   - Every number is computed by the scripts.
   - Every quote is copied from a SOMIN study theme or story.
   - Every example is a real post or ad the viewer can open.
   - Chain writers work only from evidence packets, and `validate_chains.py` enforces it.
   - If something is missing (no studies in a market, no ads for a brand), the page says so. Nothing fills the gap.
2. **Every claim opens its evidence.** Keep the evidence ids on every card, lane and chain.
3. **The verdict ceiling stays.** With only brand and competitor cohorts, the strongest whitespace verdict is "POSSIBLE WHITESPACE — UNVERIFIED". Say what would confirm it.
4. **Brand-safe creative.** Concepts are written only from the chain and its SOMIN insight. Schematics show a logo zone rather than a drawn logo, and CTAs are the brand's real ones.

## Before you start: settle these (ask once, in one AskUserQuestion round, only for what you cannot find)
- **SOMIN workspaces.** Which workspace holds the competitor pages, and which per-market workspaces hold Perspective Studies and stories. Call the SOMIN `workspaces-list` tool first and propose the answer.
- **Focal brand**, and its short name as it appears in page names.
- **Markets and verticals.** Derive markets from the "(MK)" suffixes in page names. Ask which verticals the team splits by and draft keyword regexes, local languages included.
- **Window.** Default: the 12 months ending today, with a recent period of 90 days.
- **Brand look.** Use an installed `<brand>-brand-guideline` skill if one exists. Otherwise infer the theme from the focal brand's own SOMIN organic feed in its home market (look at 15–25 top post thumbnails: colour field, type style, CTA shape, people and settings). Use the logo only if the user attached one, and set `provenance` in theme.json.
- **Website channel.** Default: on, global (each vendor's main international site). List the vendors with their domains, main vertical and SOMIN page name in `spec.website` (see `references/spec.md`); propose the list from the competitor pages and the focal brand, and ask only about vendors whose domain you cannot find. Per-market local sites are possible but cost two to three times the pages, so offer them rather than default to them.
- **NEW tags.** If this build adds modules for a team that has already seen an earlier version, set `spec.new_note` (e.g. "were added after the 23 Oct feedback"). The page then tags those modules with NEW. Leave it empty on a first build.
- **Creative concepts.**
  - Default: one TOFU, one MOFU and one BOFU concept per chain. "None" is fine and the page adapts.
  - Each concept is copy plus a schematic visual.

Tell the user the run takes a few hours (mostly SOMIN harvesting), then work through it. Set up a task list with the steps below.

## Setup
This skill ships with `scripts/`, `assets/` and `references/` next to this file. If they are missing, only the instructions were installed. Ask the user to add the `competitor-product-market-insights.skill` package, because the pipeline cannot run without its scripts.
```bash
SK=<this skill's directory>            # contains scripts/, assets/, references/
RUN=<scratchpad>/cpmi_<brand>/          # one run directory per dashboard
mkdir -p $RUN/raw/inline $RUN/expr/renders && cd $RUN
cp $SK/assets/spec_example.json spec.json     # then edit: references/spec.md documents every field
cp $SK/assets/theme_example.json theme.json   # then edit tokens and fonts (and add logo.png if supplied)
```
Run every script from `$RUN` as `python3 $SK/scripts/<name>.py`. They all read `spec.json` via `cfg.py`.

## Workflow

**1. Resolve.**
- Call the SOMIN `profiles-list` tool for each source workspace.
- Write `profiles.json` as `[{id, name, workspace_id}]`, keeping SOMIN's page names.
- Fill spec.json: aliases for spelling variants, `brand_verticals` for single-vertical brands, regulators, and `profiles` overrides for pages with no "(MK)" suffix.

**2. Harvest (parallel subagents).**
- `python3 $SK/scripts/brief.py harvest` writes one brief per market to `briefs/`.
- Launch one general-purpose agent per brief in a single message, with the prompt "Read <brief path> and follow it exactly." Split very large markets into two profile groups.
- Each agent pulls monthly slices of organic posts and ads, extracts them into `raw/<MK>_<ws>.jsonl` with `extract.py`, and gates each profile against `posts-aggregate`.
- Review the gate tables. Re-brief any profile more than 2% short.

**3. Merge and check coverage.**
- `python3 $SK/scripts/merge.py` prints the organic platform × month table, the ads moved by country code, placeholder ads and the per-post vertical split of multi-vertical brands.
- A platform whose counts start mid-window goes into `like_for_like_exclude`. Add any piled-up placeholder ad date to `placeholder_dates`.
- Sanity-check the vertical split (e.g. a delivery brand coming out 40% mobility means the keywords need work), then re-run.

**4. SOMIN insight inventory (subagent, can run during step 2).**
- `python3 $SK/scripts/brief.py inventory`, then one agent writes `somin_insights.json` (studies, themes and stories per market workspace).

**5. Insights.**
- `python3 $SK/scripts/insights.py` writes `insights_recent.json` and `insights_trend.json`.
- Read a sample of cards per market. If a taxonomy is wrong for the category (offer and product families default to super-app terms), override it in spec.json and re-run.

**6. Whitespace.**
- `python3 $SK/scripts/whitespace.py` writes `whitespace.json`.
- Look at each market's trending lanes. Corporate or generic lanes that slip through are a reason to tighten `generic_lanes` or `tactic_lane_regex`. Do not hand-edit results.

**7. Packets.**
- `python3 $SK/scripts/packets.py` writes `chain_packets.json`, `ws_packets.json` and `ctas.json` (the focal brand's real CTAs per market).

**8. Chains (parallel subagents).**
- `python3 $SK/scripts/brief.py chains` (6 packets per brief) and `python3 $SK/scripts/brief.py ws`.
- Launch one agent per brief. Each writes `chains_<n>.json` or `ws_chains.json` and must finish with the validator at 0 errors.
- Then re-run `python3 $SK/scripts/validate_chains.py chains chains_*.json` and `... ws ws_chains.json` yourself.
- Read the warnings. A warned number is fine only if it is simple arithmetic on packet figures.

**9. Creative concepts (skip if the user chose none).** Follow the `creative-concepts` skill for the copy and visual rules.
```bash
python3 $SK/scripts/build_page.py
python3 $SK/scripts/concepts.py build             # expr/concepts_chains.json, concepts_ws.json + pillar maps
```
- Open both concept files and enrich every concept from its own chain: the visual scene, subject, setting, mood, layout (photo, card, split or reel), format and text zone. Keep the hook (7 words or fewer), the caption in the brand's copy style and the real CTA. Add nothing the chain and the brand facts do not support.
- `python3 $SK/scripts/concepts.py schematic` draws one schematic per concept into `expr/renders/`.
- Then run `python3 $SK/scripts/concepts.py status` and `python3 $SK/scripts/contact_sheet.py`. Open every sheet and compare each visual with its hook. Fix mismatches before anything ships.

**10. Thumbnails.**
- `python3 $SK/scripts/thumbs.py` picks evidence posts first and caches small JPEG data URIs. It is resumable, and the page works without them.

**11. Encode and build.**
- `python3 $SK/scripts/encode.py && python3 $SK/scripts/build_page.py` writes `site/index.html`, `site/data/*`, `site/t/*` and `site/x/*`.

**11b. Website channel (skip if the user chose none).**
- `python3 $SK/scripts/web.py brief` writes `web/lists.json` (the allowed tag values, taken from this run's meta) and one brief per vendor group (`briefs/web_<n>.md`, 8 vendors each).
- Launch one general-purpose agent per brief in a single message. Each reads the homepage, product, pricing, security and integrations pages and the release notes, writes a vendor profile and one tagged item per page and per product update to `web/out_<n>.json`, and validates its tags.
- Read each agent's reply. If one only read homepages, send it back for the product, pricing and security pages before building. The focal brand's own site matters most, because every gap is read against it.
- `python3 $SK/scripts/web.py build` writes `site/data/w.json`, `site/data/x_<MK>_WEB.json` and `site/data/sites.json`. Fix any "NOT MAPPED" vendor in `spec.website.vendors[].profile` and re-run.
- `python3 $SK/scripts/web.py snap` screenshots every page into `site/w/` and drops block and error pages (Cloudflare challenges, 403s, "Access denied"). Expect 10–20% without a preview. Look at a contact sheet of `site/w/` before publishing.
- `python3 $SK/scripts/web.py mentions` writes `site/data/mn.json` for the "Companies named in content" heatmap (it does not need the website step). Override the entity list with `spec.mention_entities` if the defaults miss the category's partners.
- `python3 $SK/scripts/web.py check` prints items per vendor and preview coverage.

**12. QA.**
- Tick the Website box and check that the KPI tile, the advertisers' Website column, the needs and incentive bars and the first-seen table pick website items up, and that an advertiser dashboard shows its "On its website" block with previews.
- `python3 $SK/scripts/qa_render.py` serves the site locally, clicks through both views on desktop (light) and phone (dark), and fails on page errors or horizontal scroll.
- Open the screenshots in `qa/` with Read and look at them.
- Spot-check three insight cards against their plates: the number in the card should be visible in the evidence.

**13. Publish.**
- `python3 $SK/scripts/split_publish.py` writes `pub_p1.json` … (each within 60 MB and 240 files).
- Publish part 1 with the Artifact tool: `file_path=$RUN/site/index.html`, `files=<pub_p1 map>`, `root=$RUN/site`, an icon such as "chart", and a one-line description.
- Publish parts 2…n to the same URL, passing `url` and the same file_path.
- To update an existing dashboard later, pass its `url`. Use `--previous pub_manifest.json` so stale files get removed.

**14. Hand over.** Send the user the artifact card with a short summary: markets, verticals, window, item count, and the three or four strongest findings, each one a card they can click. Add one honest caveat, such as missing studies in a market or late paid tracking. Save a short run note to the project if one is attached.

## Working notes
- **Brief subagents with the files in `briefs/`.** They are self-contained, so agents never need this conversation. Run independent agents in one message so they work in parallel.
- **Keep large tool outputs out of your context.** Load saved files with python and print compact summaries.
- **Add new analysis inside the existing sections, not as a separate tab.** Teams read the report section by section; a module that sits apart gets skipped. Put a new measure next to the chart it qualifies (a column, a marker, a footer row) and tag it with NEW through `spec.new_note`.
- **Re-running is cheap after the harvest.** Every step after step 3 takes seconds to a minute. Change spec.json and re-run from the step it affects rather than patching outputs.
- **When the user asks "why does this card say X",** open the evidence plate logic in `references/method.md` and answer from the data.
- **Adapt the analysis to the user's job.** Product and analytics leads care most about offers, launches, first-seen dates, incentive types, offering or segment splits and, with the Website channel ticked, what competitors claim and ship on their sites. Marketing leads care about whitespace and the chains. Lead your summary with what their role acts on.

## Reference files
- `references/spec.md`: every spec.json and theme.json field, plus the profiles.json and somin_insights.json shapes.
- `references/method.md`: metric definitions, derived fields, insight thresholds, the whitespace rubric and trend classes. Read it before explaining or changing any rule.
- `references/run-lessons.md`: build notes for large runs (monthly slices, shared advertisers, placeholder dates, visual mismatches, publish limits). Read it before step 2 and before step 13.
- `references/website-brief.md`: the website-channel agent brief (filled by `scripts/web.py brief`).
- `references/harvest-brief.md`, `inventory-brief.md`, `chain-brief.md`, `ws-chain-brief.md`: subagent brief templates. Fill them with `scripts/brief.py`.
- `assets/spec_example.json`, `assets/theme_example.json`: an illustrative run for the fictional brand Northwind (6 markets, mobility and food).
- `assets/template_body.html`, `assets/base.css`: the page. Run-specific wording comes from `meta.json → cfg`, so edit the template only to change layout or add a view.
- `assets/taxonomy_default.json`: the default offer and product families (super-app oriented). Override them in spec.json for other categories.
