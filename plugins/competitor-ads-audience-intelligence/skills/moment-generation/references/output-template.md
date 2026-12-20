# Output Template — Moment Generation

## Structure

```
WORKSPACE: <id>

MOMENT <id> · type=<momentType> · persona <id> × tension <id>:
  Persona: <name>
  Tension: <name>
  Triggers (5):
    <id> · <subtype> · "<name>"
      Description: <short paraphrase>
      Motivation: <if present>
    <id> · <subtype> · "<name>"
    ...
```

## Filled example — Allegro August (Music pillar)

```
WORKSPACE: 1003

MOMENT 484 · type=life · persona 36575 × tension 36589:
  Persona: The Melodic Pathfinder
  Tension: Bridging the Gap in Early Childhood Arts
  Triggers (5):
    5037 · Family & Relationships · "Starting a family"
      Description: Transformative milestone shifting priorities toward nurturing and educating children.
      Motivation: I want to provide my child with the best opportunities.
    5038 · Education & Career Transitions · "Enrolling children in arts programs"
    5039 · Personal Growth & Life Changes · "Participating in community arts events"
    5040 · Education & Career Transitions · "Transitioning to primary education"
    5041 · Family & Relationships · "Encouraging self-expression through music"

MOMENT 485 · type=seasonal · persona 36575 × tension 36589:
  Persona: The Melodic Pathfinder
  Tension: Bridging the Gap in Early Childhood Arts
  Triggers (5):
    5042 · Cultural & Religious Festivals · "Lunar New Year Celebrations"
    5043 · National Holidays & Observances · "Children's Day Activities"
    5044 · Cultural & Religious Festivals · "Mid-Autumn Festival"
    5045 · Commercial & Shopping Events · "Arts in the Park Festival"
    5046 · Seasonal Shifts & Lifestyle Changes · "Back to School Season"

MOMENT 486 · type=emotional · persona 36575 × tension 36589:
  Persona: The Melodic Pathfinder
  Tension: Bridging the Gap in Early Childhood Arts
  Triggers (5):
    5047 · Triumph · "The Joy of Discovery"
    5048 · Frustration · "Frustration in Finding Quality Programs"
    5049 · Longing · "Nostalgia for Childhood Creativity"
    5050 · Hope · "Hope for Holistic Development"
    5051 · Belonging · "Connection Through Creative Expression"
```

## Multi-pillar output

For a 3-pillar deck, output 9 MOMENT blocks (3 pillars × 3 types). Group them by pillar:

```
=== PILLAR 1 · MUSIC · persona 36575 × tension 36589 ===
MOMENT 484 · life
MOMENT 485 · seasonal
MOMENT 486 · emotional

=== PILLAR 2 · QUIET WORK · persona 36637 × tension 36636 ===
MOMENT 487 · micro
MOMENT 488 · emotional
MOMENT 489 · life

=== PILLAR 3 · MOTHERS · persona 36643 × tension 36646 ===
MOMENT 490 · emotional
MOMENT 491 · seasonal
MOMENT 492 · life
```

This is exactly the input shape that content-calendar-build consumes.

## What downstream skills need

- **content-calendar-build** consumes: moment_id, pillar, trigger_id, trigger_label, trigger_type
- **content-brief-brand** consumes: trigger_label, trigger_description, story_id (from insight chain)
- **somin-brand-deck** audit trail consumes: just the moment IDs and a summary count

The full triggers JSON is large — store on disk and have each skill read it from there.
