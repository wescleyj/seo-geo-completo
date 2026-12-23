# Busca com IA. Consultado em 2026-12-23.

Resumo: sem ser encontrada pela busca, a página não é citada. Depois disso, o que mais conta é o texto responder à pergunta com as palavras dela. Marcação, FAQ e llms.txt não mostram efeito próprio nos estudos mais recentes.

## Google (AI Overviews, AI Mode) [Oficial]
https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (a antiga página "AI features" redireciona para cá desde 2026-12-02)
- Elegível = indexada, com snippet, e site incluído nos recursos generativos no Search Console.
- "GEO/AEO" é SEO comum. Não precisa de llms.txt, marcação especial, Markdown, chunking, reescrita para IA nem menções artificiais. O Google ignora llms.txt: não ajuda nem atrapalha.
- Criar uma página para cada variação de pergunta que a IA gera é conteúdo em escala, ou seja, spam.
- Fazer: conteúdo não genérico, de experiência própria; organizado; imagens/vídeo; rastreável; dados estruturados como parte do SEO normal.
- Controles: https://developers.google.com/search/docs/fundamentals/gen-ai-controls (controle no Search Console, `nosnippet`, `max-snippet`, `data-nosnippet`, `noindex`).
- `Google-Extended` trata de treino e grounding fora da Busca; não afeta inclusão nem ranking. https://developers.google.com/crawling/docs/google-extended
- Medição: relatório de desempenho de IA generativa no Search Console, com cliques e CTR desde 2026-12-01 [2ª mão]. Não mostra posição nem consulta.

## Bing/Copilot [Oficial]
Mesma base de rastreio e índice do Bing; ver `bing.md`. Cabeçalhos claros, fatos com evidência, tabelas/FAQ quando ajudam o leitor (blog AI Performance). A partir de 2027 a preferência de IA é `ai-training`/`ai-grounding`, não `noarchive`.

## ChatGPT, Claude, Perplexity e outros
- OpenAI [Oficial] https://developers.openai.com/api/docs/bots : `OAI-SearchBot` decide a presença na busca do ChatGPT (liberar; ~24 h para valer); `GPTBot` é treino; um não depende do outro. `ChatGPT-User` é visita pedida pelo usuário e pode não seguir robots.txt. `OAI-AdsBot` confere anúncios.
  - A ordem no ChatGPT usa vários fatores e nada garante lugar de destaque. Em alguns casos ele consulta outros provedores de busca. https://help.openai.com/en/articles/9237897
  - Página bloqueada ainda pode aparecer só com link e título; para sumir, `noindex`. Libere também os IPs publicados na CDN e na hospedagem. https://help.openai.com/en/articles/12627856
  - Não há fonte oficial de que o ChatGPT use só o índice do Bing. Não afirmar. Num estudo de 2026, a busca do ChatGPT raramente coincidiu com Google ou Bing (arXiv 2610.15033, abaixo).
- Anthropic [Oficial] https://support.claude.com/en/articles/8896518 : `ClaudeBot` treino, `Claude-SearchBot` busca, `Claude-User` a pedido. Aceita `Crawl-delay`.
- Perplexity [Oficial] https://docs.perplexity.ai/docs/resources/perplexity-crawlers : `PerplexityBot` monta a busca e não treina modelo (até 24 h para valer); `Perplexity-User` atende o usuário e em geral ignora robots.txt.
- Mistral, Meta, Amazon, Apple, DuckAssist, Kimi: ver a tabela em `buscadores.md`.
- A maioria dos bots de IA medidos não executa JavaScript (Googlebot e AppleBot executam). [Estudo Vercel/MERJ, 2024-12] https://vercel.com/blog/the-rise-of-the-ai-crawler
- Alguns assistentes nem leem o robots.txt ou usam agente genérico: conteúdo sensível precisa de senha, não de `Disallow`. [Estudo] https://arxiv.org/abs/2607.14447 [2ª mão]

## O que decide a citação: evidência

