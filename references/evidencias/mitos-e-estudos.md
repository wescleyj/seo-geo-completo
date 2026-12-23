# Mitos, estudos, testes e correlações. Consultado em 2026-12-23.

Use este arquivo quando alguém trouxer uma dica pronta. Procure aqui; se não achar, vá em [Como checar uma dica nova](#como-checar-uma-dica-nova).
[2ª mão] = lido em fonte secundária que cita a página; reabra antes de tratar como certo.

## O Google nega ou ignora [Oficial]
Fonte: https://developers.google.com/search/docs/fundamentals/seo-starter-guide
- Meta keywords (o Google não usa; sobre o Bing, não há confirmação aqui).
- Palavra-chave no domínio/URL como alavanca; TLD (salvo país).
- Tamanho mínimo ou máximo de texto.
- Número e ordem de cabeçalhos.
- "Penalidade" por duplicado interno (é ineficiência; copiar terceiros é outra coisa).
- Subdomínio x subpasta; PageRank como fator principal; E-E-A-T como fator direto.
- `priority`/`changefreq` (ignorados por Google e Bing).
- llms.txt, chunking, marcação especial para IA.
- Dado estruturado e compartilhamento em rede social como fator de ranking (Gary Illyes, via imprensa; ver `google.md`).

## Números que circulam
Repetição não é prova: o "title de 50 a 60" aparece na maioria dos guias públicos, e o Google diz que não há limite.

| Afirmação | O que se sabe |
|---|---|
| Title de 50-60 caracteres | Sem limite oficial. É o que costuma caber na tela [Julgamento]. Serve como sugestão (S1) |
| Description de 150-160 | Idem (S2). A mediana da web é 274 caracteres |
| Resposta em 40-60 palavras | Sem fonte. "Responda logo" tem base (Bing, O19); o número não |
| Trechos de 134-167 palavras; 62% entre 100 e 300 | Sem método publicado que se tenha achado |
| Seções de 120-180 palavras | SE Ranking, 216 mil páginas: 4,6 citações contra 2,7 em seções com menos de 50 palavras. Correlação, sem separar por domínio [2ª mão] https://seranking.com/blog/how-to-optimize-for-chatgpt/ |
| "Mais de 3 meses, para de ser citado" | Mesmo estudo: 6,0 contra 3,6 citações. É correlação, não um corte. A idade média do que é citado passa de mil dias (Ahrefs) |
| Schema dá 3,2x mais citações; FAQ, +44% | Sem fonte verificável. No estudo da SE Ranking, páginas com FAQ schema tiveram **menos** citações (3,6 contra 4,2). Ahrefs, com grupo de controle: nenhum ganho |
| Só 11% de domínios em comum entre ChatGPT e Perplexity | Sem fonte verificável |
| ChatGPT usa o índice do Bing | A OpenAI não afirma isso |
| TTFB abaixo de 200 ms para robôs de IA | Sem fonte. "Bom" para o usuário é até 0,8 s https://web.dev/articles/ttfb |
| Mínimo de 1.500 ou 2.000 palavras | O Google nega contagem ideal |
| Densidade de palavra-chave; palavras "LSI" | Sem base; repetição é spam (P4) |
| Nota de leitura Flesch como fator | Sem fonte |
| Fato, fonte e fala dão 30-40% mais visibilidade | Bancada de 2023, com modelo antigo e páginas já escolhidas; o C-SEO Bench não repetiu o ganho (`ia-geo.md`) |
| Similaridade acima de 0,88 dá 7,3x; 15 entidades; 96% com E-E-A-T | Sem método publicado que se tenha achado |
| Página de comparação é citada 10 a 20x mais | Sem fonte verificável |
| Texto anônimo é "penalizado" pela IA | Sem fonte. Autor com nome é boa prática (O21) |
| Gartner: buscas tradicionais cairão 25% | Previsão de 2024, não medição |
| Domínio .com ou .edu ajuda; .dev ou .ai atrapalha | O Google nega (2015) |

Também sem base: "um único H1" como fator (S6 é só costume).

## Evidência judicial
Documentos do Departamento de Justiça dos EUA no processo sobre buscas: anotações de entrevistas com engenheiros do Google. [Judicial] Mostram que os sinais existem, não o peso atual nem que dá para forçá-los.
- Relevância usa sinais chamados "ABC": âncoras (links), corpo do texto e cliques. https://www.justice.gov/atr/media/1398871/dl
- Há uma medida de qualidade do site (Q*). Navboost guarda cliques por documento e consulta, por local e aparelho, dos últimos 13 meses. PageRank continua sendo usado. https://www.justice.gov/atr/media/1398866/dl
- O que fazer: título e trecho que cumprem o que prometem, e página que resolve a busca. Simular clique é spam (P8).
- O vazamento da API de 2024 lista atributos, sem dizer se são usados nem como. Não cite como prova. https://ipullrank.com/google-algo-leak

## Testes A/B e casos de empresas [Caso] (não são garantia)
- Pinterest, testes A/B por página: mudança de descrição levou a ~30% mais tráfego no ano; um teste de renderização via JavaScript derrubou tráfego; contagem no título não teve efeito. https://medium.com/@Pinterest_Engineering/demystifying-seo-with-experiments-a183b325cf4c
- SearchPilot (empresa de testes; textos em searchpilot.com):
  - títulos: a maior parte dos testes não ajudou, e só 6% deram ganho claro ("a year of SEO testing");
  - localidade no começo do título: +8,5%; mudar maiúsculas: metade dos testes positivos, nenhum negativo;
  - tirar os links de trilha (breadcrumb): -5,5%; mais links internos: +11%;
  - mostrar no celular o conteúdo que estava escondido: +7,5%;
  - apagar as descriptions: +4,2%, com confiança baixa (80%).
- Etsy: títulos mais curtos e descriptions mais longas e descritivas foram melhor.
- **Leitura:** títulos e descriptions mudam o resultado para os dois lados. Em página que já recebe visita, teste (S24); em página nova ou com title genérico, só escreva bem.
- Google cita: Rotten Tomatoes, CTR 25% maior com dados estruturados; Nestlé, 82% em rich results. https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
- Google cita, para `max-image-preview:large` no Discover: um site com CTR 79% maior e outro com 30%. Relato dos próprios sites. [2ª mão] https://developers.google.com/search/case-studies/large-images-case-study
- web.dev: Vodafone, LCP 31% melhor e 8% mais vendas (negócio, não ranking). https://web.dev/case-studies/vitals-business-impact

## Correlações [Correlação]
- Ahrefs, 75 mil marcas (filtro DR>40): menções no YouTube (~0,74) e na web (~0,66-0,71) correlacionam mais com visibilidade em IA que DR (~0,27-0,33). O autor avisa: não é causa. https://ahrefs.com/blog/ai-brand-visibility-correlations/
- Seer Interactive, 2026: atualizar página antiga rendeu mais citações que publicar nova.
- Visita vinda de IA ainda é pequena: 1,08% do tráfego em 10 setores (Conductor, 2025) [2ª mão].
- Estudos sobre citação por IA: tabela em `ia-geo.md`.

## Como checar uma dica nova
1. **Quem diz?** Buscador, fornecedor do robô ou protocolo: pode virar O ou P. Qualquer outro: no máximo S.
2. **Tem link para o original?** Abra. Número sem link vale como "sem fonte".
3. **Qual é a data?** FAQ, HowTo, FID, SearchAction e AMP estão em muita dica velha.
4. **Mediu ou só observou?** "Páginas citadas têm X" não diz que pôr X gera citação.
5. **De quem é o interesse?** Quem vende ferramenta de GEO mostra que GEO funciona.
6. **O que o próprio conselho manda fazer é honesto?** Texto escondido, avaliação falsa e página em massa ficam em P, funcionem ou não.
7. Na dúvida, diga "não achei fonte" e trate como sugestão.

## Método para testar no próprio site [Julgamento]
Mudar uma coisa, anotar a data, comparar no Search Console/Bing por algumas semanas. Sites pequenos não têm volume para teste A/B confiável. Compare com páginas parecidas que não mudaram, e use cliques: impressões e posição do Search Console tiveram erro entre 2025-05-13 e 2026-04-27 [2ª mão].
