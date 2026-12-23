# Buscadores, navegadores e robôs. Consultado em 2026-12-23.

[Oficial] salvo indicação. [2ª mão] = lido em fonte secundária que cita a página; reabra antes de tratar como certo.

## Quem usa o índice de quem

| Onde a pessoa busca | De onde vêm os resultados | Como entrar | Sair ou pedir de novo |
|---|---|---|---|
| Google, AI Overviews, AI Mode | índice próprio | O1 a O17 | Search Console |
| Bing, Copilot, Edge | índice próprio, o mesmo para os dois | O1 a O17, IndexNow | Bing Webmaster Tools |
| DuckDuckGo | links e imagens vêm em grande parte do Bing; respostas instantâneas de fontes próprias e parceiros | esteja no Bing | remoção é pedida ao Bing |
| Brave | índice próprio | não bloqueie o Googlebot; robô sem nome próprio | https://search.brave.com/submit-url |
| Ecosia | Bing, Google e EUSP (índice europeu, com a Qwant) | esteja no Bing e no Google | nos dois |
| Siri, Spotlight, sugestões do Safari | Applebot | não bloqueie Applebot nem Googlebot | `noindex` |
| Yandex | índice próprio | Yandex Webmaster, IndexNow | Yandex Webmaster |
| ChatGPT | robô próprio (`OAI-SearchBot`) e, às vezes, outros provedores | libere o robô e os IPs | `noindex` |
| Claude | `Claude-SearchBot` e visitas a pedido | libere o robô | robots.txt |
| Perplexity | `PerplexityBot` | libere o robô | robots.txt |

Fontes: https://duckduckgo.com/duckduckgo-help-pages/results/sources · https://search.brave.com/help/brave-search-crawler · https://support.ecosia.org/article/579-search-results-providers · https://support.apple.com/en-us/119829 · https://yandex.com/support/webmaster/ · https://help.openai.com/en/articles/9237897

**Conclusão prática:** Google e Bing em ordem cobrem quase tudo. Brave e Apple seguem o que você permite ao Googlebot. O que muda por motor está abaixo.

**Navegador não tem índice próprio.** O que conta é o buscador que ele usa: Chrome, Safari e Firefox vêm com Google; Edge, com Bing; o navegador DuckDuckGo, com o DuckDuckGo; o Brave, com o Brave Search em parte dos países. A pessoa pode trocar. [conhecimento geral, não conferido nesta revisão]

No Brasil, em setembro de 2026: Google 88,4%, Bing 9,6% (19,9% no computador, 0,25% no celular). [StatCounter, 2ª mão]

## DuckDuckGo
- `DuckDuckBot` alimenta algumas respostas instantâneas. `DuckAssistBot` lê a página na hora para respostas de IA, cita a fonte e não treina modelo. Bloquear leva 72 h para valer e não muda a posição nos links. https://duckduckgo.com/duckduckgo-help-pages/results/duckassistbot
- Remoção de link comum: peça ao Bing. https://duckduckgo.com/duckduckgo-help-pages/results/can-a-result-be-removed

## Brave
https://search.brave.com/help/brave-search-crawler
- O robô não se identifica com nome próprio, então não dá para liberar nem barrar "o Brave" no robots.txt.
- Não rastreia página que o Googlebot não possa rastrear.
- robots.txt não controla a indexação: para sair, `noindex`.
- Página nova ou alterada, ou que virou 404: envie em https://search.brave.com/submit-url
- Também descobre páginas pelo Web Discovery Project, com usuários que aceitaram participar.
- A lista pública ai.robots.txt cita um `Bravebot`. A página oficial diz que não há nome próprio: vale a oficial.

## Apple
https://support.apple.com/en-us/119829 (2026-09-04)
- `Applebot` segue as regras do Googlebot se não for citado pelo nome. Pode executar JavaScript. Respeita `noindex`, `nosnippet`, `nofollow`.
- `Applebot-Extended` é só para treino.
- Fatores que a Apple diz poder considerar: uso agregado dos resultados, relevância do texto, número e qualidade dos links, localização aproximada, características do desenho da página.

## Yandex
https://yandex.com/support/webmaster/en/yandex-indexing/site-indexing · https://yandex.com/support/webmaster/en/search-quality
- Página com mais de 10 MB não entra. Usa aprendizado de máquina com conteúdo, histórico de interação, links e localização.
- Participa do IndexNow. Só vale esforço próprio se o público é da Rússia (70% das buscas) ou da Turquia (21%). [StatCounter, 2ª mão]

