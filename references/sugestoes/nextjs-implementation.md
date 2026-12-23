> **Sugestões, não regras.** Padrões extras de Next.js (App Router), conferidos com o Next.js 16.5.3 em 2026-12-23. Comece por `references/evidencias/implementacao.md`, que tem as armadilhas e a fonte única de metadados. Em conflito, vale a SKILL.md.

# Next.js SEO Implementation Guide

Code patterns for implementing SEO in Next.js 16 App Router projects.

## Table of Contents
1. [Metadata API](#metadata-api)
2. [JSON-LD Structured Data](#json-ld)
3. [Sitemap Generation](#sitemap)
4. [robots.txt](#robots)
5. [Open Graph & Twitter Cards](#og-twitter)
6. [Dynamic OG Images](#dynamic-og)
7. [Core Web Vitals](#cwv)
8. [Canonical URLs](#canonical)
9. [International SEO](#i18n)

---

## 1. Metadata API <a name="metadata-api"></a>

### Root Layout (Site-Wide Defaults)

```tsx
// app/layout.tsx
import type { Metadata } from 'next'

export const metadata: Metadata = {
  metadataBase: new URL('https://yourdomain.com'),
  title: {
    template: '%s | YourBrand',
    default: 'YourBrand - One-line value prop',
  },
  description: 'What the site delivers, in one or two sentences.',
  authors: [{ name: 'Author Name', url: 'https://yourdomain.com' }],
  creator: 'YourBrand',
  publisher: 'YourBrand',
  formatDetection: {
    email: false,
    address: false,
    telephone: false,
  },
  openGraph: {
    title: 'YourBrand - One-line value prop',
    description: 'Your OG description (can differ from meta description)',
    url: 'https://yourdomain.com',
    siteName: 'YourBrand',
    images: [{ url: '/og-default.png', width: 1200, height: 630, alt: 'YourBrand' }],
    locale: 'en_US',
    type: 'website',
  },
  twitter: {
    card: 'summary_large_image',
    title: 'YourBrand',
    description: 'Your Twitter card description',
    creator: '@yourhandle',
    images: ['/og-default.png'],
  },
  robots: {
    index: true,
    follow: true,
    googleBot: {
      index: true,
      follow: true,
      'max-video-preview': -1,
      'max-image-preview': 'large',
      'max-snippet': -1,
    },
  },
  // No alternates.canonical here: every page that does not set its own would inherit it
  // and point to the homepage. Set the canonical in each page.
}
```

Google ignores `keywords`, so it is not set. Metadata objects merge shallowly: a page that sets `openGraph` or `alternates` replaces the whole object from the layout.

### Dynamic Page Metadata

```tsx
// app/blog/[slug]/page.tsx
import type { Metadata, ResolvingMetadata } from 'next'

type Props = {
  params: Promise<{ slug: string }>
}

export async function generateMetadata(
  { params }: Props,
  parent: ResolvingMetadata
): Promise<Metadata> {
  const { slug } = await params
  const post = await getPost(slug)

  return {
    title: post.title,  // uses template: "Post Title | YourBrand"
    description: post.excerpt,
    authors: [{ name: post.author.name }],
    openGraph: {
      title: post.title,
      description: post.excerpt,
      type: 'article',
      publishedTime: post.publishedAt,
      modifiedTime: post.updatedAt,
      authors: [post.author.name],
      images: [{ url: post.coverImage, width: 1200, height: 630, alt: post.title }],
    },
    twitter: {
      card: 'summary_large_image',
      title: post.title,
      description: post.excerpt,
      images: [post.coverImage],
    },
    alternates: {
      canonical: `/blog/${slug}`,
    },
  }
}
```

### Noindex Pages (Admin, Dashboard, Search Results)

```tsx
// app/dashboard/layout.tsx
export const metadata: Metadata = {
  robots: {
    index: false,
    follow: false,
  },
}
```

---

## 2. JSON-LD Structured Data <a name="json-ld"></a>

### Reusable JSON-LD Component

```tsx
// components/JsonLd.tsx
interface JsonLdProps {
  data: object // accepts the WithContext<...> types from schema-dts
}

export function JsonLd({ data }: JsonLdProps) {
  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{
        __html: JSON.stringify(data).replace(/</g, '\\u003c'),
      }}
    />
  )
}
```

### Usage with Type Safety

```bash
npm install schema-dts
```

```tsx
// app/page.tsx
import { JsonLd } from '@/components/JsonLd'
import type { Organization, WebSite, WithContext } from 'schema-dts'

export default function HomePage() {
  const orgSchema: WithContext<Organization> = {
    '@context': 'https://schema.org',
    '@type': 'Organization',
    name: 'YourBrand',
    url: 'https://yourdomain.com',
    logo: 'https://yourdomain.com/logo.png',
    description: 'What your company does',
    sameAs: [
      'https://twitter.com/yourhandle',
      'https://linkedin.com/company/yourcompany',
      'https://github.com/yourcompany',
    ],
    contactPoint: {
      '@type': 'ContactPoint',
      email: 'support@yourdomain.com',
      contactType: 'customer support',
    },
  }

  const websiteSchema: WithContext<WebSite> = {
    '@context': 'https://schema.org',
    '@type': 'WebSite',
    name: 'YourBrand',
    alternateName: 'yourdomain.com',
    url: 'https://yourdomain.com/',
  }

  return (
    <>
      <JsonLd data={orgSchema} />
      <JsonLd data={websiteSchema} />
      {/* Page content */}
    </>
  )
}
```

See `schema-templates.md` for complete JSON-LD templates for every page type.

---

## 3. Sitemap Generation <a name="sitemap"></a>

### Dynamic Sitemap

```ts
// app/sitemap.ts
import type { MetadataRoute } from 'next'

const BASE_URL = 'https://yourdomain.com'

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  // Static pages: the date of the last real change, updated by hand or taken from git.
  // Never new Date(): it marks every page as changed on every build (P11).
  const staticPages: MetadataRoute.Sitemap = [
    { url: `${BASE_URL}/`, lastModified: '2026-12-01' },
    { url: `${BASE_URL}/pricing`, lastModified: '2026-11-14' },
    { url: `${BASE_URL}/about`, lastModified: '2026-06-02' },
    { url: `${BASE_URL}/contact` }, // date unknown: leave lastModified out
  ]

  // Dynamic pages (e.g., blog posts)
  const posts = await getAllPosts()
  const blogPages: MetadataRoute.Sitemap = posts.map((post) => ({
    url: `${BASE_URL}/blog/${post.slug}`,
    lastModified: post.updatedAt,
  }))

  return [...staticPages, ...blogPages]
}
```

Google and Bing ignore `changeFrequency` and `priority`, so they are left out.

### Multiple Sitemaps (Large Sites, 50k+ URLs)

```ts
// app/blog/sitemap.ts
import type { MetadataRoute } from 'next'

export async function generateSitemaps() {
  const totalPosts = await getPostCount()
  const sitemapCount = Math.ceil(totalPosts / 50000)
  return Array.from({ length: sitemapCount }, (_, i) => ({ id: i }))
}

export default async function sitemap(
  props: { id: Promise<string> }
): Promise<MetadataRoute.Sitemap> {
  const id = Number(await props.id)
  const start = id * 50000
  const posts = await getPosts({ offset: start, limit: 50000 })

  return posts.map((post) => ({
    url: `https://yourdomain.com/blog/${post.slug}`,
    lastModified: new Date(post.updatedAt),
  }))
}
```

---

## 4. robots.txt <a name="robots"></a>

### Dynamic robots.txt

```ts
// app/robots.ts
import type { MetadataRoute } from 'next'

export default function robots(): MetadataRoute.Robots {
  return {
    // One group for everybody. It already allows AI crawlers outside the private areas.
    rules: { userAgent: '*', disallow: ['/admin/', '/dashboard/', '/private/'] },
    sitemap: 'https://yourdomain.com/sitemap.xml',
  }
}
```

A group that names a bot does not inherit the `Disallow` lines of `*`. Add one only to treat that bot differently, and repeat the lines. Example: out of training, still in search:

```ts
rules: [
  { userAgent: '*', disallow: ['/admin/', '/dashboard/', '/private/'] },
  { userAgent: ['GPTBot', 'ClaudeBot', 'Google-Extended', 'Applebot-Extended', 'CCBot'], disallow: '/' },
],
```

Block `/api/` only if no public page needs it to show content.

---

## 5. Open Graph & Twitter Cards <a name="og-twitter"></a>

### File-Based OG Images (Static)

Place image files directly in route folders:
```
app/
  opengraph-image.png      → Default OG image (1200x630)
  twitter-image.png         → Default Twitter image
  blog/
    [slug]/
      opengraph-image.tsx   → Dynamic per-post OG image
```

### Per-Page OG Configuration

Missing Open Graph and Twitter titles and descriptions fall back to the title and description of the page. The `openGraph` object itself is not merged with the layout: if a page sets it, set all its fields. See the dynamic metadata example in section 1.

---

## 6. Dynamic OG Image Generation <a name="dynamic-og"></a>

```tsx
// app/blog/[slug]/opengraph-image.tsx
import { ImageResponse } from 'next/og'

export const alt = 'Blog post preview'
export const size = { width: 1200, height: 630 }
export const contentType = 'image/png'

export default async function Image({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params
  const post = await getPost(slug)

  return new ImageResponse(
    (
      <div
        style={{
          height: '100%',
          width: '100%',
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'flex-start',
          justifyContent: 'center',
          backgroundColor: '#0a0a0a',
          padding: '60px 80px',
        }}
      >
        <div style={{ fontSize: 24, color: '#00d4aa', marginBottom: 16 }}>
          yourdomain.com
        </div>
        <div style={{ fontSize: 56, fontWeight: 700, color: '#ffffff', lineHeight: 1.2 }}>
          {post.title}
        </div>
        <div style={{ fontSize: 24, color: '#a0a0a0', marginTop: 24 }}>
          {/* One string: a <div> with several children needs display: flex */}
          {`${post.author.name} · ${new Date(post.publishedAt).toLocaleDateString('en-US')}`}
        </div>
      </div>
    ),
    { ...size }
  )
}
```

---

## 7. Core Web Vitals <a name="cwv"></a>

### LCP Optimization

```tsx
// Hero image: not lazy, and asked for first. In Next.js 16 the priority prop is deprecated.
import Image from 'next/image'

<Image src="/hero.jpg" alt="What the image shows" width={1200} height={600} loading="eager" fetchPriority="high" sizes="100vw" />
```

```tsx
// Use next/font to eliminate font layout shift
import { Inter, JetBrains_Mono } from 'next/font/google'

const inter = Inter({ subsets: ['latin'], display: 'swap', variable: '--font-sans' })
const jetbrainsMono = JetBrains_Mono({ subsets: ['latin'], display: 'swap', variable: '--font-mono' })

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={`${inter.variable} ${jetbrainsMono.variable}`}>
      <body>{children}</body>
    </html>
  )
}
```

### INP Optimization

```tsx
'use client' // ssr: false only works inside a Client Component

// Lazy-load heavy client components
import dynamic from 'next/dynamic'

const HeavyChart = dynamic(() => import('@/components/HeavyChart'), {
  loading: () => <div className="h-64 animate-pulse bg-gray-100 rounded" />,
  ssr: false,
})
```

### CLS Prevention

```tsx
// Always specify dimensions for media
<Image src="/photo.jpg" alt="..." width={800} height={450} />

// Use aspect-ratio for dynamic containers
<div style={{ aspectRatio: '16/9' }}>{/* video embed */}</div>
```

### Streaming with Suspense

```tsx
import { Suspense } from 'react'

export default function Page() {
  return (
    <main>
      <h1>Dashboard</h1>
      <Suspense fallback={<div className="h-32 animate-pulse" />}>
        <SlowDataComponent />
      </Suspense>
    </main>
  )
}
```

Keep the main text and links outside `ssr: false` and outside slow boundaries. In a dynamic route, a `loading.tsx` or `<Suspense>` above `notFound()` makes missing pages answer 200 instead of 404 (P13): check the slug before the boundary, or use `generateStaticParams` with `dynamicParams = false`.

---

## 8. Canonical URLs <a name="canonical"></a>

### Per-Page Canonical

```tsx
// Always set canonical on dynamic routes
export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params
  return {
    alternates: {
      canonical: `/blog/${slug}`,  // resolved against metadataBase
    },
  }
}
```

### Canonical with Language Alternates

```tsx
export const metadata: Metadata = {
  alternates: {
    canonical: '/pricing',
    languages: {
      'en-US': '/en/pricing',
      'de-DE': '/de/pricing',
      'x-default': '/en/pricing',
    },
  },
}
```

---

## 9. International SEO <a name="i18n"></a>

### Folder Structure

```
app/
  [locale]/
    layout.tsx
    page.tsx
    blog/[slug]/page.tsx
proxy.ts
```

The root layout is `app/[locale]/layout.tsx`, so that `<html lang>` matches the language of the page.

### Proxy for URLs Without a Locale

Google advises against redirecting by browser language or IP: Googlebot does not send `Accept-Language`, and people get stuck in the wrong version. Send URLs without a locale to one fixed default, and offer the other languages with a visible link.

```ts
// proxy.ts (middleware.ts before Next.js 16)
import { NextRequest, NextResponse } from 'next/server'

const locales = ['en', 'de', 'es']
const defaultLocale = 'en'

export function proxy(request: NextRequest) {
  const { pathname } = request.nextUrl
  const hasLocale = locales.some((l) => pathname === `/${l}` || pathname.startsWith(`/${l}/`))
  if (hasLocale) return

  // Fixed default: no Accept-Language, no geolocation.
  const url = request.nextUrl.clone()
  url.pathname = pathname === '/' ? `/${defaultLocale}` : `/${defaultLocale}${pathname}`
  return NextResponse.redirect(url, 308)
}

export const config = {
  // Skip files (anything with a dot), such as robots.txt, sitemap.xml and images.
  matcher: ['/((?!_next|api|.*\\..*).*)'],
}
```

### Localized Sitemap with hreflang

```ts
// app/sitemap.ts
import type { MetadataRoute } from 'next'

const BASE_URL = 'https://yourdomain.com'
const locales = ['en', 'de', 'es']

// path -> date of the last real change
const routes = { '': '2026-12-01', '/pricing': '2026-11-14', '/about': '2026-06-02', '/blog': '2026-12-10' }

export default function sitemap(): MetadataRoute.Sitemap {
  return Object.entries(routes).flatMap(([route, changed]) =>
    locales.map((locale) => ({
      url: `${BASE_URL}/${locale}${route}`,
      lastModified: changed,
      alternates: {
        languages: {
          ...Object.fromEntries(locales.map((l) => [l, `${BASE_URL}/${l}${route}`])),
          'x-default': `${BASE_URL}/en${route}`,
        },
      },
    }))
  )
}
```

### Per-Page hreflang Metadata

```tsx
// app/[locale]/page.tsx
export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { locale } = await params
  return {
    alternates: {
      canonical: `https://yourdomain.com/${locale}`,
      languages: {
        en: 'https://yourdomain.com/en',
        de: 'https://yourdomain.com/de',
        es: 'https://yourdomain.com/es',
        'x-default': 'https://yourdomain.com/en',
      },
    },
  }
}
```
