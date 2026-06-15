---
# Front matter — ADAPT these keys to match the site's existing posts before use.
# (Open an existing file in the content directory and mirror its fields exactly.)
title: "{{ARTICLE_TITLE}}"
description: "{{META_DESCRIPTION — 1 sentence, ~155 chars, includes the key term}}"
date: "{{YYYY-MM-DD}}"
author: "{{AUTHOR_NAME}}"
tags: ["{{niche}}", "news"]
canonical: "{{SITE_BASE_URL}}/news/{{slug}}"
---

> **In short:** {{TWO-SENTENCE DIRECT ANSWER. Must fully answer the core
> question on its own — this is what AI Overviews and featured snippets lift,
> so it has to make sense with zero surrounding context.}}

**By {{AUTHOR_NAME}}** · {{Month DD, YYYY}}
<!-- {{AUTHOR_BIO — one short line establishing relevant experience}} -->

## What happened?

{{Self-contained answer block, ~130–170 words. State the facts of the news
plainly and attribute them. A machine should be able to quote just this block
and be correct. Facts only — synthesized in your own words, never copied.}}

## Why does this matter for {{NICHE AUDIENCE}}?

{{This is the original-value core of the article. Analysis, implications, an
opinion, or a prediction the source did not provide. ~130–170 words, still
self-contained. This is the section that makes the piece worth publishing.}}

## What should you do now?

{{Practical, specific takeaways for the reader. ~130–170 words. Actionable
guidance tied to the news above.}}

<!-- Add or rename question-style H2/H3 sections as the story needs. Keep each
     opening block self-contained (~130–170 words). -->

## Related reading

<!-- 2–3 internal links to REAL existing posts found in the content directory.
     If you can't find genuinely relevant ones, remove this section rather than
     inventing URLs. -->
- [{{Related post title}}]({{/news/related-slug}})
- [{{Related post title}}]({{/news/related-slug}})

## Sources

<!-- Every factual claim above must trace to one of these. Link the originals.
     Attribute and cite — never reproduce source text. -->
- [{{Source title}}]({{source-url}}) — {{publication}}, {{date}}
- [{{Source title}}]({{source-url}}) — {{publication}}, {{date}}

<!--
  JSON-LD structured data. Use "NewsArticle" for hard/breaking news, "Article"
  otherwise. Replace EVERY placeholder with real values from config — leave no
  {{...}} behind. Many frameworks want this in a <script> tag in the layout/head
  rather than the markdown body; place it wherever the site expects structured
  data, but keep the values consistent with the article.
-->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "NewsArticle",
  "headline": "{{ARTICLE_TITLE}}",
  "description": "{{META_DESCRIPTION}}",
  "datePublished": "{{YYYY-MM-DD}}",
  "dateModified": "{{YYYY-MM-DD}}",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "{{SITE_BASE_URL}}/news/{{slug}}"
  },
  "author": {
    "@type": "Person",
    "name": "{{AUTHOR_NAME}}",
    "description": "{{AUTHOR_BIO}}",
    "url": "{{AUTHOR_URL}}"
  },
  "publisher": {
    "@type": "Organization",
    "name": "{{SITE_NAME}}",
    "url": "{{SITE_BASE_URL}}"
  },
  "citation": [
    { "@type": "CreativeWork", "url": "{{source-url-1}}" },
    { "@type": "CreativeWork", "url": "{{source-url-2}}" }
  ]
}
</script>
