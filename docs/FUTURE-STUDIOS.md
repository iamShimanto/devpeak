# Future studios

The Development Studio is v1, not the whole vision. Each future studio
reuses the same contract — core formats, adapter pattern, rules, hooks and
tests — and only changes the roster and workflows. Because the core is
already harness-neutral, every future studio is multi-harness for free.
That is why the formats and the sync script have to be done properly now.

## The roadmap

| Studio | When | What it adds |
| --- | --- | --- |
| Design Studio | After v1 | UI/UX director, brand designer, design-system engineer; skills for brand kits, design systems, landing pages, design audits and design-to-code handoff. Shares the frontend skills with Development. |
| Content Studio | After v1 | Editor, writer, SEO strategist, script writer; skills for content plans, blog posts, SEO audits, keyword maps, video scripts and newsletters. |
| Marketing Studio | After v1 | Growth lead, ads specialist, social manager; skills for campaign plans, ad copy, social calendars, landing copy and analytics review. |
| Business Studio | Later | Product manager, researcher, finance modeller; skills for market research, pricing, proposals, pitch-deck outlines and competitor maps. |
| Data Studio | Later | Analytics engineer, ML engineer; skills for pipelines, dashboards, experiment design and model evaluation. |
| Video / Media Studio | Later | Producer, editor, thumbnail designer; skills for video plans, edit notes, thumbnail briefs and shorts batches. |
| Language packs | After v1.0 | Optional translation packs — Bangla first if demand appears, then others — as a separate layer added without touching the English core. Not in v1: v1 ships English only, for the worldwide audience. |

## How studios combine

Ship Development as its own repo first. A focused repo that works beats a
grand suite that is half-finished in five domains. When the second studio
is real, the move is a monorepo: one shared `core/` (formats, hook engine,
adapters, tests, shared rules) and one folder per studio, so a user
installs one studio or the full suite in whichever harness they use, and
shared agents are defined once, never copy-pasted.

## The rule for growing

Frozen rosters per phase. A new agent or skill needs a failed proof run as
justification — something the studio could not do without it. Every "just
one more" turns a 5-day MVP into a 5-week one, so growth is earned by
proof, not by brainstorming.
