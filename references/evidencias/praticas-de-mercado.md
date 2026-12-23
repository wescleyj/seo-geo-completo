# O que sites grandes fazem e números da web. Consultado em 2026-12-23.

Origem das sugestões S. [Código] = lido no repositório público do site em dezembro de 2026. [Medição] = Web Almanac 2025, HTTP Archive, milhões de páginas: https://almanac.httparchive.org/en/2025/seo

**Site grande fazer não prova que ajuda.** Serve para desempate e para saber o que é comum. Dois contraexemplos da mesma leitura: o sitemap do Node.js põe a hora atual em todo `lastmod`, e o GitHub Docs lista no hreflang os outros idiomas sem a própria página. O Google pede o contrário nos dois casos.

## O que há no código de sites conhecidos

| Site | O que faz | Regra ou sugestão |
|---|---|---|
| react.dev | canonical próprio sem parâmetros; hreflang só para traduções prontas, com `x-default`; `og:image` padrão; cartão grande no Twitter; fonte com preload; llms.txt | O10, O12, S3, S8, S11 |
| Cloudflare Docs | canonical, JSON-LD, datas de publicação e alteração, RSS, versão Markdown anunciada no `<head>`, llms.txt, `Content-Signal` | O10, O22, S7, S11 |
| GitHub Docs | `og:*` e cartão em toda página; `noindex` em página oculta e versão antiga; servidores de teste com `Disallow: /`; Markdown e llms.txt anunciados | S3, O5, S11 |
| dev.to (Forem) | aceita canonical para o blog original de quem republica; `noindex` em post de nota baixa ou suspeito; bloqueia a busca interna no robots.txt; RSS | S23, O31, O11, S7 |
| Supabase | `BreadcrumbList` e `TechArticle`; troca `<`, `>` e `&` no JSON-LD | S5, O28 |
| TabNews | Open Graph, canonical, RSS | S3, O10, S7 |

Padrão que se repete: canonical próprio, Open Graph completo, RSS e `noindex` no que é fraco ou antigo. O dev.to ainda publica meta keywords, que o Google ignora: hábito, não efeito.

## A web em números [Medição]
Use para mostrar que algo é comum, ou que um erro é comum. Não use como meta.

| Item | Número |
|---|---|
| Página com elemento inválido no `<head>` (P17) | 10%; em 23 a 27% desses casos é um `<img>` |
| Imagem LCP com lazy loading (P18) | 16% |
| `fetchpriority="high"` na imagem LCP | 17% |
| Core Web Vitals bons (O16) | cerca de 50% no celular, 60% no computador |
| Title | 98% das páginas; mediana de 77 a 79 caracteres |
| Description | 67% das páginas; mediana de 274 caracteres |
| `<h1>` com texto | 66% |
| Imagens com `alt`, na página mediana | 60% |
| Canonical | 67 a 68%; em 2 a 3% o JavaScript troca o que veio do servidor |
| Link com texto descritivo | 85 a 93% das páginas passam |
| Palavras visíveis na página interna mediana | 323 a 339 |
| `rel="sponsored"` ou `rel="ugc"` (O30) | 0,5% cada |
| Dados estruturados | metade das páginas; só 2% por JavaScript |
| robots.txt que cita GPTBot | 4,5% |
| llms.txt | 2,1%, e 40% deles gerados por um plugin de WordPress |

A mediana de 77 caracteres em title mostra que "50 a 60" é costume de guia, não da web.

## O que o Lighthouse 13 confere em SEO [Código]
Bom como conferência rápida, não como nota de SEO: página rastreável, title, description, status HTTP, texto dos links, links rastreáveis, robots.txt, `alt`, hreflang, canonical.
- Em português ele reprova links com só "clique aqui", "veja mais", "mais informações", "mais" ou "ir".
- Canonical precisa ser absoluto, e não pode apontar para a home nem para outra versão de idioma.
- Viewport, tamanho de fonte e área de toque saíram da categoria SEO em 2024.
- A categoria experimental de navegação por agentes olha árvore de acessibilidade, CLS e llms.txt. Não é critério da Busca.
- Nota 100 não quer dizer que o site indexa ou aparece.
