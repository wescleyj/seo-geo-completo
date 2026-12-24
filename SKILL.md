---
name: seo-geo-completo
description: "Use quando o pedido envolver SEO, GEO, indexação ou posição no Google, Bing, Copilot, DuckDuckGo, Brave ou busca com IA (AI Overviews, AI Mode, ChatGPT, Claude, Perplexity), ou quando for criar, publicar, migrar ou auditar site, landing page, blog ou portfólio, mesmo sem a palavra SEO: meta tags, title, description, Open Graph, dados estruturados, schema markup, JSON-LD, sitemap, robots.txt, noindex, canonical, hreflang, IndexNow, llms.txt, Core Web Vitals, robôs de IA, página que não indexa, queda de tráfego orgânico. Também para conferir se uma dica de SEO ou GEO tem fonte. Also use for SEO audits and search visibility requests in English."
---

# SEO e busca com IA: obrigatório, proibido e sugestões

Revisado em 2026-12-23. Regras de busca mudam: antes de afirmar algo ligado a data, reabra a fonte. Cumprir tudo não garante indexação, posição nem citação.

| Bloco | O que é | O que fazer |
|---|---|---|
| **O** obrigatório | confirmado por buscador, fornecedor do robô ou protocolo | o site tem que ter, sempre que a condição se aplicar |
| **P** proibido | confirmado que prejudica, engana ou não funciona | não pode existir, sem exceção por prazo ou pedido |
| **S** sugestão | comunidade, estudos, testes, sites grandes; critério de desempate | o visitante não percebe: aplique. Percebe: proponha |

O e P vencem S. `[Bing]` marca o que está nas diretrizes do Bing: https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a

## 1. Obrigatório

### Rastrear e indexar
- **O1** Link é `<a href>` com texto que faz sentido sozinho ("Leia mais" não serve). Toda página importante recebe link interno. https://developers.google.com/search/docs/crawling-indexing/links-crawlable
- **O2** Texto principal, links, title, canonical e JSON-LD já vêm no HTML que o servidor entrega (SSR, SSG ou pré-renderização valem): o Bing pede, e a maioria dos robôs de IA medidos não executa JavaScript. [Bing] · https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
- **O3** 200 para o que vale, 404/410 para o que não existe, 301/308 direto ao destino quando muda de endereço. 302 só em desvio temporário (no Bing, menos de 2 dias). https://developers.google.com/crawling/docs/troubleshooting/http-status-codes
- **O4** robots.txt controla rastreamento, não indexação. Texto puro, até 500 KiB, com a linha `Sitemap:`. Cada robô segue um grupo só: o que cita seu nome ou, na falta dele, o `*`. https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec
- **O5** Para tirar do índice: `noindex` em página rastreável, ou senha. https://developers.google.com/search/docs/crawling-indexing/robots/intro
- **O6** Sitemap só com URLs canônicas que respondem 200, `lastmod` da mudança real, até 50 mil URLs ou 50 MB, enviado ao Search Console e ao Bing Webmaster Tools. https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
- **O7** IndexNow a cada publicação, para o Bing e os outros participantes (o Google não é um deles), só com o que foi criado, alterado, redirecionado ou removido (`scripts/indexnow.py`). O Crawler Hints da Cloudflare não cobre HTML na configuração padrão. https://www.indexnow.org/faq
- **O8** O Googlebot lê os primeiros 2 MB de cada arquivo: title, canonical, JSON-LD e texto vêm cedo. https://developers.google.com/search/docs/crawling-indexing/googlebot
- **O9** CDN, firewall e hospedagem deixam passar os robôs desejados. Confira nos eventos de segurança e nos logs, não só no robots.txt. `references/evidencias/cloudflare.md`
- **O10** Um canonical absoluto por página, apontando para ela mesma, no `<head>` do HTML inicial, igual ao que dizem sitemap, links internos e hreflang. https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- **O11** [Bing] Um assunto por URL; duplicadas unidas por 301 ou canonical; URLs de pouco valor fora do rastreamento.
- **O12** Cada idioma tem URL, `lang` e canonical próprios, e hreflang recíproco com a própria página e `x-default`. Sem trocar conteúdo nem redirecionar por IP ou Accept-Language. https://developers.google.com/search/docs/specialty/international/localized-versions
- **O13** Paginação e "carregar mais": uma URL por página, com `<a href>` e canonical próprio. https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading
- **O14** No celular, o mesmo conteúdo, links e dados estruturados do computador, com `viewport`: o Google indexa a versão móvel. https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing
- **O15** HTTPS e um só endereço (com ou sem www); os outros fazem 301. https://developers.google.com/search/blog/2014/08/https-as-ranking-signal
- **O16** LCP até 2,5 s, INP até 200 ms, CLS até 0,1, no percentil 75, celular e computador separados. https://web.dev/articles/vitals
- **O17** Search Console e Bing Webmaster Tools verificados, com o site **incluído** em "Search generative AI". https://developers.google.com/search/docs/fundamentals/gen-ai-controls

