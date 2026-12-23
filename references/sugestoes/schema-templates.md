> **Sugestões, não regras.** Modelos de JSON-LD, conferidos em 2026-12-23 (tipos do `schema-dts` 2.1). Marque só o que está visível na página (P10) e nunca preencha avaliação, preço ou data que não existam. Em conflito, vale a SKILL.md.

# JSON-LD Schema Templates

Copy-paste templates for common page types. All use JSON-LD format with `schema-dts` types. Replace placeholder values with actual data, and delete the fields you have no data for.

Install type safety: `npm install schema-dts`

## Table of Contents
1. [Organization (Homepage)](#organization)
2. [WebSite (Site Name)](#website)
3. [SoftwareApplication (SaaS Product)](#software)
4. [Product with Pricing](#product)
5. [Article / BlogPosting](#article)
6. [FAQPage](#faq)
7. [BreadcrumbList](#breadcrumb)
8. [ProfilePage and Person (Author)](#person)
9. [HowTo (Tutorial)](#howto)
10. [Combining Multiple Schemas](#combining)

---

## 1. Organization <a name="organization"></a>

Use on: Homepage, About page, or root layout.

```tsx
import type { Organization, WithContext } from 'schema-dts'

const organizationSchema: WithContext<Organization> = {
  '@context': 'https://schema.org',
  '@type': 'Organization',
  name: 'YourBrand',
  url: 'https://yourdomain.com',
  logo: 'https://yourdomain.com/logo.png',
  description: 'One or two sentences describing what your company does.',
  foundingDate: '2022',
  sameAs: [
    'https://twitter.com/yourhandle',
    'https://linkedin.com/company/yourcompany',
    'https://github.com/yourcompany',
  ],
  contactPoint: {
    '@type': 'ContactPoint',
    email: 'support@yourdomain.com',
    contactType: 'customer support',
    availableLanguage: ['English'],
  },
}
```

---

## 2. WebSite (Site Name) <a name="website"></a>

Use on: Homepage of the domain or subdomain only. It tells Google the name of the site (O27).

```tsx
import type { WebSite, WithContext } from 'schema-dts'

const websiteSchema: WithContext<WebSite> = {
  '@context': 'https://schema.org',
  '@type': 'WebSite',
  name: 'YourBrand',
  alternateName: ['YB', 'yourdomain.com'],
  url: 'https://yourdomain.com/',
  description: 'Brief description of your website.',
}
```

`SearchAction` is left out: Google removed the sitelinks search box in 2024 (P16). Existing markup does no harm.

---

## 3. SoftwareApplication (SaaS Product) <a name="software"></a>

Use on: Product pages, feature pages for SaaS products.

```tsx
import type { SoftwareApplication, WithContext } from 'schema-dts'

const softwareSchema: WithContext<SoftwareApplication> = {
  '@context': 'https://schema.org',
  '@type': 'SoftwareApplication',
  name: 'YourProduct',
  url: 'https://yourdomain.com/product',
  description: 'What your software does in 1-2 sentences.',
  applicationCategory: 'BusinessApplication',  // or DeveloperApplication, DesignApplication, etc.
  operatingSystem: 'Web',
  offers: {
    '@type': 'AggregateOffer',
    priceCurrency: 'USD',
    lowPrice: '0',       // Free tier
    highPrice: '299',     // Highest tier
    offerCount: '3',      // Number of plans
  },
  // aggregateRating only with real reviews that the page shows. Without them, leave it out:
  // there are no stars, but nothing is wrong. An invented rating is spam (P8, P10).
  // aggregateRating: { '@type': 'AggregateRating', ratingValue: '...', ratingCount: '...' },
  author: {
    '@type': 'Organization',
    name: 'YourBrand',
    url: 'https://yourdomain.com',
  },
  screenshot: 'https://yourdomain.com/product-screenshot.png',
  featureList: [
    'Feature one description',
    'Feature two description',
    'Feature three description',
  ],
}
```

---

## 4. Product with Pricing <a name="product"></a>

Use on: Pricing pages. Create one Product per plan. Google asks for `name` and at least one of `offers`, `review` or `aggregateRating`. For physical goods, add `itemCondition: 'https://schema.org/NewCondition'`.

```tsx
import type { Product, WithContext } from 'schema-dts'

const pricingSchema: WithContext<Product> = {
  '@context': 'https://schema.org',
  '@type': 'Product',
  name: 'YourProduct Pro Plan',
  description: 'Professional plan with advanced features.',
  brand: {
    '@type': 'Brand',
    name: 'YourBrand',
  },
  offers: {
    '@type': 'Offer',
    url: 'https://yourdomain.com/pricing',
    priceCurrency: 'USD',
    price: '49',
    // priceValidUntil only if the price really has an end date
    availability: 'https://schema.org/InStock',
  },
}
```

---

## 5. Article / BlogPosting <a name="article"></a>

Use on: Blog posts, guides, thought leadership content.

```tsx
import type { BlogPosting, WithContext } from 'schema-dts'

function createArticleSchema(post: {
  title: string
  description: string
  slug: string
  author: { name: string; url: string }
  publishedAt: string   // ISO 8601 with time zone
  updatedAt?: string    // only when the text really changed; show the same date on the page
  coverImage: string
  tags: string[]
}): WithContext<BlogPosting> {
  return {
    '@context': 'https://schema.org',
    '@type': 'BlogPosting',
    headline: post.title,
    description: post.description,
    url: `https://yourdomain.com/blog/${post.slug}`,
    image: post.coverImage,
    datePublished: post.publishedAt,
    ...(post.updatedAt && { dateModified: post.updatedAt }),
    author: {
      '@type': 'Person',
      name: post.author.name,   // the name only, without title or "By"
      url: post.author.url,     // page that introduces the author (O21)
    },
    publisher: {
      '@type': 'Organization',
      name: 'YourBrand',
      logo: {
        '@type': 'ImageObject',
        url: 'https://yourdomain.com/logo.png',
      },
    },
    mainEntityOfPage: {
      '@type': 'WebPage',
      '@id': `https://yourdomain.com/blog/${post.slug}`,
    },
    keywords: post.tags.join(', '),
  }
}
```

---

## 6. FAQPage <a name="faq"></a>

Optional. Google has shown no FAQ rich result since 2026-05-07, and studies found no effect on AI citations. What matters is that the questions and answers are visible text. If you use it, every question must be on the page. For questions asked and answered by users, use `QAPage`.

```tsx
import type { FAQPage, WithContext } from 'schema-dts'

function createFAQSchema(
  faqs: Array<{ question: string; answer: string }>
): WithContext<FAQPage> {
  return {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    mainEntity: faqs.map((faq) => ({
      '@type': 'Question' as const,
      name: faq.question,
      acceptedAnswer: {
        '@type': 'Answer' as const,
        text: faq.answer,
      },
    })),
  }
}

// Usage:
const faqSchema = createFAQSchema([
  {
    question: 'What is YourProduct?',
    answer: 'YourProduct is a cloud-based platform that helps teams...',
  },
  {
    question: 'How much does it cost?',
    answer: 'YourProduct offers a free tier for up to 3 users. Pro plans start at $49/month.',
  },
  {
    question: 'Do you offer a free trial?',
    answer: 'Yes, all paid plans include a 14-day free trial with full access to all features.',
  },
])
```

---

## 7. BreadcrumbList <a name="breadcrumb"></a>

Use on: Any interior page to help search engines understand site hierarchy. Google shows it on desktop and asks for two or more items.

```tsx
import type { BreadcrumbList, WithContext } from 'schema-dts'

function createBreadcrumbSchema(
  items: Array<{ name: string; url: string }>
): WithContext<BreadcrumbList> {
  return {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: items.map((item, index) => ({
      '@type': 'ListItem' as const,
      position: index + 1,
      name: item.name,
      item: item.url,
    })),
  }
}

// Usage:
const breadcrumbSchema = createBreadcrumbSchema([
  { name: 'Home', url: 'https://yourdomain.com' },
  { name: 'Blog', url: 'https://yourdomain.com/blog' },
  { name: 'Post Title', url: 'https://yourdomain.com/blog/post-slug' },
])
```

---

## 8. ProfilePage and Person (Author) <a name="person"></a>

Use on: Author pages, team pages, "about me" pages. For a page about one person, wrap the `Person` in a `ProfilePage`, which Google supports. It makes clear who the author is; it is not a ranking factor.

```tsx
import type { Person, ProfilePage, WithContext } from 'schema-dts'

const author: Person = {
  '@type': 'Person',
  '@id': 'https://yourdomain.com/#jane-smith',   // reuse this @id in the author of each article
  name: 'Jane Smith',
  url: 'https://yourdomain.com/team/jane-smith',
  image: 'https://yourdomain.com/team/jane-smith.jpg',
  jobTitle: 'Head of Data Engineering',
  worksFor: {
    '@type': 'Organization',
    name: 'YourBrand',
    url: 'https://yourdomain.com',
  },
  sameAs: [
    'https://linkedin.com/in/janesmith',
    'https://twitter.com/janesmith',
    'https://github.com/janesmith',
  ],
  description: 'Jane is a data engineering leader with 12 years of experience building scalable data platforms.',
}

const authorSchema: WithContext<ProfilePage> = {
  '@context': 'https://schema.org',
  '@type': 'ProfilePage',
  mainEntity: author,
}
```

---

## 9. HowTo (Tutorial) <a name="howto"></a>

Optional. Google has shown no HowTo rich result since 2023. Write the steps as a visible numbered list; the markup only repeats them.

```tsx
import type { HowTo, WithContext } from 'schema-dts'

const howToSchema: WithContext<HowTo> = {
  '@context': 'https://schema.org',
  '@type': 'HowTo',
  name: 'How to Set Up a Data Pipeline with YourProduct',
  description: 'Learn how to create your first data pipeline in under 10 minutes.',
  totalTime: 'PT10M',
  step: [
    {
      '@type': 'HowToStep',
      name: 'Create an account',
      text: 'Sign up at yourdomain.com and complete the onboarding wizard.',
      url: 'https://yourdomain.com/docs/getting-started#step-1',
    },
    {
      '@type': 'HowToStep',
      name: 'Connect your data source',
      text: 'Navigate to Settings > Connections and add your database credentials.',
      url: 'https://yourdomain.com/docs/getting-started#step-2',
    },
    {
      '@type': 'HowToStep',
      name: 'Define your pipeline',
      text: 'Use the visual editor to drag and connect transformation nodes.',
      url: 'https://yourdomain.com/docs/getting-started#step-3',
    },
  ],
}
```

---

## 10. Combining Multiple Schemas <a name="combining"></a>

Use the schemas that describe what the page has; one or two are usual. Use the JsonLd component (`nextjs-implementation.md`, section 2) for each:

```tsx
// app/blog/[slug]/page.tsx
import { JsonLd } from '@/components/JsonLd'

type Props = { params: Promise<{ slug: string }> }

export default async function BlogPost({ params }: Props) {
  const { slug } = await params
  const post = await getPost(slug)

  const articleSchema = createArticleSchema(post)
  const breadcrumbSchema = createBreadcrumbSchema([
    { name: 'Home', url: 'https://yourdomain.com' },
    { name: 'Blog', url: 'https://yourdomain.com/blog' },
    { name: post.title, url: `https://yourdomain.com/blog/${post.slug}` },
  ])

  return (
    <>
      <JsonLd data={articleSchema} />
      <JsonLd data={breadcrumbSchema} />
      <article>{/* content */}</article>
    </>
  )
}
```

### Common Page Type Combinations

| Page | Schema 1 | Schema 2 | Notes |
|------|----------|----------|-------|
| Homepage | WebSite | Organization or Person | WebSite only on the homepage |
| Product page | SoftwareApplication | BreadcrumbList | Rating only if real and visible |
| Pricing page | Product (per plan) | BreadcrumbList | FAQ as visible text |
| Blog post | BlogPosting | BreadcrumbList | -- |
| Docs / Tutorial | TechArticle | BreadcrumbList | HowTo optional, no rich result |
| Author page | ProfilePage + Person | BreadcrumbList | -- |
| FAQ page | BreadcrumbList | FAQPage | FAQPage optional, no rich result |
| Comparison page | Product (multiple) | BreadcrumbList | Compare in an HTML table |
