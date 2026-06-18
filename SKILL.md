---
name: weekly-news-seo
description: >-
  Runs a weekly, HUMAN-REVIEWED workflow that turns the latest news in a chosen
  niche into original, SEO- and AI-search-optimized articles published to a
  website. Use this whenever the user wants to "write this week's news
  articles," "turn this week's news into blog posts," "do the weekly news
  roundup," "generate news SEO content," "publish news articles to my site,"
  set up or run a recurring news-to-article pipeline, or asks for niche news
  content optimized for Google and AI search (AI Overviews, ChatGPT, Perplexity).
  The workflow gathers news from configured sources, drafts articles with an
  original angle, REQUIRES explicit human approval before publishing, then
  commits and deploys via Vercel. Built to stay compliant with Google's 2026
  scaled-content-abuse policy: low volume, original value, and human oversight
  on every post. Never auto-publishes and never mass-generates.
---

# Weekly News SEO Article Workflow

Turn the week's news in a chosen niche into a small number of original,
genuinely useful articles — optimized for both classic Google SEO and AI search
surfaces (AI Overviews, ChatGPT, Perplexity, Gemini) — and publish them to a
website **only after a human approves each one**.

## Why the guardrails matter (read this first)

Google's March 2024 spam policy, extended and enforced through 2026, targets
**scaled content abuse**: producing many pages primarily to manipulate rankings,
with little original value and no human oversight. This skill is deliberately
designed to stay on the right side of that line. The three things that keep it
compliant are non-negotiable, so treat them as the spine of the workflow:

1. **Low volume.** A few articles per week, not dozens. The config sets a weekly
   cap; respect it and refuse to exceed it.
2. **Original value on every post.** Each article must add analysis, opinion,
   implications, or connected context that the source does not have. Extract
   facts and cite them — never reproduce source text or long quotes.
3. **Human oversight on every post.** A person reviews and explicitly approves
   each draft before anything is written to the site. **Never auto-publish.
   Never publish a batch without per-article approval.**

If a user asks you to skip the review gate, auto-publish on a schedule, crank up
volume to "as many as possible," spin/rewrite competitor articles, or mass-submit
URLs to Google — decline and explain that those are exactly the patterns the spam
policy penalizes. Offer the compliant version instead. See
[references/compliance.md](references/compliance.md) for the full rationale and
the specific patterns to avoid.

## The workflow, in order

The skill has six stages. On a normal weekly run you do stages 2–6. Stage 1 only
runs the first time (or when the user wants to reconfigure).

---

### Stage 1 — Setup / config (first run only)

Check whether `config/config.yaml` exists in the skill directory. If it does,
load it and skip to Stage 2. If it does not, this is a first run: copy
[config/config.template.yaml](config/config.template.yaml) to
`config/config.yaml` and fill it in by asking the user for each value. Walk
through them conversationally — do not dump the whole template at once. Collect:

- **Niche / topic** — what the site is about (e.g. "AI tooling for marketers").
- **News sources** — 3–10 trusted sources or RSS feed URLs. Ask for RSS feeds
  where possible; they make Stage 2 reliable. If they only know publication
  names, help them find the RSS URLs.
- **Website repo** — local path to the site's git repo, the framework
  (Next.js, Astro, Hugo, …), and the content directory for news posts (commonly
  `content/news/`, `src/content/news/`, `app/news/`, or `content/posts/`).
- **Deploy method** — either git push to a branch Vercel auto-deploys, or an
  explicit deploy command (e.g. `vercel --prod`). Capture which.
- **Author info** — real name, short bio, and credentials. This powers the
  byline and the `Person` schema, and is core to E-E-A-T. Do not invent an
  author; if the user has none, ask for a real person to attribute.
- **Articles per week** — default 3, soft-cap 5. This is the volume guardrail.
- **Site base URL** — used for canonical URLs, sitemap entries, and JSON-LD.

Write the completed file, confirm the captured values back to the user, and tell
them `config/config.yaml` is git-ignored by default so their paths stay private.

---

### Stage 2 — Gather the week's news

Pull recent items from the configured sources. Use the helper script for RSS:

```bash
python3 scripts/fetch_rss.py --config config/config.yaml --days 7
```

It reads the feeds in the config, returns items from the last N days as JSON
(title, link, published date, source, summary), and uses only the Python
standard library — no install step. For non-RSS sources, or to enrich an item
with current context, use web search / fetch tools if available.

Then **curate, don't dump**. Read across the items and pick only the few stories
that actually matter to *this* audience and are worth a full article — up to the
weekly cap. Skip duplicates, fluff, and anything off-niche. For each candidate,
write a one-line "why this matters to our readers." Present the shortlist to the
user and let them add, drop, or reorder before you draft. Picking the right
stories is itself editorial judgment — it's part of what makes the output
original rather than scaled.

Extract **facts only** from sources (what happened, who, when, numbers). Never
copy sentences or paragraphs.

---

### Stage 3 — Draft articles with an original angle

