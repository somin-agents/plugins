# Output Template — Whitespace Analysis

Canonical structured output consumed by insight-creation-brand, somin-brand-deck, and the audit-trail slide.

## Top-level structure

```
WHITESPACE_ANALYSIS:
  market: <client or market name>
  window: <date range, e.g. "Last 90 days as of 2026-05-16">
  coverage_mode: full | partial | insufficient
  cohort_sample_sizes:
    audience:   <N>
    brand:      <N>
    competitor: <N>
  disparity_ratio: <max(n)/min(n) — flag if >5>
  source_studies:
    - {role: audience,   study_id: <N>, totalSize: <N>, profile_count: <N>}
    - {role: brand,      study_id: <N>, totalSize: <N>, profile_count: <N>}
    - {role: competitor, study_id: <N>, totalSize: <N>, profile_count: <N>}

  tensions:
    - name: <underlying tension name>
      verdict: WHITESPACE | CONTESTED | BLOCKED | AUDIENCE_LEFT | PARTIAL | EMERGING
      confidence: HIGH | MEDIUM | LOW
      audience:   {theme_id: <N>, theme_name: "<...>", sampleSize: <N>, share_pct: <X.X>}
      brand:      {theme_id: <N>, theme_name: "<...>", sampleSize: <N>, share_pct: <X.X>}
      competitor: {theme_id: <N>, theme_name: "<...>", sampleSize: <N>, share_pct: <X.X>}
      notes:
        - "<borderline calls, missing-data warnings, mapping merges>"
```

A missing cohort renders as `null` for the whole cohort object (Partial coverage mode):
```
audience: null   # the audience proxy study didn't exist
```

A missing **theme** within an existing cohort renders as `0`:
```
brand: {theme_id: null, sampleSize: 0, share_pct: 0.0}
```

## Filled example — Allegro May 2026 (3-cohort, large disparity)

```
WHITESPACE_ANALYSIS:
  market: an example ballet school (workspace <id>)
  window: Last 90 days as of 2026-05-16
  coverage_mode: full
  cohort_sample_sizes:
    audience:   150   # influencer panel filtered AUDIENCES=Parents
    brand:      4     # Allegro profile only
    competitor: 200   # 4 ballet academies
  disparity_ratio: 50  # ⚠ FLAG: brand cohort too small for direct % comparison
  source_studies:
    - {role: audience,   study_id: 4711, totalSize: 150, profile_count: 14}
    - {role: brand,      study_id: 4709, totalSize: 4,   profile_count: 1}
    - {role: competitor, study_id: 4710, totalSize: 200, profile_count: 4}

  tensions:
    - name: Training Gap (commons)
      verdict: BLOCKED
      confidence: HIGH
      audience:   {theme_id: 36670, theme_name: "Foundational training access", sampleSize: 88, share_pct: 58.7}
      brand:      {theme_id: 36652, theme_name: "Bridging Training",            sampleSize: 3,  share_pct: 75.0}
      competitor: {theme_id: 36656, theme_name: "Empowering Dancers",           sampleSize: 98, share_pct: 49.0}
      notes:
        - "Allegro 75% is 3 of 4 posts — directionally meaningful but small sample"
        - "Everyone runs this; commoditised commons"

    - name: Mothers / Unsung Caregivers
      verdict: PARTIAL
      confidence: HIGH
      audience:   {theme_id: 36675, theme_name: "Parent recognition",  sampleSize: 38, share_pct: 25.3}
      brand:      {theme_id: null,  theme_name: null,                  sampleSize: 0,  share_pct: 0.0}
      competitor: {theme_id: 36658, theme_name: "Unsung Mothers",      sampleSize: 24, share_pct: 12.0}
      notes:
        - "Rising in trend analysis (38% M12); Allegro entry recommended before competitors expand"

    - name: Music As Life Enrichment
      verdict: WHITESPACE
      confidence: HIGH
      audience:   {theme_id: 36678, theme_name: "Music in family life",  sampleSize: 22, share_pct: 14.7}
      brand:      {theme_id: null, sampleSize: 0, share_pct: 0.0}
      competitor: {theme_id: 36662, theme_name: "Music",                 sampleSize: 2,  share_pct: 1.0}
      notes:
        - "Only Allegro has music programmes in cohort; competitors are ballet-only"
        - "Structural whitespace — claim immediately"
```

## Why this format

- **disparity_ratio** flags when downstream visualisations must use dual proportional charts
- **source_studies** + theme IDs = the audit trail
- **share_pct** alongside `sampleSize` = the auditable evidence number
- **confidence** + **notes** = the honesty layer; downstream skills must not hide low-confidence verdicts behind clean-looking outputs
- **null vs 0 distinction** preserves "we didn't measure" vs "we measured and got zero"
