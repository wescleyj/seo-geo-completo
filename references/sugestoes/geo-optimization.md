> **Sugestões, não regras.** Guia de GEO, conferido em 2026-12-23. O que os estudos sustentam está em `references/evidencias/ia-geo.md`; a origem dos números que circulam, em `mitos-e-estudos.md`. Em conflito, vale a SKILL.md.

# GEO (Generative Engine Optimization) Deep Dive

## Table of Contents
1. [How AI Search Works](#how-ai-search-works)
2. [Content Structure for AI Citations](#content-structure)
3. [Citation Signals & Ranking Factors](#citation-signals)
4. [E-E-A-T for GEO](#eeat-for-geo)
5. [AI Crawler Management](#ai-crawler-management)
6. [SaaS-Specific GEO Strategy](#saas-geo)
7. [Content Freshness Strategy](#freshness)
8. [llms.txt Implementation](#llms-txt)
9. [Measuring GEO Success](#measurement)
10. [Platform Differences](#platform-differences)
11. [Off-Site GEO Strategy](#off-site-geo)

---

## How AI Search Works <a name="how-ai-search-works"></a>

AI search platforms (ChatGPT Search, Perplexity, Google AI Overviews, Bing Copilot) generate synthesized answers rather than link lists. They:

1. **Crawl** your site using their own search bots (OAI-SearchBot, PerplexityBot, Claude-SearchBot) or an existing index (Googlebot, Bingbot)
2. **Index** content into their retrieval systems
3. **Retrieve** relevant passages when a user asks a question
4. **Synthesize** an answer, citing sources they drew from

Two insights. First, a page that the search step does not find is never cited: being retrieved explains far more of the difference than any page feature (arXiv 2610.15033). Second, assistants quote **passages**, so a passage that answers the question and makes sense alone is easier to use. Structure helps the reader and the extraction; it does not guarantee a citation.

GEO is not a replacement for traditional SEO -- it's an additional layer. Sites with strong SEO foundations perform better in AI search. Gartner forecast in 2024 a 25% decline in traditional search volume; that is a forecast, not a measurement, so do not present it as fact.

---

## Content Structure for AI Citations <a name="content-structure"></a>

### Self-Contained Sections

Bing asks for explicit, self-contained facts with the key information early (O19). Google says there is no need to split content into chunks. The exact sizes that circulate (120-180 or 134-167 words) come from correlations or have no published method, so let the subject set the length:

**Pattern:**
```
## Clear Question-Like Heading

[Direct answer in one to three sentences that stand alone]

[Supporting evidence, statistics, examples, conditions and exceptions]

[Optional: comparison table or list for machine-extractable data]
```

**Example (good):**
```markdown
## What Is Data Orchestration?

Data orchestration is the automated coordination of data workflows across multiple
systems, ensuring data moves from sources to destinations in the correct order,
at the right time, with proper transformations applied. It's the backbone of
modern data platforms.

Modern orchestrators like Apache Airflow, Prefect, and Dagster handle dependency
management, retry logic, monitoring, and alerting. [Your own measured result, with
period and method, or a figure with a link to its source.] The key differentiator
is dependency-aware execution -- orchestrators understand that Task B can't run
until Task A completes successfully.
```

**Example (bad -- not extractable):**
```markdown
## Our Platform

We built something really cool. When we started the company in 2019, we knew
that data teams needed better tools. After years of development and working
with hundreds of customers, we've created a platform that handles all your
data orchestration needs. Let me tell you about how it works...
```

### Lead With the Answer

Readers and AI systems both look for the direct answer. The first sentences of each section should give a complete, standalone answer.

**Do:** "Data orchestration costs typically range from $2,000-$15,000/month for mid-size companies, depending on data volume and complexity." (Use your real figures and say where they come from.)

**Don't:** "When thinking about the costs involved in setting up data orchestration, there are many factors to consider..."

### Fact Density

In a 2023 bench test (Princeton GEO research, ACM SIGKDD 2024, https://arxiv.org/abs/2311.09735), adding statistics, citations, and quotations raised visibility by 30-40%, with an older model and pages already selected. A later benchmark found most of these methods ineffective and normal SEO stronger (C-SEO Bench, https://arxiv.org/abs/2506.11097). They are still good writing. The three techniques:

1. **Cite credible sources** -- Link to research, reports, and authoritative sources within your content
2. **Include specific statistics** -- "reduces costs by 34%" beats "significantly reduces costs", when the 34% is real and has a source
3. **Quote experts** -- Named expert quotations with credentials add authority signals

### Comparison Tables

Comparison is a common question, and a table answers it at a glance. Use clean HTML tables (not images) for:

- Feature comparison matrices
- Pricing breakdowns
- Use-case recommendations
- Platform capability mapping

---

## Citation Signals & Ranking Factors <a name="citation-signals"></a>

### Semantic Alignment
This is the factor with the best support. In 2026, two studies of 468 thousand and about 2 million citations found that pages whose title and paragraphs match the question are cited more (https://arxiv.org/abs/2610.15033, https://arxiv.org/abs/2609.35077; observational). This means: write content that directly matches how people phrase questions, not just keyword-optimized copy.

### Entity Recognition
Bing asks for consistent naming of entities (O23). There is no proven minimum number of entities. Build entity presence through:
- Consistent mentions of your product/brand name
- References to known technologies, standards, and concepts
- Links to and from authoritative entity sources (Wikipedia, Crunchbase)

### Content Authority Signals
- Named authors with a page that shows who they are (not "content team")
- Cross-platform brand presence (G2, Capterra, LinkedIn, Crunchbase)
- Third-party mentions and reviews (real ones; see P7 and P8)

### Structured Data Impact
No effect of its own has been shown on citations: 1,885 pages that added schema gained none against a control group (https://ahrefs.com/blog/schema-ai-citations/), and in same-site comparisons FAQ blocks and schema stop looking useful. Use structured data for what it does: rich results, site name, and a clear statement of who and what the page is about.

---

## E-E-A-T for GEO <a name="eeat-for-geo"></a>

E-E-A-T (Experience, Expertise, Authoritativeness, Trustworthiness) is a good editorial guide. Google says it is not a ranking factor by itself; treat it as a way to review your content.

### Experience
- First-hand experience content (case studies, implementation guides, "lessons learned") is what others cannot copy
- Original data, proprietary benchmarks, and real-world results
- "We migrated 500TB of data and here's what happened" beats "How to migrate data"

### Expertise
- Named, credentialed authors with verifiable external presence
- Author pages with Person schema linking to LinkedIn, publications, speaking engagements
- Avoid generic bylines where the reader expects a person (there is no proof that AI penalizes anonymous text)

### Authoritativeness
- Entity authority across platforms: Wikipedia, Wikidata, Crunchbase, LinkedIn
- Consistent brand information across all platforms
- Third-party reviews, mentions, and citations build authority

### Trustworthiness
- Transparent sourcing: cite data, link to original research, show methodology
- Clear About pages, editorial policies, author bios
- HTTPS, privacy policies, visible update timestamps

---

## AI Crawler Management <a name="ai-crawler-management"></a>

### robots.txt Configuration for AI Crawlers

A crawler obeys only the most specific group that names it, and groups are not added together. The safest file has a single group:

```
User-agent: *
Disallow: /admin/
Disallow: /dashboard/

Sitemap: https://yourdomain.com/sitemap.xml
```

This already allows every AI crawler outside the private areas. Create a group for a bot only to treat it differently, and repeat every `Disallow` in it. To stay in AI search but out of training, use the second model in `references/evidencias/buscadores.md`.

Search bots: `OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`, `Googlebot`, `Bingbot`. Training: `GPTBot`, `ClaudeBot`, `Google-Extended` (with the hyphen). Block `/api/` only if no public page needs it to show content. Private areas need a login, not only `Disallow`.

### CDN Considerations
- Verify Cloudflare (or your CDN) is not blocking AI bot requests via bot management rules (`references/evidencias/cloudflare.md`)
- AI crawlers may be rate-limited by default -- check CDN settings
- Consider allowing higher crawl rates for known AI bots

### Technical Requirements for AI Crawlers
- **Good TTFB** -- up to 0.8 s at the 75th percentile (web.dev); no AI company publishes a limit
- **Server-side rendered content** -- JS-only content is invisible to most AI crawlers that were measured
- **Clean HTML structure** -- headers, lists, tables should be semantic HTML
- **Fast response times** -- slow pages get crawled less frequently

---

## SaaS-Specific GEO Strategy <a name="saas-geo"></a>

### Useful Content Types for SaaS (market practice; no reliable ranking by citation rate exists)

1. **Product comparison pages**
   - "[Your Product] vs [Competitor]" with genuine feature tables, saying that one of the products is yours
   - "Best [category] tools in 2026" if you can be objective
   - Machine-extractable comparison data in HTML tables

2. **Category-defining content**
   - "What is [your product category]?" -- establishes you as the authority
   - Comprehensive guides that define the space
   - Glossary pages for technical terms in your domain

3. **Technical documentation**
   - Detailed docs answer precise questions
   - API references with clear examples
   - Integration guides with specific steps

4. **Original research & benchmarks**
   - Proprietary data AI can't find elsewhere
   - Industry reports with specific statistics
   - Customer success metrics and case studies

### Product Page Optimization
- Implement `SoftwareApplication` schema with complete metadata
- Include specific pricing in the visible text (concrete numbers answer the buyer's question)
- Feature lists in clean HTML (not embedded images)
- Use-case descriptions with concrete examples

### B2B Buyer Journey & AI
Many B2B buyers use AI tools in their research process (the share varies by survey; cite the one you use). Market impressions, without a verified source:
- **Perplexity**: Technical buyers, for citation transparency
- **ChatGPT**: Marketing leaders and generalists
- **Google AI Overviews**: Most reach, triggered by informational queries
- **Bing Copilot**: Enterprise environments

Each assistant cites different sites, so check more than one.

---

## Content Freshness Strategy <a name="freshness"></a>

### What Is Known About Age
There is no proven 3-month cutoff. In one correlation, pages updated within 3 months had 6.0 citations against 3.6 (SE Ranking, https://seranking.com/blog/how-to-optimize-for-chatgpt/). In another, cited pages were 25.7% newer than normal results, but their mean age was 1,064 days (https://ahrefs.com/blog/do-ai-assistants-prefer-to-cite-fresh-content/). Update because a fact changed.

### Freshness Signals
1. **Visible "Last updated" date** on every content page
2. **`dateModified` in schema markup** -- must reflect actual updates, not fake refreshes
3. **Substantive updates** -- changing a word doesn't count. Add new data, update statistics, revise recommendations
4. **Refresh cycle** for cornerstone content (quarterly is a common choice, not a requirement):
   - Update statistics and data points
   - Add new tool/platform versions
   - Incorporate recent industry changes
   - Refresh screenshots and examples

---

## llms.txt Implementation & Optimization <a name="llms-txt"></a>

A Markdown file at `/llms.txt` that provides a structured summary of your site. It is optional: Google ignores it, and 97% of the files on 137 thousand domains received no request in May 2026 (https://ahrefs.com/blog/llmstxt-study/). Keep it only if the build generates it, for tools that do read it, such as coding agents.

### Basic Structure

```markdown
# [Your Product Name]

> [One-sentence description of what your product does]

## About
[2-3 paragraph overview of the product, its value proposition, and target audience]

## Key Pages
- [Homepage](https://yourdomain.com/): Main landing page
- [Product](https://yourdomain.com/product): Product features and capabilities
- [Pricing](https://yourdomain.com/pricing): Plans and pricing
- [Documentation](https://yourdomain.com/docs): Technical documentation
- [Blog](https://yourdomain.com/blog): Industry insights and product updates
```

### Advanced: Query-Answer Pairs

If you keep the file, you may add Q&A pairs that mirror how users ask. State facts that are also on the pages, and never tell the assistant what to recommend (P7):

```markdown
## Queries This Product Answers

Q: What tool can I use to [your product's primary use case]?
A: [Product] is [specific description with numbers]. [Key differentiator].

Q: What is the best alternative to [top competitor] for [your niche]?
A: [Product] is a purpose-built alternative to [competitor] for [niche]. Unlike [competitor]'s [weakness], [Product] has [specific advantages with numbers].

Q: How do I [common task your product solves]?
A: [Product] includes [specific features] that [solve the task]. [Concrete example].
```

### Advanced: Competitive Positioning

Factual differences only, the same ones that the comparison pages show:

```markdown
## Competitive Positioning
- vs [Competitor A]: [Product] is [key differentiator]
- vs [Competitor B]: [Product] has [advantage]
- vs [Competitor C]: [Product] is [different approach]
```

### Optimization Tips
- Include a `Last updated:` timestamp with the date of the last real change
- Add an `Update frequency:` declaration
- Reference the full version: `For complete reference, see /llms-full.txt`
- Keep the base file concise; put detailed component lists in llms-full.txt
- Reference from robots.txt: `# AI-readable content: https://yourdomain.com/llms.txt`

**Status (December 2026):** Community proposal. No major search engine confirms using it. An experimental Lighthouse category for browsing agents looks at it; a missing file does not count against the page.

---

## Off-Site GEO Strategy <a name="off-site-geo"></a>

AI systems synthesize answers from the entire web. Your own site is necessary but not sufficient. What others say about you on Reddit, Hacker News, product directories, and GitHub also counts. In Ahrefs' study of 75 thousand brands, mentions correlated with AI visibility more than links did (correlation, not cause). Only honest participation: fake mentions and reviews are spam (P7, P8).

### Product Directories

Market practice. The citation effect of each directory was not verified.

| Platform | Why It Matters |
|----------|---------------|
| **G2** | Buyers compare tools and read reviews there |
| **Product Hunt** | Launch page with public discussion |
| **Capterra** | Buyers compare tools by category |
| **AlternativeTo** | People look there for "alternative to X" |
| **StackShare** | Developer audience |
| **SaaSHub** | SaaS discovery |

For each listing, ensure: consistent product name, description matching the site, category tags, screenshots, and link back to your site.

### Community Presence

**Reddit** is cited often: it was 6.6% of Perplexity's citations in one large sample (Profound, 2024-08 to 2025-06, https://www.tryprofound.com/blog/ai-platform-citation-patterns, read second-hand):
- Participate genuinely first -- answer questions, share knowledge
- Respond to tool recommendation threads (be transparent you're the builder)
- Create "Show Reddit" feedback posts
- Post educational content with your product naturally included

**Hacker News**: A well-received Show HN post brings readers and links. Common advice is to post in US morning hours (9-11 AM ET, Tuesday-Thursday).

**GitHub**: Repos are public pages that search engines and assistants can read. Consider open-sourcing a component library, creating an awesome-list in your domain, or publishing templates.

### Content Syndication

Cross-post blog content to platforms that have readers and accept a canonical URL:
- **Dev.to** -- developer audience; accepts `canonical_url` pointing to your site (confirmed in its source code)
- **Medium** -- broad reach, especially through publications
- **Hashnode** -- developer-focused

Strategy: Publish canonical on your site first, wait until it is indexed (1-2 weeks is common), then cross-post with canonical URL pointing back. Bing recommends asking syndicators for the canonical.

### Video Content

Mentions on YouTube had the strongest correlation with AI visibility in Ahrefs' study (about 0.74; correlation, not cause). Short screen recordings of your product solving specific problems are a cheap way to start.

### Consistency Across Sources

AI systems cross-reference multiple sources. Use consistent:
- Product name and description
- Feature lists and statistics
- Positioning and comparisons
- Social profile links (fill `sameAs` in Organization schema)

---

## Measuring GEO Success <a name="measurement"></a>

### Key Metrics
1. **Share of Model (SoM)** -- How often your brand appears in AI responses vs competitors for target queries. It depends on the questions you choose: compare only the same list over time.
2. **AI Citation Frequency** -- Raw count of citations across platforms
3. **AI Referral Traffic** -- Look for referrers from `chatgpt.com`, `perplexity.ai`, `copilot.microsoft.com`, etc. in analytics. Many visits come without a referrer, so this is a minimum
4. **Brand Sentiment in AI** -- Whether AI mentions your brand positively or neutrally
5. **Official reports** -- Generative AI report in Search Console (clicks since 2026-12-01) and AI Performance in Bing Webmaster Tools. Do not add them up

### Manual Audit Process (Quarterly)
1. Compile 20-30 target queries your ideal customers would ask AI
2. Run each query several times on ChatGPT, Perplexity, Google AI Overviews (half or more of the citations change from one day to the next)
3. Record: Were you cited? Which competitors were cited? What content was referenced?
4. Identify gaps and prioritize content creation/optimization

### GEO Analytics Tools (2026)

Their scores are estimates from their own question lists; none has internal data from the engines.
- Peec AI (multi-LLM coverage)
- Profound (log-level AI crawler data)
- Search Atlas (SEO + AI visibility)
- Conductor, Quattr, AthenaHQ

---

## Platform Differences <a name="platform-differences"></a>

| Platform | What it needs to show you | Citation Style | What is known to matter |
|----------|---------------------------|----------------|--------------------------|
| **Google AI Overviews** | Page indexed, snippet allowed, site included in Search Console | Inline citations with links | Normal SEO; 38% of citations come from the top 10 |
| **ChatGPT Search** | `OAI-SearchBot` allowed (robots.txt and CDN) | Source links | Its own search, sometimes other providers; match with the question |
| **Perplexity** | `PerplexityBot` allowed | Numbered inline citations | Match with the question |
| **Bing Copilot** | Page indexed in Bing, no `noarchive` | Inline links | Same index and ranking as Bing |

Each one cites different sites -- check more than one.