| Achado | Força | Fonte |
|---|---|---|
| Dentro do mesmo site, só ganham mais citações as páginas cujo título e parágrafos batem com a pergunta. FAQ, dado estruturado, caixa de resumo, caixa de autor e velocidade só parecem ajudar quando se comparam sites diferentes | Estudo observacional, 158 mil respostas, 468 mil citações, out/2026 | https://arxiv.org/abs/2610.15033 |
| Ter sido encontrada na busca explica 32% da diferença; as características da página, 2,8% | mesma | mesma |
| Alinhamento entre pergunta e conteúdo é o fator dominante | Estudo observacional, ~2 milhões de citações, 10 mil páginas | https://arxiv.org/abs/2609.35077 |
| Citar fontes, incluir falas e números aumentou a visibilidade em até ~40%, com modelo antigo e páginas já escolhidas | Experimento em bancada, 2023 | https://arxiv.org/abs/2311.09735 |
| A maioria dos métodos de "GEO" não funciona; subir na busca comum funciona mais; o ganho cai quando todos usam | Experimento, NeurIPS 2025 | https://arxiv.org/abs/2506.11097 |
| 1.885 páginas que ganharam schema não tiveram mais citações; nos AI Overviews caíram 4,6% | Comparação com grupo de controle | https://ahrefs.com/blog/schema-ai-citations/ |
| Preço que só existia no JSON-LD não foi lido por nenhum de cinco assistentes | Teste pequeno, out/2025 [2ª mão] | searchVIU |
| 38% das citações dos AI Overviews vêm do top 10 da busca; antes eram 76% | Medição | https://ahrefs.com/blog/ai-overview-citations-top-10/ |
| Metade ou mais das citações some no dia seguinte | Medição | https://ahrefs.com/blog/how-stable-are-ai-citations/ |
| Páginas citadas são 25,7% mais novas que as do resultado comum, com idade média de 1.064 dias | Medição | https://ahrefs.com/blog/do-ai-assistants-prefer-to-cite-fresh-content/ |

O estudo original de GEO e o C-SEO Bench discordam: cite os dois. Nenhum prova ganho estável no seu site.

### Peso relativo, segundo uma revisão de 54 estudos
[Correlação, nota de 0 a 10 dada pelo autor, Cyrus Shepard/Zyppy, 2026] https://signal.zyppy.com/p/ai-citation-ranking-factors
- 9 ou mais: URL acessível (9,5), posição na busca (9,4), posição nas subperguntas (9,3), permissão de trecho (9,2), resposta que bate com a pergunta (9,2), formato igual à intenção (9,0).
- 8 a 8,9: conjunto de páginas sobre o tema (8,9), resposta perto do topo (8,8), estrutura fácil de extrair (8,6), fatos específicos (8,3), frase explícita (8,1), cita fontes (8,0), trecho que se entende sozinho (8,0).
- 5 a 7,9: conteúdo visível (7,6), frescor (7,0), confiança na marca (6,8), tamanho (6,7), idioma (6,3), entidade consistente (5,8), dado estruturado (5,6), fonte conhecida (5,4), autoridade do domínio (5,0).
- Último: llms.txt (2,0).

## Como escrever para ser citado
Isto é escrever bem; vale para leitor, Bing e IA ao mesmo tempo.
1. Descubra as perguntas reais (Search Console, comentários, suporte) e use as palavras delas no título, no subtítulo e no começo do trecho.
2. Responda na primeira frase; explique depois.
3. Ponha número, unidade, data, versão e condição junto do fato. "11 ms para 4 ms em 40 milhões de linhas", não "muito mais rápido".
4. Diga o nome da coisa em vez de "isso" e "ele" quando o trecho puder ser lido sozinho.
5. Mostre de onde veio: medição própria com método, ou link para a fonte.
6. Tabela para comparar, lista para passos, parágrafo para o resto. Não parta o texto em blocos de tamanho fixo.
7. Dado importante no texto da página, não só em imagem, JSON-LD ou script.

## llms.txt
Sem efeito no Google [Oficial]. Ahrefs, 137 mil domínios, maio/2026: 97% dos arquivos sem nenhuma requisição [Correlação/medição] https://ahrefs.com/blog/llmstxt-study/ . Presente em 2,1% dos sites (Web Almanac 2025). Pode manter se for barato; não vender como otimização. O Lighthouse tem uma auditoria experimental que olha llms.txt para agentes de navegação; não é critério da Busca, e a ausência não conta contra.

## Acesso
Conferir se a CDN/WAF não bloqueia os bots que se quer (configuração e logs), além do robots.txt. Cloudflare: `cloudflare.md`.

## Medir sem se enganar
- Google: relatório de IA generativa no Search Console. Bing: AI Performance. Não some os dois.
- Impressões, CTR e posição do Search Console ficaram erradas entre 2025-05-13 e 2026-04-27; cliques não. Compare só cliques nesse período. [2ª mão] https://support.google.com/webmasters/answer/6211453
- Teste manual: mesmas perguntas, várias vezes, anotando ferramenta, data e URL citada. Uma resposta só não prova nada, porque as citações mudam de um dia para o outro.
- Visita vinda de IA aparece nos referenciadores (`chatgpt.com`, `perplexity.ai`, `copilot.microsoft.com`), mas muita chega sem referenciador: o número é um mínimo.
