# Website channel brief (filled by `scripts/web.py brief`)

You are analysing vendors' own websites so a competitor dashboard can treat "Website" as one more channel next to organic posts and paid ads. Every item you produce is tagged with exactly the same concept categories SOMIN uses for posts and ads, so read the allowed values first: `__LISTS__`.

Pages read on: __READ__. Product updates to collect: published on or after __SINCE__ (if a vendor has none, take its latest one or two from this year and keep their real dates).

## Vendors
```json
__VENDORS__
```
Each vendor has `name`, `domain`, `vertical` (its main product area) and optionally `products` (product pages to read) and `profile` (its SOMIN page name; you don't need it).

## What to read (per vendor)
Use WebSearch to find URLs and WebFetch to read them. Read first-party pages only (the vendor's own domain). Do not stop at the homepage; a homepage-only read leaves most fields empty and the run has to be redone.
1. Homepage.
2. The main product or features page for each product listed (or the top two products).
3. Pricing page, if one exists.
4. Security / trust / compliance page, and integrations page, if they exist.
5. Release notes, changelog, "what's new", product news or press releases: the product updates published since __SINCE__.
If a page errors, is blocked, or returns only metadata, try one alternative URL, then list it under `failed`. Never invent a page, a date or a claim.

## Output: one JSON file at `__OUT__`
```json
{"vendors": [VendorProfile, ...], "items": [Item, ...], "failed": ["url", ...]}
```

### VendorProfile (one per vendor)
- `vendor`: the name as given. `vertical`: as given. `domain`.
- `pages`: the URLs you actually fetched, homepage first.
- `positioning`: the main promise of the homepage or product page, in your own words, 20 words at most.
- `headline_theme`: one of "AI-first", "Outcomes/ROI", "Ease of use", "Scale/enterprise", "Security/compliance", "Engagement/learner experience", "Hands-on/skills", "Integrity/trust", "Other".
- `ai_claims`: what AI features the site claims, own words, 20 words at most, or null.
- `pricing`: `{"model": "public price" | "quote only" | "freemium" | "free trial + quote" | "free/open source" | null, "from": short text such as "from $8/user/mo" or null}`.
- `primary_cta`: the main button text, short. `proof`: the biggest proof point (customer counts, awards, analyst rankings), own words, 15 words at most, or null.
- `eu_focus`: true / false / null (EU hosting, GDPR or EU data residency explicitly claimed).
- `caps`: every key below set to true (the site clearly claims it), false (clearly not offered) or null (not mentioned). Do not infer false from silence or from "cloud-based".
  `ai_content_generation, ai_tutor_or_assistant, ai_grading_or_feedback, ai_integrity_detection, adaptive_learning, analytics_dashboards, skills_or_competency_mapping, certification_credentials, live_virtual_classroom, virtual_labs_sandboxes, assessment_exam_engine, remote_proctoring, authoring_tools, content_library_marketplace, scheduling_timetabling, research_compute_notebooks, mobile_app, lti_lms_integration, sso, api_open_platform, white_label_branding, multilingual, accessibility_wcag, gdpr_eu_hosting, iso27001_or_soc2, on_premise_option`
  (These keys suit learning and edtech; if the run's category differs, the orchestrator replaces this list before briefing.)

### Item (one per page fetched, plus one per product update)
- `vendor`, `url`, `kind`: "page" or "update". `date`: the release date for updates (YYYY-MM-DD, or YYYY-MM if only the month is known); null for pages.
- `title`: own words, 10 words at most. `text`: own words, 45 words at most: what the page or update promotes and offers. Never copy sentences.
- `vertical`: one value from `verticals`: the product area this item is about (a vendor's homepage takes its main vertical).
- `need` (1–3), `incentive_types` (0–3), `offer_families` (0–3), `product_families` (1–3), `content_types` (1–2), `audiences` (1–3): values from the lists, spelled exactly.
- `cta`: one value from `cta`. Book a demo / Request a demo / Talk to sales = "Contact us"; Start free trial / Try free / Get started free = "Sign up".
- `offers` (0–3): offer phrases as the site states them ("Free trial", "Free demo", "From $50/month"). `products` (1–3): product names as the site names them.
- `gs`: "goods" | "services" | "both". `nc`: "B2C" | "B2B" | "both". `funnel`: "TOFU" | "MOFU" | "BOFU". `launch`: true only if the item announces something new.

Before you finish, run a short script that checks every tag value against the lists, the count limits and the word limits, and that every fetched URL has exactly one page item. Then reply with one line per vendor: pages, updates, failed URLs.
