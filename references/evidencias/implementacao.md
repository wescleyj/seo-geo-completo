# Implementação

Exemplos de Next.js, Nginx e Caddy executados em 2026-12-23 (Next.js 16.5.3, React 19.3, Nginx 1.24, Caddy 2.6). Troque `exemplo.com`, `Marca` e os textos.

Sumário: [Princípios](#princípios) · [Head](#head-em-html) · [JSON-LD](#json-ld) · [IndexNow](#indexnow-só-para-o-que-mudou) · [Next.js](#nextjs-16-app-router) · [Nginx](#nginx) · [Caddy](#caddy) · [Conferir](#conferir)

## Princípios
- Gerar title, description, canonical, hreflang e JSON-LD de uma fonte só, no servidor ou no build.
- `lastmod`/`dateModified` vêm de hash do conteúdo ou data de edição real, nunca da hora do build nem de "salvar".
- Lista de rotas única para pré-render, sitemap e IndexNow.
- Site só com JavaScript no cliente (SPA): pré-renderize as rotas públicas. Sem isso, Bing e robôs de IA veem uma página vazia.

## Head em HTML
A ordem importa: qualquer elemento fora da lista permitida encerra o `<head>` (P17). Pixel e gerenciador de tags que usam `<img>` ou `<iframe>` vão no `<body>`.
```html
<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Índices no PostgreSQL: quando o B-tree atrapalha | Marca</title>
<meta name="description" content="Quanto custa cada índice a mais no PostgreSQL, com os tempos medidos e o comando que acha os que ninguém usa.">
<link rel="canonical" href="https://exemplo.com/blog/indices">
<meta name="robots" content="max-image-preview:large">
<link rel="alternate" hreflang="pt-BR" href="https://exemplo.com/blog/indices">
<link rel="alternate" hreflang="en" href="https://exemplo.com/en/blog/indexes">
<link rel="alternate" hreflang="x-default" href="https://exemplo.com/blog/indices">
<meta property="og:type" content="article">
<meta property="og:title" content="Índices no PostgreSQL: quando o B-tree atrapalha">
<meta property="og:description" content="Quanto custa cada índice a mais no PostgreSQL, com os tempos medidos.">
<meta property="og:url" content="https://exemplo.com/blog/indices">
<meta property="og:image" content="https://exemplo.com/og/indices.png">
<meta property="og:image:alt" content="Gráfico do tempo de INSERT com e sem índices">
<meta property="og:site_name" content="Marca">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.png" sizes="96x96">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="Marca" href="/feed.xml">
<!-- JSON-LD aqui; depois, estilos e scripts -->
</head>
```
As três linhas de hreflang se repetem, iguais, na página em inglês. O canonical da página em inglês é o endereço dela.

## JSON-LD
Escape seguro (sem isso, um `</script>` no texto quebra a página):
```ts
const json = JSON.stringify(data).replace(/</g, '\\u003c');
`<script type="application/ld+json">${json}</script>`
```

### Nome do site (só na home)
```json
{"@context":"https://schema.org","@type":"WebSite","name":"Marca","alternateName":["marca.dev"],"url":"https://exemplo.com/"}
```
Não incluir `SearchAction` esperando caixa de busca no Google (recurso descontinuado).

### Perfil
```json
{"@context":"https://schema.org","@type":"ProfilePage","mainEntity":{"@type":"Person","@id":"https://exemplo.com/#person","name":"Nome Completo","image":"https://exemplo.com/nome-completo.jpg","sameAs":["https://github.com/usuario"]}}
```

### Artigo
```json
{"@context":"https://schema.org","@type":"BlogPosting","headline":"Título","image":"https://exemplo.com/capa.png","datePublished":"2026-12-10T12:00:00-03:00","author":{"@type":"Person","@id":"https://exemplo.com/#person","name":"Nome Completo","url":"https://exemplo.com/sobre"}}
```
`dateModified` só entra quando o texto mudou, com a mesma data na tela. Outros tipos: `../sugestoes/schema-templates.md`.

## IndexNow só para o que mudou
O Crawler Hints da Cloudflare não cobre HTML por padrão (`cloudflare.md`), então avise você mesmo.
1. Crie a chave uma vez e publique o arquivo na raiz: `python3 scripts/indexnow.py --gerar-chave public`
2. Copie `scripts/indexnow.py` para o projeto e rode a cada publicação:
```sh
# antes do deploy: guarda o sitemap que está no ar
curl -fsS https://exemplo.com/sitemap.xml -o /tmp/sitemap-antes.xml
# depois do deploy: compara e avisa novas, alteradas e removidas
python3 indexnow.py --antes /tmp/sitemap-antes.xml --depois https://exemplo.com/sitemap.xml --chave "$INDEXNOW_KEY" --enviar
```
Sem `--enviar`, só mostra. Se todas as páginas aparecem como alteradas, ele para: o `lastmod` costuma estar com a hora do build (P11). Se mudaram mesmo, repita com `--todas-mudaram`. Na primeira vez não há sitemap anterior: use `--primeira-vez`.

## Next.js 16 (App Router)
Erros que o Next.js não avisa:

| Armadilha | O que acontece | Saída |
|---|---|---|
| `canonical: '/'` no layout raiz | toda página que não define o seu aponta para a home | canonical por página |
| `alternates` ou `openGraph` na página | substitui o do layout inteiro, não soma | gere tudo numa função só |
| Rota dinâmica com `loading.tsx` ou `<Suspense>` acima do `notFound()` | página inexistente responde **200** (testado), com `noindex` | `generateStaticParams` com `dynamicParams = false`, ou sem `loading.tsx` nessa rota, ou checar o slug no `proxy.ts` |
| `generateMetadata` lento em rota dinâmica | title e canonical saem no `<body>` para Googlebot, OAI-SearchBot, GPTBot, ClaudeBot e PerplexityBot (testado) | página estática, ou `htmlLimitedBots: /.*/` no `next.config.ts` |
| Um só layout raiz em site bilíngue | `<html lang>` errado nas traduções | um layout raiz por idioma: `app/(pt)/layout.tsx`, `app/(en)/layout.tsx` |
| `lastModified: new Date()`, como no exemplo da documentação | data falsa em todo o sitemap (P11) | data do conteúdo |
| `priority` em `next/image` | descontinuado no 16 | `loading="eager"` com `fetchPriority="high"`, ou `preload` |
| `middleware.ts` | renomeado no 16 | `proxy.ts`; nunca para trocar idioma por Accept-Language |

Documentação: [imagem](https://nextjs.org/docs/app/api-reference/components/image) · [proxy](https://nextjs.org/docs/app/api-reference/file-conventions/proxy) · [metadados e streaming](https://nextjs.org/docs/app/api-reference/functions/generate-metadata#streaming-metadata) · [status em rota com loading](https://nextjs.org/docs/app/api-reference/file-conventions/loading#status-codes) · [htmlLimitedBots](https://nextjs.org/docs/app/api-reference/config/next-config-js/htmlLimitedBots). O guia de idiomas do Next.js sugere ler o Accept-Language; o Google pede para não redirecionar por ele (O12).

`lib/seo.tsx`, a fonte única:
```tsx
import type { Metadata } from 'next'

export const SITE = 'https://exemplo.com'
export const MARCA = 'Marca'

type Pagina = {
  titulo: string
  descricao: string
  caminho: string                      // '/blog/indices'
  traducoes?: Record<string, string>   // { 'pt-BR': '/blog/indices', en: '/en/blog/indexes' }
  imagem?: string
  publicado?: string                   // ISO 8601 com fuso
  alterado?: string                    // só quando o texto mudou de verdade
}

export function metaDaPagina(p: Pagina): Metadata {
  const imagem = { url: p.imagem ?? '/og.png', width: 1200, height: 630, alt: p.titulo }
  return {
    title: p.titulo,
    description: p.descricao,
    alternates: {
      canonical: p.caminho,
      languages: p.traducoes && { ...p.traducoes, 'x-default': p.traducoes['pt-BR'] },
      types: { 'application/rss+xml': '/feed.xml' },
    },
    openGraph: {
      title: p.titulo,
      description: p.descricao,
      url: p.caminho,
      siteName: MARCA,
      images: [imagem],
      ...(p.publicado
        ? { type: 'article' as const, publishedTime: p.publicado, modifiedTime: p.alterado }
        : { type: 'website' as const }),
    },
    twitter: { card: 'summary_large_image', images: [imagem] },
  }
}

export function JsonLd({ dado }: { dado: object }) {
  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: JSON.stringify(dado).replace(/</g, '\\u003c') }}
    />
  )
}
```

`app/(pt)/layout.tsx` (repita em `app/(en)/layout.tsx` com `lang="en"`):
```tsx
import type { Metadata } from 'next'
import { MARCA, SITE } from '@/lib/seo'

export const metadata: Metadata = {
  metadataBase: new URL(SITE),
  title: { template: `%s | ${MARCA}`, default: MARCA },
  robots: { googleBot: { 'max-image-preview': 'large' } },
  icons: { icon: '/favicon.png', apple: '/apple-touch-icon.png' },
}

export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="pt-BR">
      <body>{children}</body>
    </html>
  )
}
```

`app/(pt)/blog/[slug]/page.tsx`:
```tsx
import Image from 'next/image'
import { notFound } from 'next/navigation'
import { metaDaPagina } from '@/lib/seo'
import { posts } from '@/lib/posts'

type Props = { params: Promise<{ slug: string }> }

export const dynamicParams = false   // slug desconhecido responde 404 de verdade
export const generateStaticParams = () => posts.map(({ slug }) => ({ slug }))

async function acha(params: Props['params']) {
  const { slug } = await params
  return posts.find((p) => p.slug === slug) ?? notFound()
}

export async function generateMetadata({ params }: Props) {
  const post = await acha(params)
  return metaDaPagina({ ...post, caminho: `/blog/${post.slug}` })
}

export default async function Post({ params }: Props) {
  const post = await acha(params)
  return (
    <article>
      <h1>{post.titulo}</h1>
      <Image src={post.capa} alt={post.altDaCapa} width={800} height={400} loading="eager" fetchPriority="high" />
      {/* texto */}
    </article>
  )
}
```

`app/sitemap.ts` e `app/robots.ts`:
```ts
import type { MetadataRoute } from 'next'
import { SITE } from '@/lib/seo'
import { posts } from '@/lib/posts'

export default function sitemap(): MetadataRoute.Sitemap {
  return posts.map((p) => ({ url: `${SITE}/blog/${p.slug}`, lastModified: p.alterado ?? p.publicado }))
}
```
```ts
import type { MetadataRoute } from 'next'
import { SITE } from '@/lib/seo'

// Um grupo só. Grupo com nome de robô não herda os Disallow do *.
export default function robots(): MetadataRoute.Robots {
  return { rules: { userAgent: '*', disallow: ['/admin/'] }, sitemap: `${SITE}/sitemap.xml` }
}
```
Bloquear `/api/` no robots.txt só é seguro se a página não depende dela para mostrar conteúdo. O token correto do Google para treino é `Google-Extended`.

Depois do build, confira sem subir o site: `python3 scripts/auditar.py --pasta .next/server/app --base https://exemplo.com`

## Nginx
Nunca `try_files ... /index.html` em site com páginas próprias: toda URL inexistente vira 200 (P13).
```nginx
server {
    listen 80;
    server_name www.exemplo.com;
    return 301 https://exemplo.com$request_uri;
}

server {
    listen 80;
    server_name exemplo.com;
    root /srv/site;
    index index.html;

    # /blog/post serve /blog/post.html; o que não existe responde 404 de verdade
    location / {
        try_files $uri $uri.html $uri/index.html =404;
    }
    error_page 404 /404.html;
    location = /404.html { internal; }

    # Endereço único: a versão com .html vai para a limpa
    if ($request_uri ~ ^/(.*/)?index\.html(\?.*)?$) { return 301 https://exemplo.com/$1; }
    if ($request_uri ~ ^/(.+)\.html(\?.*)?$)        { return 301 https://exemplo.com/$1; }

    # Arquivo com hash no nome pode ficar em cache por um ano
    location ~* "\.[0-9a-f]{6,}\.(js|css|woff2|avif|webp)$" {
        add_header Cache-Control "public, max-age=31536000, immutable";
    }

    gzip on;
    gzip_types text/css application/javascript application/json application/xml image/svg+xml text/plain;
}
```
- Se os links e o canonical do site usam `.html`, tire os dois `if` e o `$uri.html`.
- HTTP para HTTPS: faça na CDN ("Always Use HTTPS") quando a origem só escuta a porta 80, para não criar laço.
- `X-Robots-Tag: noindex` em respostas que não devem ser indexadas (ex.: JSON de API que não seja necessário na busca). Cuidado: bloquear `/api/` no robots.txt pode impedir a renderização se o JS depender dela.
- Não deixe na pasta pública arquivos de projeto (`.md`, `.conf`, `.env`).

## Caddy
```caddyfile
www.exemplo.com {
	redir https://exemplo.com{uri} permanent
}

exemplo.com {
	root * /srv/site
	encode zstd gzip

	# Endereço único: a versão com .html vai para a limpa
	@indice path_regexp indice ^/(.*/)?index\.html$
	redir @indice /{re.indice.1} permanent
	@html path_regexp html ^/(.+)\.html$
	redir @html /{re.html.1} permanent

	# Arquivo com hash no nome pode ficar em cache por um ano
	@hash path_regexp \.[0-9a-f]{6,}\.(js|css|woff2|avif|webp)$
	header @hash Cache-Control "public, max-age=31536000, immutable"

	# /blog/post serve /blog/post.html; o que não existe responde 404 de verdade
	try_files {path} {path}.html {path}/index.html
	file_server

	handle_errors {
		rewrite * /{err.status_code}.html
		file_server
	}
}
```
O Caddy já manda `ETag` e responde 304, e cuida do HTTPS. Atrás do proxy da Cloudflare, use o modo Full (strict).

## Conferir
```sh
curl -sI https://exemplo.com/nao-existe-123 | head -1        # 404
curl -sI http://www.exemplo.com/ | grep -i "HTTP/\|location"   # 301 para o endereço final
curl -s https://exemplo.com/robots.txt                         # o que está no ar, com o que a CDN acrescentou
curl -s https://exemplo.com/blog/post | grep -c "uma frase do texto"   # 1 ou mais: vem sem JavaScript
```
Dados estruturados: https://search.google.com/test/rich-results e https://validator.schema.org . Desempenho: https://pagespeed.web.dev .
