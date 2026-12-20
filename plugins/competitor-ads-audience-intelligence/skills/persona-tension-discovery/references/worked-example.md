# Worked Example — Acme Oil Q3 Discovery

A complete trace of persona-tension-discovery applied to a real strategy build. Read this when designing a multi-cohort study setup or when in doubt about which sequence to follow.

## Goal

Discover what audiences and tensions the lubricants market expresses, what Acme Oil currently says, and what competitors run.

## Steps

### 1. Resolve workspace and profiles
```
workspaces-list → workspace <id> "Acme Oil + Competitors", 1002 "Influencer Panel"
profiles-list(1001) → Acme Oil + 8 competitors (Competitors B to I)
profiles-list(1002) → 14 automotive creators
```

### 2. Audit concepts (in workspace <id> specifically — influencer panel)
```
concepts-search({concept: "AUDIENCES", workspaceId: 1002, datePreset: "LAST_90_DAYS"})
→ "Car Lovers" (high count) — confirmed as dominant segment
```

### 3. Spot-check
```
posts-search({
  workspaceId: 1002,
  filters: [{key: "AUDIENCES", values: ["Car Lovers"]}],
  sortBy: "total_engagement",
  pageSize: 10
})
→ top posts dominated by one creator (single profile, 5–6% engagement rates)
  Captured: meta.code values like DJ9JrA-oJ9v + likes/views/ER
```

### 4. Commission 6 studies in parallel
| Study | Workspace | Profiles | Filters | Window | Reports | maxContentItems |
|---|---|---|---|---|---|---|
| 4607 | 1001 | Acme Oil only | none | 90D | persona | 100 |
| 4610 | 1001 | Acme Oil only | none | 90D | tensions | 200 |
| 4649 | 1001 | 8 competitors | none | 90D | tensions | 200 |
| 4612 | 1002 | all 14 creators | AUDIENCES=Car Lovers | 30D | tensions | 40 |
| (5 more for trend analysis — see trend-analysis skill) |

All 6 `studies-create` calls fired within 6 seconds.

### 5. Retrieved after ~90 seconds
```
studies-get({studyIds: [4607, 4610, 4649, 4612], reportTypes: ["persona", "tensions"]})
```

Results:
- **Acme Oil persona 4607**: theme 35793 "Resourceful Gear Guardian", 26/56 (46%)
- **Acme Oil tensions 4610**: theme 35813 "Maintenance" (44/150 = 29%), 35815 "Motorsport Excitement" (35/150 = 23%), 35816 "Personal Expression in Design" (6/150 = 4%)
- **Competitor tensions 4649**: theme 36059 "Excitement / Community Engagement" (111/200 = 55.5%), 36058 "Performance & Reliability" (53/200 = 26.5%), 36060 "Maintenance" (30/200 = 15%)
- **Influencer live 4612**: 6 themes; Excitement and Luxury dominant

## Downstream

These study + theme IDs became the audit trail for a 33-slide Q3 2026 strategy deck. Every claim in the deck ("Acme Oil at 23% adjacent in motorsport", "competitors at 56% on excitement", "Riley Gearhart is 46% of Acme Oil's voice") traced directly to one of these theme IDs.

## Lessons from this engagement

1. **Run brand-only AND competitor-only AND influencer studies in parallel.** Each one answers a different question (what we say / what they say / what the audience consumes). Doing them sequentially wastes wall-clock.
2. **The influencer-live 30D study is the freshness signal.** It catches cultural moments competitor brand corpora don't reach.
3. **Capture the top engaged posts in Step 3 BEFORE running the study.** Those are your downstream proof-post citations for the deck.
4. **Note single-profile dominance.** one creator carrying the Car Lovers cohort means the resulting persona is partly "the creator's audience" — flag this in the deck commentary.