## Robôs por função
Token é o nome que vai no `User-agent` do robots.txt. "Barrar" é sempre um pedido: quem quer impedir de verdade usa senha ou firewall.

| Função | Token | De quem | Se barrar |
|---|---|---|---|
| **Busca** | `Googlebot` | Google | sai da Busca e das respostas de IA da Busca |
| | `Bingbot` | Microsoft | sai do Bing e do Copilot, e quase some do DuckDuckGo |
| | `Applebot` | Apple | sai de Siri, Spotlight e Safari |
| | `DuckDuckBot`, `YandexBot` | DuckDuckGo, Yandex | perde respostas instantâneas; sai do Yandex |
| **Busca com IA** | `OAI-SearchBot` | OpenAI | não é citado na busca do ChatGPT |
| | `Claude-SearchBot` | Anthropic | menos presença na busca do Claude |
| | `PerplexityBot` | Perplexity | sai da busca do Perplexity |
| | `DuckAssistBot` | DuckDuckGo | sai das respostas com IA |
| | `Amzn-SearchBot` | Amazon | sai da busca com IA da Amazon; não treina |
| | `meta-webindexer` | Meta | sai da busca do Meta AI |
| | `MistralAI-Index`, `Kimi-SearchBot` | Mistral, Moonshot | sai da busca de cada um |
| **A pedido de uma pessoa** | `ChatGPT-User`, `Claude-User`, `Perplexity-User`, `MistralAI-User`, `Amzn-User`, `Google-Agent`, `meta-externalfetcher` | | parte deles ignora robots.txt |
| **Treino** | `GPTBot`, `ClaudeBot`, `Google-Extended`, `Applebot-Extended`, `CCBot`, `meta-externalagent`, `Amazonbot`, `MistralAI-Training`, `KimiBot` | | não afeta a busca |
| | `__usage_ai-training` | Bing; Anthropic desde 2026-10-30 [lista da comunidade] | sai do treino |
| **Prévia de link** | `facebookexternalhit`, `Twitterbot`, `LinkedInBot`, `WhatsApp`, `Slackbot`, `Discordbot` | | o link compartilhado fica sem imagem |

Páginas oficiais: https://developers.openai.com/api/docs/bots · https://support.claude.com/en/articles/8896518 · https://docs.perplexity.ai/docs/resources/perplexity-crawlers · https://docs.mistral.ai/robots · https://developer.amazon.com/docs/amazonbot/amazonbot · https://developers.facebook.com/documentation/sharing/webmasters/web-crawlers · https://developers.google.com/crawling/docs/google-extended . Lista da comunidade, útil para nomes novos: https://github.com/ai-robots-txt/ai.robots.txt

Nome errado, como `GoogleExtended` sem o hífen, não gera aviso: a regra só não vale para ninguém. Copie o nome da página oficial.

## Modelos de robots.txt
Regra que mais se erra: **robô citado pelo nome deixa de seguir o grupo `*`.** Se `*` bloqueia `/admin/` e você cria um grupo só para liberar o GPTBot, ele passa a poder ler `/admin/`.

Liberar tudo, com áreas privadas (o caso comum, sem grupo por robô):
```
User-agent: *
Disallow: /admin/
Disallow: /rascunhos/

Sitemap: https://exemplo.com/sitemap.xml
```

Aparecer na busca com IA, mas ficar fora de treino:
```
User-agent: *
Disallow: /admin/
Disallow: /rascunhos/

User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
User-agent: Applebot-Extended
User-agent: CCBot
User-agent: meta-externalagent
User-agent: MistralAI-Training
User-agent: __usage_ai-training
Disallow: /

Sitemap: https://exemplo.com/sitemap.xml
```
Área privada precisa de senha; o robots.txt é público e só pede.

## Controle de uso por IA que ainda é rascunho
- `Content-Signal: search=yes, ai-input=yes, ai-train=no` no robots.txt (Cloudflare) e o padrão AIPREF do IETF. O IETF ainda não fechou o texto. O Search Console pode acusar linha desconhecida, sem efeito. https://datatracker.ietf.org/wg/aipref/
- Nenhum buscador grande confirmou que `Content-Signal` muda a presença na busca.
