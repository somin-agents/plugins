# SOMIN tool notes

Practical notes for calling the SOMIN connector's tools efficiently in a briefing run.

## propositions-create: focus values

Pass the focus values exactly as `product_features`, `promotion`, `rtb` and `usp` (note the singular `promotion`).

## moments-create: items per call

Each call yields about 5 trigger items for each (persona × tension) combination: 1 persona + 1 tension gives about 5 items; 2 personas + 3 tensions give about 30.

Plan moment generation around the calendar's supply:
```
required_triggers = posts_per_week × weeks
supply = personas × tensions × moment_types × 5
moment_types_needed = ceil(required_triggers / (personas × tensions × 5))
```

A mix of 3 moment types (life, seasonal, emotional) gives 15 triggers per (persona, tension). For 3 (persona, tension) chains that is 45 triggers, enough for a 39-slot calendar.

## studies-create: background processing

A study usually completes in 60–90 seconds. `studies-create` returns the study ID straight away and builds the themes in the background; read them with `studies-get`.

**Workflow:** start all monthly studies in parallel, then read the whole batch with one `studies-get` call passing every ID. Studies that are still processing show a pending status; read just those again a little later.

## studies generationOptions: minClusters

`minClusters: 3` is a floor, not a ceiling: SOMIN may return more clusters. Give each study enough posts to support the clusters you ask for.

## Products and propositions across workspaces

Products attach to a profile; list them with `products-list` for the workspace (optionally filtered by `profileId`).

`propositions-list` returns the propositions whose product's profile lives in that workspace. In a multi-workspace engagement (for example a brand workspace plus an influencer workspace), a proposition appears under the workspace that holds its product's profile. Record the proposition IDs from the `propositions-create` response so you can find them by ID in any workspace.

## persona-create_characters: reuse characters

Each call writes a fresh character, so two calls on the same persona give two distinct characters. For a consistent engagement, keep the character ID and reuse it.

## clickability: paid ads with a date window

The `clickability` filter (High / Normal / Low predicted performance) applies to paid content. Use it with `source: ADS_LIBRARY` and a `datePreset` (e.g. `LAST_90_DAYS`) or explicit `startDate` / `endDate`.

## concepts-search: compare shares, not counts

`concepts-search` returns a count of ads per concept value within the filtered set, e.g. `[{"Informative":46}, ...]`. A High-clickability set is usually much smaller than the Low set, so compare the two as shares.

**Method:** pull the same concept twice (`clickability:High` and `clickability:Low`), normalise each to share of set, and rank by High-minus-Low lift in percentage points. Report the differentiators (positive lift). This is the same share-of-voice discipline the whitespace step uses for cohorts.

## Creative upload and scoring

`posts-upload` adds owned content to a workspace; nothing is published to a social network. Scores for uploaded creatives arrive on the post a little later (see the `creative-scoring` skill). Schematics are layouts, not creatives, so they are never uploaded or scored.

Score only finished creative images the user supplies, and only after the user agrees to upload them. Without them, use **pattern extraction**: read the High-versus-Low patterns of the existing ADS_LIBRARY corpus and grade concepts against them (a proxy, not a per-asset score). Never state or imply that a creative was scored unless it was uploaded and its score arrived.

## Workspaces

A brand may have several workspaces (for example by market, or for audience research, ads and listening). Resolve the intended workspace by **ID** with `workspaces-list` rather than by name.