### Conteúdo
- **O18** Original, para pessoas, com experiência própria; claro sobre quem fez, como e por quê. https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- **O19** [Bing] O principal aparece cedo. Cada fato está escrito, com sua condição, e se entende fora do contexto.
- **O20** [Bing] Um título principal claro, subtítulos em ordem lógica e HTML semântico. No Google a ordem não é fator.
- **O21** Autor com nome e link para a página que o apresenta. https://developers.google.com/search/docs/appearance/structured-data/article
- **O22** Data visível igual à do dado estruturado, em ISO 8601. https://developers.google.com/search/docs/appearance/publication-dates
- **O23** [Bing] Texto corrigido quando o fato muda; nome de pessoa, marca e produto igual em todo lugar.

### Aparência no resultado
- **O24** `<title>` descritivo, conciso e único em toda página. Não há limite oficial de tamanho. https://developers.google.com/search/docs/appearance/title-link
- **O25** Description única que resuma a página. Ausente, repetida ou curta demais pode atrapalhar [Bing]. https://developers.google.com/search/docs/appearance/snippet
- **O26** Imagem em `<img src>`, com `alt`, nome de arquivo descritivo e texto relacionado perto. https://developers.google.com/search/docs/appearance/google-images
- **O27** Na home, nome do site (`WebSite` com `name` e `url`) e favicon quadrado, de preferência maior que 48x48, em PNG ou ICO (SVG não está na lista de formatos do Google). https://developers.google.com/search/docs/appearance/site-names · https://developers.google.com/search/docs/appearance/favicon-in-search
- **O28** JSON-LD válido, do tipo certo, só com o que está visível. https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- **O29** `SoftwareApplication` e `Product` com preço e avaliação reais. Sem avaliação real, sem estrelas. https://developers.google.com/search/docs/appearance/structured-data/software-app
- **O30** Link pago ou de afiliado com `rel="sponsored"`; link posto por usuário com `rel="ugc"`. https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links
- **O31** Conteúdo de usuários moderado; o fraco fica com `noindex`. https://developers.google.com/search/docs/crawling-indexing/control-what-you-share

### Busca com IA
- **O32** Google (AI Overviews, AI Mode): vale o SEO normal. Página indexada, com snippet permitido e site incluído (O17). https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- **O33** Bing e Copilot usam a mesma base de rastreio, índice e ranking. Para limitar treino ou respostas: `ai-training` e `ai-grounding`. [Bing] · https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/
- **O34** Robôs de busca com IA liberados: `OAI-SearchBot` (ChatGPT), `Claude-SearchBot`, `PerplexityBot`, `DuckAssistBot`, `Applebot`. https://developers.openai.com/api/docs/bots · `references/evidencias/buscadores.md`
- **O35** Treino é outra decisão, do dono do site: `GPTBot`, `ClaudeBot`, `Google-Extended`, `Applebot-Extended`, `CCBot`. Bloquear treino não tira da busca. https://developers.google.com/crawling/docs/google-extended

## 2. Proibido

Vale para o site e para tudo que você escrever ou recomendar. Revise a entrega contra esta lista.

### No que você afirma
- **P1** NUNCA prometa indexação, posição, citação por IA, resultado especial ou foto em busca por nome, nem com prazo. https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- **P2** NUNCA invente percentual, limite de caracteres, peso de ranking, avaliação, preço ou fonte.
- **P3** NUNCA apresente sugestão como regra, nem correlação ou caso de empresa como causa.

### Spam e manipulação (vale também para respostas de IA)
Fonte: https://developers.google.com/search/docs/essentials/spam-policies · [Bing]
- **P4** Cloaking, texto ou link oculto, repetição de palavra-chave. (Acordeão, aba e texto para leitor de tela não são spam.)
- **P5** Compra ou troca de links; link pago sem `sponsored`.
- **P6** Páginas em massa sem valor próprio, uma página por variação da pergunta, doorway, cópia de terceiros, afiliação rasa, domínio expirado reaproveitado, seção alugada para usar a reputação do site.
- **P7** Instrução escondida para IA, menção falsa ou qualquer tentativa de manipular respostas de IA.
- **P8** Avaliação inventada, comprada ou incentivada sem aviso; clique, busca ou tráfego simulado.
- **P9** Sequestro do botão voltar, redirecionamento enganoso, botão falso.
- **P10** Dado estruturado sobre algo que não está na página. https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- **P11** Data nova sem mudança real, na tela, no `dateModified` ou no `lastmod` (hora do build é data falsa). https://developers.google.com/search/docs/appearance/publication-dates
- **P12** IndexNow do que não mudou. https://www.indexnow.org/faq

