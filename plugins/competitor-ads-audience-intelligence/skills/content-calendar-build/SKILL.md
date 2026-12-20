---
name: content-calendar-build
description: Build a structured content calendar (matrix of dates × posting slots, each slot linked to a specific SOMIN moment trigger) from a set of generated SOMIN Moments. Use whenever the user asks to "build the calendar", "fill the publishing schedule", "map our moments to a posting rhythm", "plan posts for the quarter", "X posts per week for Y weeks", or any request that turns SOMIN timing triggers into a concrete dated publishing plan. Also use when the request is downstream of moment-generation and the next step is "now plan when each goes out". Handles pillar weighting (e.g. 60/25/15 split across three insight stories), publish-day cadence (Mon/Wed/Fri vs Tue/Thu/Sat vs daily), lead-post designation per month, and cultural-moment anchoring (e.g. Singapore National Day, Lunar New Year, Children's Day, school terms). Returns a JSON calendar matrix consumable by somin-brand-deck and somin-agency-deck and content-brief-brand.
---

# Content Calendar Build

> **Requires the SOMIN connector.** Before anything else, load the SOMIN tools with ToolSearch (`+somin workspaces-list`). If none load, stop and tell the user this skill runs on SOMIN data and needs the SOMIN connector (https://cloud.somin.ai/mcp) connected and signed in. Never substitute web search, scraping or general knowledge for SOMIN data.

Turn N SOMIN Moments into a dated publishing matrix. The math is mechanical: given a cadence and weeks, allocate trigger items to date slots with pillar weighting respected.

## When to call

- After moment-generation has produced enough triggers for the target weeks
- The user wants a "calendar", "schedule", "publishing plan", or "posts per week"
- Need to map persona-tension stories to specific dates with pillar weighting

**Don't call** if there are no moments yet — call moment-generation first.

## Workflow

1. **Confirm inputs:**
   - `momentIds` or `momentsListWorkspaceId` — where the SOMIN Moments live
   - `cadenceDaysPerWeek` — typically 3 (Tue/Thu/Sat) or 5 (M-F)
   - `weekCount` — quarter = 13, month = 4
   - `startDate` — first publish date (ISO)
   - `pillarWeights` — e.g. `{"MUSIC": 0.6, "QUIET_WORK": 0.25, "MOTHERS": 0.15}` with stories assigned to each pillar
   - Optional `culturalAnchors` — list of dated cultural moments that should win slot priority (e.g. `[{"date": "2026-08-09", "label": "Singapore National Day"}]`)
   - Optional `leadDay` — which day of week gets the strongest lead posts (default Tuesday)

2. **Fetch the moments** if working from SOMIN IDs:
   ```bash
   # Call SOMIN:moments-list via the MCP tool, save IDs to moments.json
   ```

3. **Allocate the slots.** Lay out `weeks × cadence` dated slots from the start date on the chosen publish days. Give each pillar a contiguous block of weeks in proportion to its weight (for example 60/25/15), then rebalance to within ±1 post of each target. Cultural anchors win the slot on their date. Put the strongest insight statement of each week on the lead day. Fill every slot with a moment trigger from that pillar, using each trigger once. Do the arithmetic with code, not by hand, and save the result as `calendar.json`.

4. **Validate the matrix.** Every slot must reference a moment_id. Pillar split should be within ±1 post of target. Lead posts (Tuesdays) get the strongest insight statements.

5. **Human-readable view** if requested: a week-by-week table (date, pillar, trigger, funnel stage, hook) written from `calendar.json`.

## Output schema

See `references/calendar-schema.md` for the full schema. Short form:
```json
{
  "weeks": [
    {
      "week_number": 31,
      "label": "WK 31 · Aug 3-9",
      "pillar": "MUSIC",
      "posts": [
        {
          "date": "2026-08-04",
          "day": "TUE",
          "slot": "lead",
          "pillar": "MUSIC",
          "story_id": 1391,
          "moment_id": 484,
          "trigger_id": 5037,
          "trigger_label": "Starting a family · Life",
          "format_hint": "REEL · 45s",
          "cultural_anchor": null
        }
      ]
    }
  ],
  "summary": {
    "total_posts": 39,
    "by_pillar": {"MUSIC": 12, "QUIET_WORK": 12, "MOTHERS": 15},
    "cultural_anchors_used": 2,
    "lead_posts": 13
  }
}
```

## Cadence patterns

See `references/cadence-patterns.md` for the standard cadence patterns:
- **3 posts/week (Tue/Thu/Sat)** — the SOMIN default; good engagement spacing for organic social
- **5 posts/week (Mon-Fri)** — heavy publishing rhythm; needs more moment triggers
- **Daily** — only for high-velocity campaigns

## Pillar weighting

The solver distributes slots proportionally to pillar weights, then rebalances so each pillar gets contiguous weeks rather than alternating posts. Example for 13 weeks × 3/week = 39 posts with 60/25/15:
- MUSIC: 12 posts → weeks 31–34
- QUIET WORK: 12 posts → weeks 35–38
- MOTHERS: 15 posts → weeks 39–43

Contiguous blocks let each pillar's narrative build over a month before handing off. Alternating posts (M, QW, M, QW...) is generally worse for narrative coherence.

## Creative association

Every calendar slot gets one creative concept from the `creative-concepts` skill: a hook, a caption, a CTA for BOFU slots and a schematic visual. Each concept is written from the slot's own SOMIN moment trigger, its proposition and the pillar's insight chain (persona → tension → angle → story). Keep the concept key on the slot (`creative_key`) so the deck and QA can trace it.

## Common failure modes

- **More slots than moment triggers.** If 3/week × 13 weeks = 39 but only 25 triggers exist, either reduce cadence or call moment-generation for more types.
- **Pillar imbalance.** Solver rebalances within ±1 post but if cultural anchors steal slots from a pillar's block it can drift. Inspect `summary.by_pillar`.
- **Lead-day collision.** If a cultural anchor falls on a non-lead day, decide: promote it to lead, or keep it as supporting post. Default = promote.
- **Stale dates.** If `startDate` is in the past, refuse and ask. Calendars must be forward-looking.

## Token discipline

- `calendar.json` is the artefact. Don't paste it inline into the conversation unless small.
- Pass paths, not contents, to downstream skills.
- The renderer's `--format md` is for human review; downstream skills consume the JSON.
