# Competitor Ads & Audience Intelligence

Turns SOMIN's collected competitor ads and organic posts into decisions: where a brand stands, which territories are open, who it is talking to, and what to post next.

## What it does

- **Strategy, Tactical and Calendar dashboard** (`somin-strategy-and-tactical-insights`): offers, launches, paid activity, territories and whitespace, SOMIN personas and tensions, insight chains inside every direction the brand uses, propositions, and a 12-week calendar with a creative concept in every slot. Every number opens the real posts behind it. Optional extras: a captioned walkthrough video of the dashboard (in the languages you choose) and a methodology document.
- **Brand briefing deck** (`somin-brand-deck`): competitor creative diversity, the whitespace-and-trend gate, the persona → tension → angle → story chain, propositions, moments, and a calendar with a creative concept on every post, as a PPTX and PDF.
- **Creative concepts** (`creative-concepts`): Claude writes the hook, caption, CTA and visual idea for each post from the SOMIN insight chains, moments and propositions.
- Supporting method skills: brand extraction, trend analysis, whitespace analysis, persona and tension discovery, insight creation, propositions, moments, calendar and briefs.

## Install

In Claude Code:

```
/plugin install competitor-ads-audience-intelligence --marketplace somin-agents/plugins
```

Then connect the SOMIN connector (below) and sign in with your SOMIN account.

## Connectors

| Connector | URL | Needed? | What it does here |
|---|---|---|---|
| SOMIN | https://cloud.somin.ai/mcp | **Required** | All data: workspaces, profiles, posts and ads, concepts, studies (personas, tensions), characters, angles, stories, products, propositions, moments. Every skill stops and asks you to connect SOMIN if it is missing. |

You need a SOMIN account with at least one workspace holding a brand and its competitors.

## Creative output

Every concept is Claude-written copy plus a **schematic** visual: the layout, the exact copy, a logo zone and the scene described in words, ready to hand to a designer or production team. Reel concepts come with a timed shot list and can also be cut as a short schematic animatic (9:16) that shows the production team the pacing.

If you have finished creative images of your own, they can optionally be uploaded to your SOMIN workspace for predicted clickability scoring (owned content only; nothing is posted to social networks). Schematics are never scored.

## What it can do in your SOMIN account

The plugin uses the SOMIN connector (https://cloud.somin.ai/mcp). Its read tools only read data. These tools change data in your SOMIN workspace, and Claude asks you before each call:

| Tool | What it does in your account |
|---|---|
| `page-create` | Creates a SOWISE page (an HTML page) in your workspace |
| `page-edit` | Changes the name or HTML of an existing SOWISE page |
| `page-delete` | Deletes a SOWISE page |
| `study-artifact-edit` | Changes the title or description of a study artifact (persona, pain point and similar) |
| `posts-upload` | Uploads your own posts and images to your workspace as owned content |
| `studies-create` | Creates a Perspective Study |
| `persona-create_characters` | Creates characters from personas |
| `theme-generate_angles` | Creates strategic angles for a theme |
| `story-create` | Creates an insight (story) |
| `moments-create` | Creates moments |
| `propositions-create` | Creates propositions for a product |
| `product-create` | Creates a product |

The skills use these only after you agree in the run. Nothing is posted to social networks or ad accounts, and the plugin does not send messages, create or edit ads, spend ad budget, make payments or change anyone's access.

## Data it sends

Every skill works through the SOMIN connector (https://cloud.somin.ai/mcp), signed in with your own SOMIN account. Requests carry the workspace, profile and study IDs, the filters for the analysis, and the content you ask it to create or upload. When you switch on the optional website channel, the skills also read public pages of the brand and competitor websites you name. Nothing is sent anywhere else.

## Privacy and terms

- Privacy policy: https://somin.ai/privacy-policy/
- Terms: https://somin.ai/saas-terms-general/
- Support: ask@somin.ai
- Documentation: https://cloud.somin.ai/manuals/somin-mcp-claude.html

## Try it

- "Build a strategy and tactical pulse for <brand> against its competitors in the UK."
- "Make a SOMIN brand briefing deck for <brand>, calendar from 2 March to 31 May."
- "Track competitor offers and launches across our markets."