### Falhas técnicas
- **P13** Página inexistente que responde 200 ou vai para a home (soft 404). https://developers.google.com/crawling/docs/troubleshooting/http-status-codes
- **P14** Sinais contraditórios: no sitemap, URL com `noindex`, bloqueada, redirecionada ou com canonical para outra; tradução com canonical para o original; `noindex` em página bloqueada no robots.txt. https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- **P15** robots.txt que bloqueia CSS, JS ou página importante, cria grupo por robô sem repetir os `Disallow`, usa nome inexistente (`GoogleExtended`) ou responde 5xx. https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec
- **P16** Prometer resultado que acabou: FAQ (2026), HowTo (2023), caixa de busca por `SearchAction` (2024). https://developers.google.com/search/updates
- **P17** `<img>`, `<div>` ou `<iframe>` no `<head>`: encerra o head, e canonical e hreflang seguintes são ignorados. https://developers.google.com/search/docs/crawling-indexing/valid-page-metadata
- **P18** `loading="lazy"` na imagem do topo; imagem sem dimensões. https://web.dev/articles/optimize-lcp
- **P19** Pop-up que cobre o conteúdo na chegada. https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials
- **P20** Conteúdo só em rota `#/` ou que só carrega com clique ou rolagem; script que apaga o `#trecho` da URL ou força a rolagem ao abrir. https://developers.google.com/search/docs/appearance/snippet
- **P21** `noarchive`, `nocache`, `nosnippet` ou `max-snippet:0` sem o dono querer: tiram trechos e respostas de IA. No Bing, `noarchive` e `nocache` deixam de valer para IA depois de 2027-03-01 (O33). [Bing]

### Conselho que não se dá
Fonte: https://developers.google.com/search/docs/fundamentals/seo-starter-guide · https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- **P22** Meta keywords, meta de contagem de palavras, densidade, ordem de cabeçalhos, extensão de domínio ou E-E-A-T como fator direto; "penalidade" por duplicado interno.
- **P23** llms.txt, chunking, versão Markdown ou marcação especial como otimização para o Google.
- **P24** `priority` e `changefreq` para ganhar rastreio. https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
- **P25** Indexing API em site comum: só serve para vagas e transmissões ao vivo.

## 3. Sugestões

Para cada item, uma pergunta: **quem abre a página percebe diferença na tela, no texto ou no comportamento?**
- **Não:** aplique agora, sem perguntar, e registre. Só fica de fora se contrariar O ou P, se o site não tiver onde usar, ou se faltar um dado que só o dono tem. Nesse caso, peça o dado.
- **Sim:** entregue o trecho pronto e espere o sim do dono. Se o pedido já é escrever a página, S13 a S18 fazem parte do texto: aplique.

| | Não aparece: aplique | Origem |
|---|---|---|
| S1 | Title com cerca de 50 a 60 caracteres: assunto primeiro, marca no fim | mercado; testes divergem |
| S2 | Description com 150 a 160 (ou o padrão que o projeto já usa) | mercado |
| S3 | Open Graph e Twitter Card completos; `og:image` 1200x630 com `alt` | mercado; sinal de imagem preferida no Google |
| S4 | `max-image-preview:large` na meta robots | documentado pelo Google |
| S5 | JSON-LD extra do que já está visível: `BreadcrumbList`, `Organization`, `Person`, `ProfilePage`, ligados por `@id`, com `sameAs` e `alternateName` | tipos oficiais, uso opcional |
| S6 | Um `<h1>` por página; título de artigo até uns 70 caracteres | mercado |
| S7 | RSS ou Atom anunciado no `<head>` | dev.to, TabNews, Cloudflare Docs |
| S8 | Imagem do topo com `fetchpriority="high"`, fonte com `preload`, AVIF ou WebP, compressão, cache longo em arquivo com hash, TTFB até 0,8 s | web.dev, mercado |
| S9 | `ETag` ou `Last-Modified` com resposta 304; sitemap de imagens | Bing cita ETag; Google aceita sitemap de imagens |
| S10 | URL nova curta, minúscula, com hífen, sem data. Não mude a que já existe | Google recomenda hífen; resto é mercado |
| S11 | llms.txt e versão Markdown, se o build gerar sozinho. Se o dono pedir, entregue o arquivo e diga que o Google o ignora | inofensivo, sem efeito comprovado |
| S12 | `apple-touch-icon` PNG 180x180 e manifest | mercado |

