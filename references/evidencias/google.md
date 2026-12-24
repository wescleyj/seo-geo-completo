# Google (tudo [Oficial] salvo indicação). Consultado em 2026-12-23.

[2ª mão] = lido em fonte secundária que cita a página indicada; a página não foi reaberta nesta revisão. Reabra antes de tratar como certo.

Sumário: [Rastreamento](#rastreamento-e-indexação) · [Head](#head-válido) · [Ranking](#ranking) · [Conteúdo](#conteúdo-e-e-e-a-t) · [Título e snippet](#títulos-snippets-nome-do-site-favicon) · [Imagens](#imagens-e-associar-foto-a-nome) · [Dados estruturados](#dados-estruturados) · [Sitemap, canonical, hreflang](#sitemap-canonical-hreflang) · [JavaScript](#javascript) · [Experiência](#experiência-da-página) · [Links](#links-pagos-afiliados-e-de-usuários) · [Spam](#spam-vale-também-para-respostas-de-ia) · [Mudanças de 2026](#o-que-mudou-em-2026) · [Googlers](#o-que-pessoas-do-google-disseram)

## Rastreamento e indexação
- Indexação e exibição não são garantidas, mesmo cumprindo tudo. https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Links rastreáveis são `<a href>`; `onclick`/`span` não são confiáveis. Toda página importante deve receber pelo menos um link interno. O texto do link deve fazer sentido lido sozinho; "Leia mais" é exemplo ruim da própria página. https://developers.google.com/search/docs/crawling-indexing/links-crawlable
- **Tamanho:** o Googlebot busca só os primeiros 2 MB de cada arquivo (com o cabeçalho HTTP) e 64 MB de PDF. O resto não vai para a indexação. CSS e JS contam cada um por si. Por isso title, canonical, JSON-LD e texto principal vêm cedo no HTML. https://developers.google.com/search/docs/crawling-indexing/googlebot · https://developers.google.com/search/blog/2026/03/crawler-blog-post
- Os 15 MB que ainda circulam são o limite padrão dos rastreadores e buscadores de página do Google em geral; cada robô pode ter limite menor, e o Googlebot na Busca tem 2 MB. Conferido em 2026-12-24: https://developers.google.com/crawling/docs/crawlers-fetchers/overview-google-crawlers
- robots.txt controla rastreamento, não indexação; URL bloqueada ainda pode aparecer. Para tirar do índice: `noindex` (a página precisa ser rastreável) ou senha. https://developers.google.com/search/docs/crawling-indexing/robots/intro
- Um rastreador segue só o grupo mais específico; o grupo `*` não se soma. Só `user-agent`, `allow`, `disallow`, `sitemap`; `crawl-delay` não é suportado. O que passa de 500 KiB é ignorado. https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec
- O leitor oficial aceita erros de digitação em `disallow` e `user-agent`, mas não corrige nome de robô: `GoogleExtended` não vale por `Google-Extended`. https://github.com/google/robotstxt
- `noindex` dentro do robots.txt não funciona desde 2019-09-01. [2ª mão] https://developers.google.com/search/blog/2019/07/a-note-on-unsupported-rules-in-robotstxt
- robots.txt com 5xx, 429 ou sem resposta: o Google para de rastrear por 12 horas e depois usa a última cópia por até 30 dias. Com 4xx, age como se não houvesse regra. [2ª mão] https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec
- 404/410: saem do índice (tratados igual). Soft 404 = 200 com erro. 5xx/429: reduz rastreamento. Até 10 saltos de redirect. https://developers.google.com/crawling/docs/troubleshooting/http-status-codes
- Não bloqueie URLs 404 no robots.txt nem mande todas para a home (orientação de 2026-11-27). https://developers.google.com/search/updates
- 301/308 = sinal forte de canonical; 302/307 não. https://developers.google.com/search/docs/crawling-indexing/301-redirects
- Recrawl: URL Inspection (há cota) ou sitemap; leva de dias a semanas; repetir o pedido não acelera. https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl
- Indexing API só para JobPosting e BroadcastEvent em VideoObject. Não usar em site comum. https://developers.google.com/search/apis/indexing-api/v3/quickstart
- O endereço de "ping" de sitemap foi desligado em 2023. [2ª mão] https://developers.google.com/search/blog/2023/06/sitemaps-lastmod-ping
- "Orçamento de rastreamento" só preocupa sites com mais de 1 milhão de páginas que mudam toda semana, ou 10 mil que mudam todo dia. [2ª mão] https://developers.google.com/crawling/docs/crawl-budget
- HTTP/2 não melhora ranking. https://developers.google.com/search/docs/crawling-indexing/googlebot
- Paginação: uma URL e um canonical por página, ligadas por `<a href>`; não apontar todas para a primeira. `rel=prev/next` não é usado. [2ª mão] https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading
- Mudança de domínio: 301 e "Mudança de endereço" no Search Console para todas as variantes de subdomínio (2026-06-17). https://developers.google.com/search/updates
- Versão móvel é a indexada: mesmo conteúdo, links, meta tags e dados estruturados do computador. https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing

## Head válido
- No `<head>` só cabem `title`, `meta`, `link`, `script`, `style`, `base`, `noscript` e `template`. Qualquer outro (`<img>` de pixel, `<iframe>` de gerenciador de tags, `<div>`) encerra o head ali. https://developers.google.com/search/docs/crawling-indexing/valid-page-metadata
- Depois disso, canonical e hreflang são ignorados. A meta robots continua valendo mesmo fora do head (documentado em 2026-03-24 [2ª mão]).
- Cerca de 10% das páginas têm esse defeito. [Medição] https://almanac.httparchive.org/en/2025/seo
- Ordem prática: charset, title, canonical, robots, hreflang, description, JSON-LD, depois o resto.

## Ranking
- Cinco grupos: significado, relevância, qualidade, usabilidade, contexto; o peso varia com a consulta. https://www.google.com/search/howsearchworks/how-search-works/ranking-results/
- Sistemas listados: BERT, neural matching, RankBrain, passage ranking, análise de links/PageRank, frescor, conteúdo original, informação confiável, reviews, diversidade de sites (em geral até 2 resultados por site), deduplicação, detecção de spam, entre outros. O antigo "helpful content system" foi incorporado ao núcleo em março de 2024. https://developers.google.com/search/docs/appearance/ranking-systems-guide
- HTTPS é sinal de ranking, leve. https://developers.google.com/search/blog/2014/08/https-as-ranking-signal
- Extensão de domínio (.dev, .com, .ai) não dá vantagem nem desvantagem; só a de país indica localização. https://developers.google.com/search/blog/2015/07/googles-handling-of-new-top-level
- Cliques, âncoras e qualidade nos documentos do processo antitruste: ver "Evidência judicial" em `mitos-e-estudos.md`.

## Conteúdo e E-E-A-T
- Conteúdo para pessoas; deixar claro quem fez (autoria com link para a bio), como (inclusive uso de IA quando o leitor esperaria saber) e por quê. https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- E-E-A-T não é fator de ranking; "trust" é o mais importante; temas YMYL pesam mais. (mesma página)
- Não há contagem de palavras preferida. Mudar datas sem mudança real é sinal de alerta. (mesma página)
- Datas: visível e no dado estruturado devem bater; ISO 8601 com fuso. https://developers.google.com/search/docs/appearance/publication-dates
- Avaliações: desde 2026-07-24 a orientação proíbe avaliação falsa e avaliação incentivada sem aviso. https://developers.google.com/search/updates
- Ferramentas de SEO de terceiros não têm dados internos de ranking, e o Google não avalia nem aprova serviços (2026-06-05). https://developers.google.com/search/docs/fundamentals/third-party-seo

## Títulos, snippets, nome do site, favicon
- Sem limite fixo de tamanho; o título é cortado conforme o aparelho. Evitar vago, repetido, recheado, ou só o nome do site. Fontes do título exibido incluem `<title>`, H1, og:title, âncoras e WebSite. https://developers.google.com/search/docs/appearance/title-link
- Meta description: sem limite de tamanho; o snippet vem principalmente do conteúdo. Escrever única por página. https://developers.google.com/search/docs/appearance/snippet
- Links "Leia mais" no resultado, que levam a um trecho da página: o conteúdo precisa estar visível ao abrir (não em acordeão ou aba), e nenhum script pode controlar a rolagem nem apagar o `#` da URL na carga. https://developers.google.com/search/docs/appearance/snippet
- `max-image-preview:large` autoriza prévia grande. Para o Discover: imagem com 1200 px de largura ou mais. https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag · [2ª mão] https://developers.google.com/search/docs/appearance/google-discover
- Nome do site: `WebSite` com `name` e `url` na home da raiz do (sub)domínio; `alternateName` opcional; um nome por site; nomes genéricos tendem a não ser escolhidos. https://developers.google.com/search/docs/appearance/site-names e tópico de John Mueller/Danny Sullivan: https://support.google.com/webmasters/thread/227739087
- Favicon: quadrado, mínimo 8x8 e de preferência >48x48, URL estável, rastreável. Desde 2026-08-28 a página lista os formatos: BMP, GIF, ICO, PNG, JPEG, PPM, TIFF (conferido na página em 2026-12-24, atualizada em 2026-10-27; ela não exige múltiplo de 48). SVG e WebP não estão na lista: ofereça também PNG ou ICO. https://developers.google.com/search/docs/appearance/favicon-in-search
- Um botão de "fonte favorita" pode ser posto no site (chamava-se "preferred sources"; mudou em 2026-12-01). É visível: proponha. https://developers.google.com/search/updates

## Imagens (e associar foto a nome)
- `<img src>` (imagem em CSS não é indexada), alt descritivo, nome de arquivo descritivo, texto/legenda próximos, sitemap de imagens; responsivas com `src` de reserva. https://developers.google.com/search/docs/appearance/google-images
- Imagem preferida: `primaryImageOfPage`, `image` do `mainEntity`, ou `og:image` (reforçado em 2026-03-02). Evitar logo genérico, imagem cheia de texto, proporção extrema. (mesma página)
- Lazy loading só no que está fora da tela inicial; o carregamento não pode depender de rolagem ou clique. https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading
- `ProfilePage` (página "sobre mim" ou de autor): `mainEntity` Person com `name`; recomendados `image`, `sameAs`, `description`, `alternateName`; imagens em 16:9, 4:3 e 1:1 com 50 mil pixels ou mais. https://developers.google.com/search/docs/appearance/structured-data/profile-page
- Nada disso garante que a foto apareça numa busca por nome. Não há mecanismo documentado para forçar.

## Dados estruturados
- JSON-LD recomendado; só o que está visível; sem garantia de rich result; violação gera ação manual que tira o rich result, não muda o ranking web. https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- Galeria atual: Article, Breadcrumb, Carousel, Course, Forum, Education Q&A, Employer rating, Event, Image metadata, Job, Local business, Math solver, Movie, Organization, Product, Profile page, Q&A, Recipe, Review snippet, Software app, Speakable, Paywall, Vacation rental, Video. https://developers.google.com/search/docs/appearance/structured-data/search-gallery
- `Dataset` serve só ao Dataset Search, não à Busca (esclarecido em novembro de 2025). https://developers.google.com/search/docs/appearance/structured-data/dataset
- FAQ rich result deixou de aparecer em 2026-05-07 e a documentação saiu em 2026-06-15 (https://developers.google.com/search/updates). HowTo (2023) e sitelinks search box (2024) não estão na galeria.

| Tipo | Situação no Google | No lugar |
|---|---|---|
| FAQPage | sem resultado especial desde 2026-05-07 | perguntas visíveis no texto; `QAPage` só para perguntas de usuários |
| HowTo | sem resultado desde 2023-09-13 [2ª mão] | passos em lista numerada |
| SearchAction | caixa de busca retirada em 2024 | `WebSite` só com nome e URL |
| Course Info, Estimated Salary, Learning Video, Claim Review, Special Announcement, Vehicle Listing | fim anunciado em 2025-06-12 [2ª mão] https://developers.google.com/search/blog/2025/06/simplifying-search-results | tipos gerais (`JobPosting`, `VideoObject`, `Event`, `Product`) |
| Practice problem | documentação removida em 2026-01-06 | texto comum |

  Marcação antiga desses tipos não prejudica; só não espere resultado.
- Article: sem obrigatórios; `headline`, `image`, `datePublished`, `dateModified`, `author.name` só com o nome, `author.url`. https://developers.google.com/search/docs/appearance/structured-data/article
- Breadcrumb: 2+ itens; exibido no desktop. https://developers.google.com/search/docs/appearance/structured-data/breadcrumb
- SoftwareApplication exige `name`, `offers.price` e `aggregateRating` ou `review`. Sem avaliação real, não esperar o resultado e nunca inventar. https://developers.google.com/search/docs/appearance/structured-data/software-app
- Product exige `name` e um entre `review`, `aggregateRating` e `offers`. [2ª mão] https://developers.google.com/search/docs/appearance/structured-data/product-snippet
- Avaliação que a própria empresa publica sobre si em `Organization` ou `LocalBusiness` não dá estrelas. [2ª mão] https://developers.google.com/search/docs/appearance/structured-data/review-snippet

## Sitemap, canonical, hreflang
- `lastmod` usado só se for consistente e verificavelmente correto; `priority` e `changefreq` ignorados; 50 MB/50 mil URLs; envio é dica. https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
- Índice de sitemaps não pode apontar para outro índice (2026-11-27). https://developers.google.com/search/updates
- Canonical: redirect e `rel=canonical` são sinais fortes, sitemap é fraco; URL absoluta, autorreferente; não usar robots.txt nem noindex para canonicalizar; não deixar o JS trocar. https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- hreflang: cada versão lista a si e às outras, recíproco, `x-default` para o resto. Código de idioma com região no formato `pt-BR`, `en-GB`. https://developers.google.com/search/docs/specialty/international/localized-versions
- Googlebot não envia Accept-Language: usar URLs separadas por idioma, sem trocar conteúdo pelo cabeçalho. https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages
- URL: hífen separa palavras, sublinhado não (reforçado em 2026-10-23). https://developers.google.com/search/docs/crawling-indexing/url-structure

## JavaScript
- Google renderiza JS, mas SSR/pré-renderização é recomendado (há bots que não executam). SPA: erro precisa de status real ou `noindex`; `noindex` no HTML pode impedir a renderização; History API com `<a href>`. https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
- Rotas em fragmento (`#/pagina`) não são rastreadas como páginas. (mesma página)
- O renderizador começa sem cookies nem armazenamento local, e página que não responde 200 pode não ser renderizada. Não ponha `noindex` no HTML esperando que o JS o retire. [2ª mão, mesma página]

## Experiência da página
- Core Web Vitals são usados pelo ranking; não há "sinal único de page experience"; relevância vem primeiro. https://developers.google.com/search/docs/appearance/page-experience
- Bom: LCP <= 2,5 s, INP <= 200 ms, CLS <= 0,1, no percentil 75, celular e desktop separados. https://web.dev/articles/vitals
- Imagem LCP nunca lazy; `fetchpriority="high"` se ela for o LCP. https://web.dev/articles/optimize-lcp
- Pop-up ou tela que cobre o conteúdo atrapalha a leitura pelo Google e pode piorar o desempenho. Exceções: aviso exigido por lei, login de conteúdo privado, faixa pequena fácil de fechar. [2ª mão] https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials

## Links pagos, afiliados e de usuários
- `rel="sponsored"` em link pago ou de afiliado, `rel="ugc"` em comentário e fórum, `rel="nofollow"` quando não quer endossar. https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links
- Conteúdo de usuários de baixa qualidade indexado pode prejudicar o site: modere ou use `noindex`. https://developers.google.com/search/docs/crawling-indexing/control-what-you-share

## Spam (vale também para respostas de IA)
https://developers.google.com/search/docs/essentials/spam-policies, atualizada em 2026-11-23.
Cloaking, doorway, domínio expirado, conteúdo hackeado, texto/link oculto, keyword stuffing, link spam, tráfego automatizado, práticas maliciosas (inclui sequestro do botão voltar), funcionalidade enganosa, abuso de conteúdo em escala, scraping, abuso de reputação de site, redirect enganoso, afiliação rasa, spam de usuários. A página também trata de remoções legais e de dados pessoais, burla da política, golpe e fraude.
- **Não é spam:** acordeão, aba, carrossel, dica ao passar o mouse e texto só para leitor de tela.
- **Link pago é permitido** com `nofollow` ou `sponsored`.
- **Página por variação de consulta** (inclusive para as subperguntas que a IA gera) conta como conteúdo em escala. https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- **Tráfego automatizado** inclui consultas em massa ao Google; simular cliques entra na mesma ideia.
- Desde 2026-05-15 a política cobre tentativa de manipular respostas de IA generativa. Desde 2026-04-14 uma denúncia de spam pode levar a ação manual.

## O que mudou em 2026
Fonte: https://developers.google.com/search/updates (lida inteira para 2026).

| Data | Mudança | O que fazer |
|---|---|---|
| 03-02 | Imagem preferida: schema.org ou `og:image` | S3 e O26 |
| 04 | Sequestro do botão voltar entrou nas políticas de spam | P9 |
| 04-14 | Denúncia de spam pode virar ação manual | P4 a P9 |
| 05-07 | Fim do resultado de FAQ | P16 |
| 05-15 | Spam também vale para respostas de IA | P7 |
| 06-05 | Guia sobre serviços de SEO de terceiros | desconfiar de "aprovado pelo Google" |
| 06-15 | llms.txt não ajuda nem atrapalha | P23, S11 |
| 07-01 | Documentação de AMP simplificada | não criar AMP |
| 07-24 | Avaliação falsa ou incentivada sem aviso | P8 |
| 08-28 | Formatos de favicon listados; tratamento próprio no Espaço Econômico Europeu para abuso de reputação | O27 |
| 10-23 | Hífen, não sublinhado, em URL | S10 |
| 11-24 | Novas páginas sobre ranking, factualidade e atribuição | ler quando o assunto for esse |
| 11-27 | Índice de sitemap aninhado não funciona; 404 não vai para o robots.txt nem para a home | O6, P13 |
| 12-01 | Relatório de IA generativa do Search Console com cliques [2ª mão] | medir |
| 12-02 | A antiga página "AI features" passou a redirecionar para o guia de IA | usar https://developers.google.com/search/docs/fundamentals/ai-optimization-guide |

## O que pessoas do Google disseram
[Googler, via imprensa] Vale como contexto; a documentação manda. O número é o final do endereço da matéria no Search Engine Journal (searchenginejournal.com).
- John Mueller: llms.txt não ajuda um modelo a escolher entre sites (matéria 579304).
- Mueller e Martin Splitt: versão Markdown ou "só conteúdo" da página perde partes úteis (matéria 579496); Mueller chamou de ideia ruim criar páginas Markdown só para robôs.
- Mueller: em site pequeno, Core Web Vitals raramente são a prioridade. https://www.seroundtable.com/google-core-web-vitals-priority-34937.html
- Gary Illyes: compartilhamento em rede social e dado estruturado não são fatores de ranking (matéria 553657); o Google não segue llms.txt (matéria 575431).
- Atualização de núcleo iniciada em 2026-05-21 (matéria 575676). Queda nessa data não aponta defeito técnico por si só.
