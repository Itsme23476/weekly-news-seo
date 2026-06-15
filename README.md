# weekly-news-seo

A shareable **Claude Code / Claude Agent Skill** that runs a weekly,
**human-reviewed** workflow: it gathers the latest news in your niche, drafts
original articles optimized for both classic SEO and AI search (AI Overviews,
ChatGPT, Perplexity, Gemini), and — only after you approve each draft — publishes
them to your website and deploys via Vercel.

It is built to stay compliant with Google's 2026 **scaled content abuse** policy:
**low volume, original value on every post, and human oversight on every post.**
It never auto-publishes and never mass-generates.

---

## What it does

1. **Setup (first run)** — saves your niche, news sources/RSS feeds, site repo +
   framework + `/news` directory, Vercel deploy method, author info, and a weekly
   article cap.
2. **Gather news** — pulls the week's stories from your sources and curates a
   short, audience-relevant shortlist.
3. **Draft with an original angle** — each article adds analysis/opinion/context
   the source lacks, with a direct-answer summary, question headings,
   self-contained answer blocks, byline, sources, JSON-LD schema, and internal
   links.
4. **Human review gate** — you edit / approve / reject each draft. **Nothing
   publishes without your explicit go-ahead.**
5. **Publish + deploy** — writes the approved file into your `/news` directory,
   commits, and deploys via Vercel.
6. **Indexing** — ensures a sitemap auto-includes new posts (submitted once in
   Google Search Console). No spammy per-URL mass submission.

---

## Install

This is a standard Agent Skill — a folder with a `SKILL.md`. Put the folder where
your Claude client looks for skills.

### Claude Code (personal skills)

```bash
git clone https://github.com/Itsme23476/weekly-news-seo.git \
  ~/.claude/skills/weekly-news-seo
```

Or for a single project, clone into that project's `.claude/skills/` directory:

```bash
git clone https://github.com/Itsme23476/weekly-news-seo.git \
  /path/to/project/.claude/skills/weekly-news-seo
```

Restart Claude Code (or start a new session). The skill is now available.

### Claude.ai / Claude Desktop

Zip the `weekly-news-seo` folder and upload it as a skill in the app's skill
settings (Settings → Capabilities → Skills), if your plan supports custom skills.

---

## First run

Just ask, in natural language:

> "Set up the weekly news SEO skill for my site."

or jump straight in:

> "Write this week's news articles."

On the first run the skill walks you through setup and writes `config/config.yaml`
(git-ignored, so your local paths stay private). After that, a normal week is one
sentence: **"Write this week's news articles."**

You can test the news fetcher directly at any time:

```bash
python3 scripts/fetch_rss.py --config config/config.yaml --days 7
```

(Standard-library Python 3 only — no `pip install` needed.)

---

## Files

| Path | Purpose |
|---|---|
| `SKILL.md` | The skill itself — workflow, triggering description, guardrails. |
| `config/config.template.yaml` | Settings template. Copy to `config/config.yaml`. |
| `assets/article-template.md` | Article scaffold: summary block, question headings, byline, sources, JSON-LD. |
| `scripts/fetch_rss.py` | Stdlib RSS/Atom fetcher for the configured feeds. |
| `references/compliance.md` | Google policy reasoning + what to refuse. |
| `references/seo-ai-search.md` | SEO / AI-search optimization checklist. |

---

## The guardrails (please keep them)

This skill earns durable organic traffic by being genuinely useful, not by
gaming search. Three limits make that work, and they're intentional:

- **Low volume** — a few articles per week, capped in config.
- **Original value** — every article adds something the source doesn't; facts are
  synthesized and cited, never copied.
- **Human oversight** — you approve every article before it publishes.

If you remove these, you're rebuilding exactly the pattern Google penalizes.

---

## License

MIT — see [LICENSE](LICENSE).