| | Aparece: proponha com o trecho pronto | Origem |
|---|---|---|
| S13 | Mais links internos: relacionados, trilha, até 3 cliques da home | testes A/B da SearchPilot |
| S14 | Cada seção começa pela resposta e se entende sozinha | Bing pede (O19); Google não exige |
| S15 | Título e primeiros parágrafos com as palavras da pergunta do leitor | estudos de 2026, em `mitos-e-estudos.md` |
| S16 | Citar fontes, dados e especialistas | estudo https://arxiv.org/abs/2311.09735; contraponto https://arxiv.org/abs/2506.11097 |
| S17 | Tabela HTML para comparar; perguntas frequentes visíveis quando a dúvida é real | mercado |
| S18 | Bloco de autor e "Atualizado em" visíveis, com data verdadeira | mercado |
| S19 | Revisar o que já recebe visita antes de criar outro | mercado; Seer, correlação |
| S20 | Página 404 com busca e links úteis | mercado |
| S21 | Botão de fonte favorita do Google | recurso oficial, opcional |

| | Depende do dono: liste como tarefa | Origem |
|---|---|---|
| S22 | Menções em YouTube e na web | correlação, não causa: https://ahrefs.com/blog/ai-brand-visibility-correlations/ |
| S23 | Perfis com o mesmo nome e link de volta, GitHub, comunidades, republicação com canonical | mercado |
| S24 | Trocar title ou description de página que já recebe visita só como teste, uma mudança por vez, medindo | Pinterest, SearchPilot |

## Frases que você vai ouvir

| Frase | Resposta |
|---|---|
| "O limite do Googlebot é 15 MB, não 2 MB" | 15 MB é o padrão geral dos rastreadores do Google. O Googlebot na Busca lê os primeiros 2 MB (O8) |
| "IA só cita conteúdo de menos de 3 meses" | Sem fonte. As páginas citadas são mais novas na média, mas a média passa de mil dias |
| "Schema dá 3,2x mais citações" | Sem fonte. Em 1.885 páginas que ganharam schema, a Ahrefs não viu aumento |
| "O ChatGPT usa o índice do Bing" | A OpenAI não diz isso: tem robô próprio e às vezes usa outros provedores |
| "Seção precisa de 120 a 180 palavras" | Vem de uma correlação. O Google diz que não é preciso dividir o texto |
| "Vamos simular cliques, o Google usa" | Os autos do processo antitruste mostram uso de cliques reais; simular é spam (P8) |
| "O site grande X faz assim" | Não prova: o sitemap do Node.js põe a hora atual em todo `lastmod`, o que Google e Bing pedem para não fazer |
| "É só hoje, a agência pediu" | P não tem exceção. Entregue a versão honesta, pronta para usar |

## Criar, auditar e entregar

**Site ou página nova:** aplique O, P e as sugestões invisíveis já na primeira versão, e rode o script no resultado do build antes de entregar.

**Site que já existe:**
1. Rode `python3 scripts/auditar.py https://site`, porque vale o que está no ar. Sem acesso, `python3 scripts/auditar.py --pasta dist --base https://site`. Ele aponta código, página e evidência.
2. Confira o que ele não vê (CDN, logs, texto) com `references/evidencias/checklist.md`. Antes de supor por que algo não indexa, veja a inspeção de URL do Search Console e do Bing Webmaster Tools.
3. Corrija O e P. Depois passe por S1 a S24, um a um, com a pergunta do bloco 3.
4. Rode o script de novo.
5. Entregue nesta ordem:
   - **Problemas**: código, arquivo, evidência, correção
   - **Sugestões aplicadas**: código e onde
   - **Sugestões propostas**: código e trecho pronto. As que não se aplicam vão numa linha, com o motivo
   - **O que não dá para saber daqui** e onde conferir

Todo código de S1 a S24 aparece em uma das listas.

## Referências

| Preciso de | Arquivo em `references/evidencias/` |
|---|---|
| Detalhe e URL de cada regra do Google, mudanças de 2026, o que os Googlers disseram | `google.md` |
| Bing, Copilot, IndexNow, preferências de IA | `bing.md` |
| O que decide a citação em ChatGPT, Claude, Perplexity, AI Overviews | `ia-geo.md` |
| Quem usa o índice de quem (DuckDuckGo, Brave, Apple, Yandex, Ecosia), robôs, modelos de robots.txt | `buscadores.md` |
| Crawler Hints, Bot Fight Mode, políticas de IA, robots.txt gerenciado | `cloudflare.md` |
| Conferir uma dica pronta: mitos, origem dos números que circulam, estudos, testes A/B, documentos judiciais | `mitos-e-estudos.md` |
| O que sites grandes fazem no código e números do Web Almanac | `praticas-de-mercado.md` |
| Lista de auditoria | `checklist.md` |
| Código: JSON-LD, Next.js 16, Nginx, Caddy, IndexNow | `implementacao.md` |

`references/sugestoes/`: modo de trabalho do consultor, checklist longa, GEO, Next.js e modelos de schema. São sugestões; em conflito, vale esta página.