For each approved story, write one article. The non-negotiable requirement: the
article must **add something the source doesn't** — analysis, implications for
the niche audience, a clear opinion, a prediction, or context connecting it to
other developments. If you can't find an angle that adds value, say so and drop
the story rather than padding.

Build each article from [assets/article-template.md](assets/article-template.md),
which already contains the structure, byline, sources section, and JSON-LD. The
structure is dual-purpose: it works for classic SEO *and* for AI search engines
that lift self-contained answers. Each article must have:

- **Direct-answer summary at the very top** — 2 sentences, plain text, that
  answer the core question immediately. This is what AI Overviews and featured
  snippets extract, so it must stand alone without the rest of the article.
- **Question-based H2/H3 headings** — phrase headings the way a reader would ask
  ("What changed?", "Why does this matter for X?", "What should you do now?").
  Question headings match real queries and AI prompts.
- **Self-contained answer blocks** — each section's first ~130–170 words should
  fully answer its heading on its own, so a machine can quote one block and be
  correct without surrounding context.
- **Author byline + publish date** — pulled from config; visible near the top.
- **Sources section at the bottom** — every factual claim attributed, with
  linked references to the original reporting. This is both ethical and an
  E-E-A-T signal.
- **JSON-LD schema** — `Article` (or `NewsArticle` for hard news) plus `Person`
  for the author, filled with real values from config. The template has the
  block; populate it, don't leave placeholders.
- **2–3 suggested internal links** — to existing posts on the site. Look in the
  content directory to find real, relevant slugs; if you can't find good ones,
  say so rather than inventing URLs.

Match the site's existing front-matter format (look at an existing post in the
content directory first) so the new file slots in cleanly. See
[references/seo-ai-search.md](references/seo-ai-search.md) for the deeper
optimization checklist and the reasoning behind each element.

---

### Stage 4 — Human review gate (REQUIRED — this is the compliance keystone)

Present each finished draft to the user, one at a time. Show the full article and
invite them to edit it, request specific changes, or reject it outright. Loop on
revisions until they're satisfied.

**Do not write anything to the site, commit, or deploy until the user explicitly
says to publish** — a clear "publish this" / "yes, ship it" for that specific
article (or an explicit "publish all of these"). Silence, "looks good," or
"thanks" is not approval to publish; if it's ambiguous, ask. This gate is the
single most important step for staying compliant — it's the human oversight the
policy requires. There is no mode, flag, or shortcut that bypasses it.

---

### Stage 5 — Publish + deploy

Only for articles the user explicitly approved:

1. Write the article file into the site's configured content directory, using the
   site's naming convention (typically `YYYY-MM-DD-slug.md` or `slug.mdx` — match
   what's already there).
2. Stage and commit with a clear message, e.g.
   `git -C <repo> add <files> && git -C <repo> commit -m "Add news article: <title>"`.
3. Deploy using the configured method — push to the auto-deploy branch, or run
   the deploy command (e.g. `vercel --prod`). Report the deployment URL back.

Commit and deploy only the approved articles. If three were drafted and the user
approved two, ship two.

---

### Stage 6 — Indexing (sitemap-based, one-time setup)

Discovery should happen through a sitemap that **automatically includes new
`/news` posts** — that's the correct, scalable, policy-safe way to get indexed.

- Check that the site generates a sitemap covering the news section. Most
  frameworks have a standard approach (Next.js `app/sitemap.ts` or
  `next-sitemap`; Astro `@astrojs/sitemap`; Hugo built-in `sitemap.xml`). If one
  is missing, offer to add it so new posts are picked up automatically.
- Confirm the sitemap is submitted **once** in Google Search Console. After that,
  Google rediscovers new posts on its own — no per-article action needed.

**Do not** build or suggest browser automation that mass-submits individual URLs
to Google or pings indexing endpoints in bulk. Automated per-URL submission is a
spam signal and is unnecessary — the sitemap handles discovery. A single manual
"Request indexing" for one especially time-sensitive article is fine; bulk
automation is not.

---

## Running a normal week (quick reference)

1. Load `config/config.yaml` (run Stage 1 if it's missing).
2. `python3 scripts/fetch_rss.py --config config/config.yaml --days 7` → curate a
   shortlist within the weekly cap → confirm with the user.
3. Draft each article from the template, with an original angle.
4. Review gate: present drafts, revise, wait for explicit per-article approval.
5. Publish only approved articles: write → commit → deploy.
6. (First time only) ensure sitemap auto-includes `/news` and is submitted once.

## Hard limits (summary)

- Manual / on-demand only. This skill installs no cron, scheduled task, GitHub
  Action, or background job, and must not create one. "Weekly" is a cadence the
  user runs by hand — never an automated trigger.
- Never auto-publish. Human approval is required for every article.
- Never exceed the weekly cap in config. Decline volume spikes.
- Never reproduce source text or long quotes — synthesize and cite.
- Never invent authors, internal links, or facts.
- Never build per-URL mass-submission automation for search engines.
