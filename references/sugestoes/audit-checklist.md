> **Sugestões, não regras.** Checklist longa, conferida em 2026-12-23. A curta, com os códigos das regras, é `references/evidencias/checklist.md`. Em conflito, vale a SKILL.md.

# SEO/GEO Audit Checklist

Use this checklist systematically when performing a full site audit, after `python3 scripts/auditar.py`. Check each item, note the current state, and classify issues as Critical / Important / Nice-to-have.

## 1. Technical Foundation

### Crawlability & Indexation
- [ ] `robots.txt` exists and is correctly configured
- [ ] `robots.txt` allows the search bots: Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, PerplexityBot (GPTBot and ClaudeBot are training: owner's decision)
- [ ] A bot named in its own group repeats every `Disallow` of the `*` group (named groups inherit nothing)
- [ ] The live `robots.txt` was read, including rules that the CDN may prepend
- [ ] No critical pages accidentally blocked by robots.txt or meta robots noindex
- [ ] XML sitemap exists at `/sitemap.xml`
- [ ] Sitemap includes all important pages with correct `<lastmod>` dates (date of the real change, never the build time)
- [ ] Sitemap is referenced in robots.txt
- [ ] No orphan pages (pages not linked from anywhere)
- [ ] No broken internal links (404s)
- [ ] Proper HTTP 404 status for non-existent pages (not soft 404s returning 200)
- [ ] No contradictions between robots.txt and sitemap (e.g., Disallowed URLs in sitemap)
- [ ] No contradictions between sitemap, robots.txt and meta robots (e.g., noindex pages in the sitemap, or noindex on a page that robots.txt blocks)
- [ ] HTTPS enforced (HTTP redirects to HTTPS)
- [ ] `www` vs non-`www` canonical is consistent
- [ ] Site registered in Bing Webmaster Tools (Copilot uses Bing's index; DuckDuckGo takes most links from it)
- [ ] IndexNow sends new, changed and removed URLs on each deploy (Cloudflare Crawler Hints does not cover uncached HTML)
- [ ] `<head>` contains only valid elements; no tracking `<img>` or `<iframe>` before canonical and hreflang
- [ ] HTML under 2 MB, with title, canonical and main text near the top

### Rendering & Performance
- [ ] SEO-critical content is server-side rendered (not client-only)
- [ ] Pages load within LCP target (<= 2.5s)
- [ ] INP is within threshold (<= 200ms)
- [ ] CLS is minimal (< 0.1)
- [ ] TTFB is good (up to 0.8 s at the 75th percentile)
- [ ] Images use `next/image` with proper `width`, `height`, and `alt`
- [ ] The above-the-fold image is not lazy and has `fetchPriority="high"` (Next.js 16: `loading="eager"`; `priority` is deprecated)
- [ ] Fonts loaded via `next/font` with `display: 'swap'`
- [ ] No render-blocking resources
- [ ] Heavy components are code-split with `dynamic()` imports
- [ ] Web app manifest (`manifest.json` or `site.webmanifest`) exists for PWA/mobile
- [ ] Apple touch icon is a proper PNG (not SVG data URI -- iOS requires PNG)
- [ ] Favicon is also offered as square PNG or ICO, larger than 48x48 (SVG and WebP are not on Google's list)

### URL Structure
- [ ] URLs are short, descriptive, lowercase, hyphenated
- [ ] No query parameters for content pages
- [ ] No `#/` routes: each page has its own path
- [ ] Consistent trailing slash policy
- [ ] No duplicate content (same content at multiple URLs)

## 2. On-Page SEO

### Meta Tags (Check Every Public Page)
- [ ] `<title>` tag: present, descriptive, topic near start, brand suffix (50-60 characters usually fit; no official limit)
- [ ] `<meta name="description">`: present, summarizes the page (150-160 characters by custom)
- [ ] `<link rel="canonical">` absolute, pointing to self (or canonical version)
- [ ] `<html lang="xx">` attribute set correctly
- [ ] No duplicate title tags across pages
- [ ] No duplicate meta descriptions across pages
- [ ] Title template configured (`%s | Brand`)

### Content Structure
- [ ] Single `<h1>` per page that names the topic (custom, not a Google factor)
- [ ] Logical heading hierarchy (H1 > H2 > H3, no skipping levels)
- [ ] Enough content to answer the question fully (there is no minimum word count)
- [ ] The first paragraph answers the question, in the words the reader uses
- [ ] Internal links to related pages with descriptive anchor text
- [ ] No thin content pages (pages that say nothing of their own, whatever the length)

### Images
- [ ] All images have descriptive `alt` attributes
- [ ] Image file names are descriptive (not `img_001.jpg`)
- [ ] Images are appropriately sized (not serving 4000px images in 400px containers)
- [ ] WebP or AVIF format used where possible (automatic with `next/image`)

## 3. Structured Data

### Site-Wide Schema
- [ ] `WebSite` schema with `name` and `url` on homepage (site name in Google; no `SearchAction`, the search box is gone)
- [ ] `Organization` (or `Person`) schema on homepage / root layout
- [ ] `BreadcrumbList` schema on interior pages that belong to a hierarchy

### Page-Type Schema
- [ ] `SoftwareApplication` on product/feature pages (SaaS), with real price; rating only if real and visible
- [ ] `Article` / `BlogPosting` on blog posts with author (and its `url`), datePublished, dateModified only after a real change
- [ ] FAQ sections are visible text; `FAQPage` is optional and has had no rich result since 2026-05-07
- [ ] `Product` with `Offer` on pricing pages
- [ ] `ProfilePage` with `Person` for author pages
- [ ] Tutorial steps are a visible numbered list; `HowTo` is optional and has had no rich result since 2023

### Schema Quality
- [ ] JSON-LD format used (not Microdata or RDFa)
- [ ] Schema matches actual page content (no misleading markup)
- [ ] No schema validation errors (test with Google Rich Results Test and validator.schema.org)
- [ ] XSS prevention: `<` replaced with `\u003c` in JSON-LD output

## 4. Social & Sharing

### Open Graph
- [ ] `og:title` set on all pages
- [ ] `og:description` set on all pages
- [ ] `og:image` set (1200x630px recommended)
- [ ] `og:type` set (`website` for homepage, `article` for posts)
- [ ] `og:url` set to canonical URL
- [ ] `og:site_name` set

### Twitter Cards
- [ ] `twitter:card` set (`summary_large_image` for pages with images)
- [ ] `twitter:title` and `twitter:description` set
- [ ] `twitter:image` set (absolute URL required)
- [ ] `twitter:creator` set if applicable

## 5. GEO (Generative Engine Optimization)

### Content Structure for AI
- [ ] Content organized in self-contained passages (no fixed length)
- [ ] Sections lead with a direct answer in the first sentences
- [ ] Content includes specific statistics with sources
- [ ] Expert quotations included with attribution
- [ ] Comparison tables use clean HTML (not images)
- [ ] Definitions and explanations are extractable without surrounding context
- [ ] Important facts are in the visible text, not only in JSON-LD, images or scripts

### Author Authority
- [ ] All content has named, credentialed author bylines
- [ ] Author pages exist with `Person` schema
- [ ] Authors have verifiable external presence (LinkedIn, publications)
- [ ] Bylines name a person where readers expect one (no proof that AI penalizes anonymous text)

### AI Crawler Access
- [ ] robots.txt allows: OAI-SearchBot, Claude-SearchBot, PerplexityBot, DuckAssistBot, Applebot; training bots (GPTBot, ClaudeBot, Google-Extended) follow the owner's decision
- [ ] CDN (Cloudflare etc.) is not blocking AI bot requests (check security events, Bot Fight Mode and AI policies)
- [ ] Server-side rendering for all important content
- [ ] No `noarchive`/`nocache` by accident (Copilot); move to `ai-grounding`/`ai-training` before March 2027

### Content Freshness
- [ ] Key content is still true: versions, prices, screenshots, links (there is no proven 3-month cutoff)
- [ ] Visible "Last updated" timestamps on content pages
- [ ] `dateModified` in Article/BlogPosting schema is accurate and equal to the visible date
- [ ] Review schedule in place for the pages that matter (quarterly is a common choice)

### Entity Authority
- [ ] Consistent brand information across platforms (Crunchbase, G2, LinkedIn, etc.)
- [ ] Product comparison pages with feature matrices exist
- [ ] Category-defining content exists ("What is [your category]?")
- [ ] Knowledge base / documentation is comprehensive

### llms.txt (Optional; Google ignores it and 97% of the files are never requested)
- [ ] `/llms.txt` file exists with site summary in Markdown, generated by the build
- [ ] Includes project name, summary, and key page URLs
- [ ] Includes query-answer pairs matching how users ask AI assistants
- [ ] Includes competitive positioning section
- [ ] A comment in robots.txt may point to it (no bot documents reading that)
- [ ] Updated when site structure changes

### Off-Site Presence
- [ ] Product listed on relevant directories (G2, Capterra, ProductHunt, AlternativeTo)
- [ ] Consistent brand information across all external platforms
- [ ] Community presence established (Reddit, HN, GitHub)
- [ ] `sameAs` in Organization schema links to all active profiles
- [ ] Site registered in Bing Webmaster Tools

## 6. User-Generated & Dynamic Content (If Applicable)

- [ ] User-generated pages have sufficient unique text content (not just a title and embed)
- [ ] Auto-generated descriptions enrich thin UGC pages (e.g., list components/features used)
- [ ] Dynamic pages return proper HTTP 404 for non-existent items (not 200 with error state)
- [ ] UGC pages have appropriate schema markup reflecting actual content
- [ ] Links posted by users have `rel="ugc"`; weak or suspicious pages have `noindex`
- [ ] Shared/public UGC pages are in the sitemap with real `lastmod` dates

## 7. International SEO (If Applicable)

- [ ] `hreflang` tags present on all localized pages, reciprocal and including the page itself
- [ ] `x-default` hreflang set for fallback language
- [ ] Locale-prefixed URLs (`/en/about`, `/de/about`)
- [ ] Sitemap includes `alternates.languages` for each locale
- [ ] Canonical URLs are locale-specific
- [ ] No automatic redirect by browser language or IP; a visible link offers the other language

## Scoring Guide

After completing the audit, you may assign a GEO Readiness Score. It is this checklist's own yardstick, useful only to compare the same site over time; no search engine or assistant uses it:

| Score | Meaning |
|-------|---------|
| 9-10 | Excellent -- nothing technical in the way of AI search |
| 7-8 | Good -- solid foundation, minor improvements needed |
| 5-6 | Average -- significant gaps in GEO readiness |
| 3-4 | Below average -- major technical or content issues |
| 1-2 | Critical -- fundamental SEO problems must be fixed first |
