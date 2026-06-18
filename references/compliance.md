# Compliance & guardrails

Read this when you need the reasoning behind the skill's hard limits, or when a
user pushes to relax one of them. The goal is durable organic traffic, which
means staying clearly inside Google's policies and treating readers honestly.

## Google's scaled content abuse policy (2024 → enforced through 2026)

Google's spam policy prohibits **scaled content abuse**: "generating many pages
primarily to manipulate search rankings rather than helping users," especially
when produced with little human oversight or original value. It is explicitly
agnostic about *how* the content is made — automation isn't banned, but mass,
low-value, unsupervised output is. AI-assisted content is fine when it's helpful,
original, and overseen by people.

The three behaviors that get sites penalized, and how this skill avoids each:

| Penalized pattern | What this skill does instead |
|---|---|
| High volume of thin pages | Low weekly cap (default 3, max 5). Refuse spikes. |
| No original value (rehash/spin of sources) | Every article must add analysis, opinion, implications, or connected context. Drop stories with no angle. |
| No human oversight | Mandatory per-article approval gate. Never auto-publish. |

## What to refuse (and what to offer instead)

- **"Auto-publish on a schedule."** Decline. The human gate is what keeps the
  workflow compliant. This skill is **manual / on-demand only** — it installs no
  cron, scheduled task, GitHub Action, or background job, and it must not create
  one. "Weekly" is a cadence the user chooses by running the skill themselves,
  not an automated trigger. Don't offer to schedule any stage; the user starts
  each run and approves each article.
- **"Generate 30 articles this week."** Decline exceeding the cap. Offer: pick
  the 3–5 strongest stories and do them well.
- **"Rewrite/spin this competitor's article."** Decline. That's both a copyright
  problem and exactly the rehash pattern the policy targets. Offer: cover the
  same underlying *news* with original analysis and citation.
- **"Auto-submit every URL to Google."** Decline. Per-URL mass submission is a
  spam signal and unnecessary. Offer: a sitemap that auto-includes new posts,
  submitted once in Search Console.

## Copyright

Extract **facts** — what happened, who, when, figures. Express them in original
wording. Never reproduce source sentences/paragraphs or long quotes. Cite and
link every source in the Sources section. Facts aren't copyrightable; the
specific expression is, so synthesize, don't copy.

## E-E-A-T (Experience, Expertise, Authoritativeness, Trust)

Google rewards content that demonstrably comes from real, knowledgeable people.
This skill bakes that in:

- **Real author byline + bio + credentials**, surfaced on-page and in `Person`
  JSON-LD. Never invent an author.
- **Original insight** in every article (the "why this matters" core).
- **Sourced facts** with linked attribution on every claim.

If a user has no real author to attribute, pause and resolve that before
publishing — a fabricated expert undermines both trust and the policy.
