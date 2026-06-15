# SEO & AI-search optimization checklist

Read this when drafting (Stage 3) for the deeper reasoning behind each element of
the article template. The aim is one structure that wins on two surfaces at once:
classic Google results *and* AI answer engines (Google AI Overviews, ChatGPT,
Perplexity, Gemini). They reward overlapping but not identical things, so the
template is built to satisfy both.

## Why the structure looks the way it does

**Direct-answer summary at the top (2 sentences).**
AI Overviews and featured snippets extract a short, self-contained answer. If the
answer to the article's core question is sitting in plain text at the very top,
that's what gets lifted — with attribution back to the site. It must make sense
with zero surrounding context, because that's how it's consumed.

**Question-based headings (H2/H3).**
Real searches and AI prompts are phrased as questions ("why does X matter for
marketers?"). Matching headings to question phrasing aligns the page with how
people and models actually query, and makes each section a clean candidate for a
"People also ask" / answer-engine pull.

**Self-contained answer blocks (~130–170 words).**
Answer engines quote *passages*, not whole pages. If each section's opening
paragraph fully answers its heading on its own, any block can be quoted correctly
in isolation. ~130–170 words is long enough to be complete, short enough to be
liftable. Don't write a section whose meaning depends on the one before it.

**Author byline + date.**
Freshness (date) matters for news ranking; visible authorship is an E-E-A-T and
trust signal for both Google and AI engines that increasingly weight source
credibility.

**Sources section with linked attribution.**
Outbound links to authoritative originals signal trustworthiness and let answer
engines trace claims. It's also the honest thing to do.

**`Article` / `NewsArticle` + `Person` JSON-LD.**
Structured data helps search and AI systems parse what the page *is*, who wrote
it, when, and what it cites. Use `NewsArticle` for hard/breaking news, `Article`
for analysis/evergreen. Populate every field with real values — empty or
placeholder schema is worse than none.

**2–3 internal links to existing posts.**
Internal links spread authority, keep readers on-site, and help crawlers
understand topical relationships. Link only to real, relevant existing posts —
verify slugs in the content directory; never invent URLs.

## Pre-publish quick checklist

- [ ] Top-of-article 2-sentence answer stands alone.
- [ ] Headings are phrased as reader questions.
- [ ] Each section opens with a self-contained ~130–170 word answer.
- [ ] One clear original angle (analysis / opinion / implications / prediction).
- [ ] Title + meta description include the core term, read naturally (no stuffing).
- [ ] Byline, bio, and date present and real.
- [ ] Every factual claim cited and linked in Sources.
- [ ] JSON-LD filled with real values — no leftover placeholders.
- [ ] 2–3 internal links to verified existing posts.
- [ ] Front matter matches the site's existing posts so it builds cleanly.

## On keyword use

Write for the reader first. Use the core term and natural variations where they
genuinely fit (title, the top answer, a heading or two). Do not stuff. Modern
ranking and AI extraction reward clear, complete, genuinely useful answers over
keyword density.
