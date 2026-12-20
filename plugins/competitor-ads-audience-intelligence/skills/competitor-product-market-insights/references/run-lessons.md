# Build notes (from large multi-market builds)

Read this before the harvest and again before publishing.

## SOMIN harvest
- **Pass every profile and source.** Workspace queries are scoped by `profileIds` and `source`; pass every profile ID and the source explicitly so each profile is counted.
- **Query in monthly slices.** Large windows return in pages; monthly slices keep pages small and complete. Gate every profile and source against `posts-aggregate`, and re-pull any short month sorted by total_engagement.
- **Run the harvest in parallel.** Large `posts-search` calls can take a few minutes. Run harvest agents in parallel (one per market, or two for very large markets) and keep briefs self-contained.
- **Saved results.** Large results are saved to a shared tool-results folder. Each agent extracts only from the paths its own calls produced, never by globbing the folder.
- **Inline results.** Small results come back inline. Group small profiles into one query so pages fill. Write inline results to raw/inline/ exactly as returned, then extract.
- **Shared advertisers.** A shared LinkedIn page or Google advertiser account can carry ads for several countries under one page ID (for example, a regional account running ads for several markets). Keep every row, dedupe by ID, and let merge.py move ads by their country code.
- **Use the right `--src` flag** when re-extracting saved files; merge.py also corrects rows whose sourceType ends in `_ads`.
- **Placeholder ad dates.** Some ad platforms report a generic start date (such as 1 January of a year) for many ads. These count 0 ad-days. Scan coverage.json for start-date pile-ups and add them to spec.placeholder_dates.
- **Collection start dates.** Each platform and advertiser has its own collection start; the coverage table from merge.py shows it. Put any platform that starts mid-window in like_for_like_exclude, and let the page note thinner early paid months.
- **Allow for long runtimes.** A 12-month, 6-market harvest takes a few hours of agent time. Pull the recent 90 days first if the user needs an early draft, then backfill.

## Analysis
- **Keep whitespace clean.** Global corporate pages (often LinkedIn) repeat the same posts in every market, and one-month spikes can look like lanes. Hence whitespace_exclude_platforms = LinkedIn and the presence and concentration rules. Re-check the top lanes by eye: a corporate topic such as "Company Culture" can still pass, and the chain writer may pick the next lane if it is clearly off-category.
- **Verdict ceiling.** With only focal and competitor cohorts, the ceiling is POSSIBLE WHITESPACE — UNVERIFIED. Say what would confirm it: a creator or audience panel read over the same months. Never call a lane unmet demand.
- **Canonical offer keys.** First-seen tables merge case and punctuation variants of the same offer. The page canonicalises keys, so keep that logic when editing.
- **Skewed interaction totals.** One market or one viral comment-to-win post can dominate interaction totals. Say so in known_gaps rather than trimming silently.

## Creative concepts
- **Check every visual against its hook.** Build contact sheets (contact_sheet.py) and compare each schematic with its hook before anything ships.
- **Hooks.** Hooks over 7 words do not fit the headline band. BOFU CTAs must be the brand's real ad CTAs (ctas.json) and no more than 3 words.

## Page and publishing
- **Encoding.** The page needs `<meta charset="utf-8">` for Thai, Vietnamese and other scripts; build_page.py writes it.
- **`[hidden]`** must be `display:none!important` so dropdowns close; this is in base.css.
- **Phone layout.** Under 640 px the control bars are static rather than sticky, and concept images have a max width (250 px in cards).
- **Dark mode.** The coloured bar needs its own dark-mode token (`bar`) with enough contrast for `on-bar`.
- **Ad end dates.** Dates are day numbers from 1 January of the window-end year, so ads that ended the year before are negative, and "no end date" is encoded as 99999. qa_render.py checks that the KPI tile and the share card agree.
- **Artifact limits.** A publish holds 64 MB and 255 files, and each file must stay under 16 MB. split_publish.py groups the files. Publish part 1 (page, meta, columns) first, then the other parts to the same artifact URL. Thumbnail bundles are capped at about 14 MB per page.
- **Keep only SOMIN data on the page.** Every number is computed, every quote is from a SOMIN study, and every example is a real post the viewer can open.

## Website channel
- **Read every page type.** Website agents should read pricing, security, integration and product pages, not just the homepage. Read each reply and send an agent back if it skipped them.
- **Flag contradictions on the focal brand's own site.** If one page claims a capability another page says is not yet available, or a claim carries a visible editing note, report it to the user rather than resolving it silently.
- **Some sites serve block pages to automated readers.** `web.py snap` drops them, so expect 10–20% of items without a preview.
- **Suite vs point products.** A brand that sells a suite looks ahead of single-product competitors on capability counts. Compare within a vertical, and only on capabilities that vertical's competitors also claim.
- **Seasonality in the change row.** Large swings against the prior 90 days can come from an event season in the earlier window. When overall volume is steady, the note under the row says so.
- **Check that each competitor page is the right company.** Similar names can belong to companies in another category. Before the analysis, scan the top products and offers of each paid advertiser for off-category terms.
- **Keep additions inside the report.** Website analysis and new modules fold into the existing sections with NEW tags, and websites are a channel tick box.
- **Yellow means NEW only.** When NEW tags are on, keep the NEW colour out of every chart (the theme's `hi` must not be the same colour).
