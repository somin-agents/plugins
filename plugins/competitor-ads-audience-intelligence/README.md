# Competitor Ads & Audience Intelligence

Turns SOMIN's collected competitor ads and organic posts into decisions: where a brand stands, which territories are open, who it is talking to, and what to post next.

## What it does

- **Strategy, Tactical and Calendar dashboard** (`somin-strategy-and-tactical-insights`): offers, launches, paid activity, territories and whitespace, SOMIN personas and tensions, insight chains inside every direction the brand uses, propositions, and a 12-week calendar with a creative concept in every slot. Every number opens the real posts behind it.
- **Brand briefing deck** (`somin-brand-deck`): competitor creative diversity, the whitespace-and-trend gate, the persona → tension → angle → story chain, propositions, moments, and a calendar with a creative concept on every post, as a PPTX and PDF.
- **Competitor product and market insights** (`competitor-product-market-insights`): the multi-market dashboard engine behind the above.
- **Creative concepts** (`creative-concepts`): Claude writes the hook, caption, CTA and visual idea for each post from the SOMIN insight chains, moments and propositions.
- Supporting method skills: trend analysis, whitespace analysis, persona and tension discovery, insight creation, propositions, moments, calendar, briefs, creative diversity scoring, creative scoring, scope questions and deck QA.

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

Every concept is Claude-written copy plus a **schematic** visual: the layout, the exact copy, a logo zone and the scene described in words, ready to hand to a designer or production team.

If you have finished creative images of your own, they can optionally be uploaded to your SOMIN workspace for predicted clickability scoring (owned content only; nothing is published). Schematics are never scored.

## What it can do in your SOMIN account

The SOMIN connector's read tools run freely. Its other tools change data in your SOMIN workspaces, and Claude asks before each one:

- **Create:** Perspective Studies, characters, strategic angles, insights (stories), moments, propositions, products and SOWISE pages.
- **Upload:** your own posts and creative images as owned content, so they can be analysed and scored.
- **Edit:** the title and description of a study artifact (persona, pain point and so on), and the name and HTML of a SOWISE page.
- **Delete:** a SOWISE page.

The skills only use these after you agree in the run. Nothing is ever published to a social network or ad account, and the plugin never sends messages, creates or edits ads, spends ad budget, makes payments or changes anyone's access.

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
