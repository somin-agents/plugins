---
name: "creative-concepts"
description: "Writes creative concepts (hook, caption, CTA, format and visual idea) from SOMIN insight chains, moments and propositions, then draws each one as a schematic wireframe ready to brief. Shared creative step of somin-brand-deck and somin-strategy-and-tactical-insights. Requires the SOMIN connector."
---

# Creative concepts from SOMIN insight chains

Turns SOMIN insight into ready-to-brief creative concepts. Claude writes the copy and the visual idea; the visual is a **schematic**: a layout brief a designer or production team can build from.

## Step 0 — Connections

1. **SOMIN is required.** Load the SOMIN tools with ToolSearch (`+somin workspaces-list`). If none load, stop and tell the user this skill needs the SOMIN connector (https://cloud.somin.ai/mcp) connected; do not write concepts from general knowledge.

## Inputs (all from SOMIN, plus brand facts)

- **Chain per pillar**: persona, tension, one quote copied word for word from the study theme, angle, story (`studies-get`, `stories-list`), with their IDs.
- **Moments**: SOMIN moment triggers per slot (`moments-list`), with type (emotional, life, seasonal, search, micro, purchase).
- **Propositions**: name and tagline (`propositions-list`).
- **Brand rules**: measured palette, on-image word band, copy style, real CTAs (organic and paid kept apart), dominant format, service constraints, brand facts. Never invent a fee, offer, claim or CTA.

## Writing a concept

1. **Stage** from the trigger: emotional / life / seasonal → TOFU; search / micro → MOFU; purchase → BOFU. Pick a subtype from `references/funnel-taxonomy.md`.
2. **Hook**: the on-image headline, 7 words or fewer, a distinct angle on that pillar's tension; headline plus CTA inside the brand's measured word band; local language with every diacritic.
3. **Caption** (`body`): in the brand's measured length and tone, carrying the story or proposition; hashtags and emoji only as the brand uses them.
4. **CTA**: BOFU only, the brand's real CTA, 3 words or fewer.
5. **Format**: the brand's dominant format (4:5, 1:1 or 9:16).
6. **Visual idea**: `layout` (photo, card, split, reel), `scene` (one or two plain sentences), `subject`, `setting`, `mood`, `text_zone`, an offer `badge` only where a verified offer number is stated, and `shots` (timed, under 10 seconds, first line within one second) for reels. Respect every service constraint (e.g. never show a service the brand does not provide).
7. **Source**: `source` names the chain key, story ID, moment ID and proposition ID the concept comes from.

Schema and an example: `references/concept-schema.md`.

## Schematic visuals

Draw one schematic per concept in the measured palette (paper, ink, accent, soft), as an image or a card in the output itself, at the concept's format. Each schematic shows the stage and subtype, a logo zone (never a drawn logo), the scene in words (or the reel's shot list), the exact hook, the caption, the badge and the CTA button. It is a layout brief, not a picture: label it "Schematic" wherever it appears and never score it.

## Output

- `concepts.json` (schema in references) and one visual per concept, named by the concept key.
- A contact sheet of all visuals: open it and check each visual against its hook before anything ships.

## Rules

- Nothing outside SOMIN and the brand facts: if the chain does not support a claim, leave it out.
- One concept per calendar slot; at least one TOFU, MOFU and BOFU per selected pillar.
- No hype words (unlock, leverage, seamless, game-changing, elevate).
**Reel animatics (optional).** For a `reel` concept, Claude can also cut a timed animatic: a 9:16 MP4 with one schematic frame per shot, the shot's on-screen line burned in, each frame held for its shot timing (under 10 seconds in total, first line within one second), and the CTA end card on BOFU. Build it with the session's own video encoder from the schematic frames. It is a timing brief for the production team, not a finished video: label it "Schematic animatic" and never score it.

- Schematics are never presented as finished creatives. If the user supplies a finished creative for a concept, label it "Supplied creative" and set `generated: true`.
