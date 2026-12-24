# Bing e Copilot ([Oficial] salvo indicação). Consultado em 2026-12-23.

Diretrizes = https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a (página só renderiza com JavaScript; use navegador)

O que entra no Bing também abastece o Copilot, a maior parte dos links do DuckDuckGo e parte do Ecosia (`buscadores.md`).

## Ranking
Parâmetros, em ordem geral de importância: relevância; qualidade e credibilidade (autoridade inclui quem linka); engajamento do usuário; frescor; localização e idioma; tempo de carregamento. A ordem pode variar. https://support.microsoft.com/topic/how-bing-delivers-search-results-d18fc815-ac37-4723-bc67-9229ce3eb6a3

## Descoberta e indexação (diretrizes)
- Bing e Copilot dividem a mesma base de rastreio, índice e ranking.
- Sinais: IndexNow, sitemap XML, links internos em `<a href>`, **links externos de sites relevantes**.
- Sitemap: só URLs canônicas, sem removidas/redirecionadas, com `lastmod` verdadeiro; ETag ajuda.
- IndexNow ao adicionar, atualizar e **remover**, na hora da mudança; evite juntar tudo num lote atrasado.
- 301 para mudança permanente; 302 só por menos de 2 dias; redirect em vez de canonical em mudança de URL.
- Não esconder conteúdo crítico atrás de renderização no cliente; evitar excesso de requisições; não bloquear Bingbot.
- Removido: 404, IndexNow e, se preciso, ferramenta de remoção.
- Reduzir URLs duplicadas ou de pouco valor: desperdício de rastreio atrasa a indexação.
- URLs estáveis: trocar sem motivo perde sinais.

## Conteúdo (diretrizes, §11-19)
Atende a intenção, original, compreensível sem contexto externo; H1-H6 em ordem lógica e HTML semântico (§13); um assunto por URL (§17); informação principal cedo (§18); entidades nomeadas de forma consistente; fatos escritos por extenso e completos em si (§15); atualizar quando o fato mudar. Imagens com nome descritivo, alt, legenda. Dados estruturados fiéis ao visível.
- `<title>` e description ausentes, duplicados ou curtos demais podem prejudicar a indexação e o ranking.
- Página rala, cheia de anúncio ou feita só de links de afiliado perde elegibilidade.
- Conteúdo duplicado confunde os sinais sobre qual versão mostrar; peça canonical a quem republica. https://blogs.bing.com/webmaster/December-2025/Does-Duplicate-Content-Hurt-SEO-and-AI-Search-Visibility

## Controles que afetam Copilot (diretrizes, §10)
- `noindex`: fora da busca e das respostas de IA.
- `nosnippet`/`data-nosnippet` podem reduzir a qualidade da citação. O atributo `data-snippet` marca o texto que pode ser usado.
- `noarchive`: impede uso em respostas do Copilot. `nocache`: limita a URL, título e snippet. **Só até 2027-03-01**, ver abaixo.
- Abuso inclui cloaking, esquemas de link, duplicação, scraping, stuffing, conteúdo automático em escala, marcação enganosa, promoção social artificial e injeção de prompt.

### Preferências de treino e de respostas (novo)
https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/

| Quero | Onde | Como |
|---|---|---|
| Sair só do treino, site inteiro | robots.txt | `User-agent: __usage_ai-training` e `Disallow: /` |
| Sair só do treino, uma página | HTML ou cabeçalho | `<meta name="Bingbot" content="ai-training:disallow">` ou `X-Robots-Tag: Bingbot: ai-training:disallow` |
| Limitar respostas de IA | HTML ou cabeçalho | `ai-grounding:disallow` ou, mais restrito, `ai-grounding:disallowextended` |

- Sem nada escrito, vale permitir. Não muda o ranking no Bing; limitar respostas reduz a presença no Copilot.
- Datas: valem a partir de 2027-02-01. Depois de **2027-03-01**, `noarchive` e `nocache` deixam de contar como preferência de IA. Quem os usa pode escolher uma preferência provisória no Bing Webmaster Tools desde 2026-12-15; ela expira em 2027-09-30.
- Quem usa `noarchive` para barrar IA precisa migrar antes de março de 2027. Quem quer aparecer no Copilot tira `noarchive` já.

## Sitemap (blog do Bing, 2025-07)
https://blogs.bing.com/webmaster/2025/7/Keeping-Content-Discoverable-with-Sitemaps-in-AI-Powered-Search/
- `lastmod` em ISO 8601 com data e hora, da mudança real, não da geração do sitemap. `changefreq` e `priority` ignorados. Enviar no robots.txt e no Bing Webmaster Tools.

## IndexNow
https://www.indexnow.org/documentation e /faq
- Arquivo `{chave}.txt` na raiz (8 a 128 caracteres); POST até 10.000 URLs; 200 = recebido, 202 = chave em validação.
- Não garante indexação nem nova visita. Enviar só mudanças reais (incluindo URLs que viraram 404/410); esperar 5 a 10 min antes de repetir.
- Participantes listados (https://www.indexnow.org/searchengines.json, conferido em 2026-12-24): Amazonbot, Bing, Internet Archive, Naver, Seznam, Yandex, Yep. O Google não é citado.
- **Crawler Hints da Cloudflare não substitui um IndexNow próprio:** só avisa quando o cache responde MISS com 200, e HTML não entra no cache por padrão (aparece `DYNAMIC`). Também não avisa página removida ou movida. Detalhe em `cloudflare.md`; script em `scripts/indexnow.py`.

## Três bloqueios comuns, segundo a Microsoft
robots.txt, CDN ou firewall, e `noindex` no lugar errado. Krishna Madhavan, 2026-12-09, em https://about.ads.microsoft.com (artigo "GEO in 2026: what's changed, what still works"). O mesmo texto pede: condição ao lado de cada afirmação, informação principal em HTML, e páginas que respondam também às perguntas vizinhas.

## Como indexar um site novo
1. Bing Webmaster Tools (pode importar do Search Console). https://blogs.bing.com/webmaster/2025/6/Start-Using-Bing-Webmaster-Tools-to-Improve-Your-Site-Visibility/
2. Sitemap, URL Inspection, URL Submission, IndexNow.
3. Links externos apontando para as páginas (diretrizes, §2).
4. "Discovered but not crawled" persistente: abrir ticket de suporte. No Microsoft Q&A, um moderador respondeu que a indexação costuma levar de horas a alguns dias, mais em sites novos ou grandes. https://learn.microsoft.com/en-us/answers/questions/5942143/how-long-does-it-take-for-new-service-pages-to-be . Há relatos de meses sem solução; a causa não é publicada.

### Google indexa e Bing não: o que conferir, nesta ordem
1. Inspeção de URL no Bing Webmaster Tools: rastreada, bloqueada ou só descoberta?
2. Eventos de segurança da CDN filtrando `bingbot` (O9).
3. HTML sem JavaScript: texto e links estão lá? (O1, O2)
4. Canonical, `noindex`, sitemap e hreflang se contradizem? (P14)
5. URL inexistente responde 200? (P13) O Bing gasta rastreio com lixo.
6. IndexNow está chegando para HTML, ou só o Crawler Hints está ligado? (O7)
7. Há link interno e externo para a página?

## Medir
AI Performance no Bing Webmaster Tools: citações, páginas citadas, consultas de grounding. Contagem não indica posição. https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/
Desde junho de 2026 o relatório também mostra intenções, temas, parcela de citações e comparação entre períodos.
