# concepts.json schema

```json
{
  "brand": "Northwind",
  "creative_mode": "schematic",
  "insights": [
    {
      "pillar_id": 1,
      "pillar": "Everyday control",
      "chain_key": "UK-FOOD-ORG-1",
      "insight": {
        "persona": "Stretched first-jobbers",
        "tension": "Pay day feels far away by week three",
        "quote": "copied word for word from the SOMIN study theme",
        "study_id": 12345, "story_id": 678, "sample": 42
      },
      "concepts": [
        {
          "key": "P1-T-01",
          "type": "TOFU",
          "subtype": "1.02 Problem / tension framing",
          "hook": "Where did this month's money go?",
          "body": "Every bill and subscription in one list, so nothing surprises you on payday.",
          "format": "4:5",
          "visual": {
            "layout": "photo",
            "scene": "A young woman at a kitchen table at night, phone in hand, envelopes beside her",
            "subject": "woman, late 20s",
            "setting": "small flat kitchen, warm lamp",
            "mood": "tired, then relieved",
            "text_zone": "bottom"
          },
          "source": {"chain": "UK-FOOD-ORG-1", "story_id": 678, "moment_id": 901, "proposition_id": 345},
          "slot": {"date": "2027-01-12", "channel": "Instagram"},
          "generated": false
        },
        {
          "key": "P1-B-01",
          "type": "BOFU",
          "subtype": "3.12 Direct CTA / \"get started\"",
          "hook": "See every bill in one list",
          "body": "Open the app, tap Bills, done in 30 seconds.",
          "cta": "Open the app",
          "format": "9:16",
          "visual": {
            "layout": "reel",
            "shots": ["0-1s: phone screen, headline appears", "1-4s: thumb taps Bills",
                      "4-8s: list of bills fills the screen", "8-10s: end card with CTA"],
            "badge": "Free with every account",
            "text_zone": "top"
          },
          "source": {"chain": "UK-FOOD-ORG-1", "story_id": 678, "moment_id": 902, "proposition_id": 346},
          "generated": false
        }
      ]
    }
  ]
}
```

Field rules:
- `key`: `P<pillar>-<T|M|B>-<NN>`, unique in the file.
- `hook`: 7 words or fewer; with the CTA, inside the brand's measured on-image word band.
- `cta`: BOFU only; a real CTA of the brand.
- `visual.layout`: `photo` (natural photo with headline band), `card` (flat brand-colour card, product or offer), `split` (photo plus text panel), `reel` (short video; needs `shots`).
- `visual.badge`: only where a verified offer number or fact is stated; list each badge claim for legal review.
- `generated`: `true` only when the PNG is a finished creative the user supplied; schematics are `false`.
- All text fields are in the market's language.
