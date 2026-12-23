# Cloudflare: o que afeta busca e robôs. Consultado em 2026-12-23.

[Oficial], da documentação da Cloudflare. O painel muda com frequência: confira a tela antes de afirmar o que está ligado.

## Crawler Hints não substitui o IndexNow
https://developers.cloudflare.com/cache/advanced-configuration/crawler-hints/

A Cloudflare avisa o IndexNow só quando **todas** as condições valem:
- um visitante pediu a URL e nenhum Worker roda nela;
- a URL não tem `?parâmetro`;
- o cabeçalho `cf-cache-status` é `MISS`;
- a origem respondeu 200;
- não há `X-Robots-Tag: noindex`.

Consequências:
- **HTML não gera aviso na configuração padrão.** A Cloudflare não guarda HTML em cache, e a resposta sai como `DYNAMIC`.
- `HIT`, `EXPIRED`, `REVALIDATED` e `BYPASS` também não geram aviso.
- Página removida ou movida nunca é avisada.
- Sem visita, sem aviso. E um aviso não prova que o texto mudou.
- `<meta name="robots" content="noindex">` não impede o aviso, porque ela não lê o HTML.

Conferir:
```sh
curl -s -o /dev/null -D - https://exemplo.com/blog/post | grep -i "cf-cache-status\|x-robots-tag\|HTTP/"
```
`DYNAMIC`: o Crawler Hints não cobre essa página. Escolha uma saída:
1. **IndexNow próprio na publicação** (recomendado): `scripts/indexnow.py`. Cobre alteradas e removidas.
2. Cache Rule com "Eligible for cache" para o HTML, limpando o cache a cada publicação. Só faça se o site aguenta HTML em cache (nada de página logada).

Pode deixar o Crawler Hints ligado junto: ele avisa imagens e PDFs.

## Robôs barrados sem você saber
- **Bot Fight Mode** (plano grátis) desafia tráfego com cara de robô e **não aceita exceção**: regra de WAF com Skip, Page Rule e Allow não têm efeito nele. Se barrar um robô que você quer, a saída é desligar ou subir para o Super Bot Fight Mode (Pro). https://developers.cloudflare.com/bots/get-started/bot-fight-mode/
- Onde ver: Security, Analytics, aba Events. O campo **Service** diz quem barrou. Procure `bingbot`, `Googlebot`, `OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`. https://developers.cloudflare.com/waf/feature-interoperability/
- O **Site Scan do Bing Webmaster Tools** pode ser barrado pela regra que bloqueia Bing falso. https://developers.cloudflare.com/waf/troubleshooting/blocked-bing-site-scans/
- Testar com `curl -A "Googlebot"` não prova nada: a Cloudflare confere o IP, e um falso Googlebot deve mesmo ser barrado. Veja os eventos.

## Políticas de IA (Search, Agent, Training)
https://developers.cloudflare.com/bots/additional-configurations/block-ai-bots/ · Security, Settings, filtro "Bot traffic"
- São três escolhas separadas. Para aparecer em busca com IA: **Search** e **Agent** em Allow.
- **Training em Block também barra robô de uso misto** (treino e busca). Em Disallow, com Bot Preference Sync, os de uso misto ficam de fora do bloqueio.
- Padrão de domínio novo: a página diz Allow para tudo; o anúncio de 2026-07-01 diz que, desde 2026-09-15, Training e Agent vêm bloqueados em páginas com anúncio. As duas fontes não batem: **olhe o painel**. https://developers.cloudflare.com/changelog/post/2026-07-01-ai-traffic-options/

## robots.txt que você não escreveu
https://developers.cloudflare.com/bots/additional-configurations/managed-robots-txt/
- Com "Bot Preference Sync" ligado e alguma política em Block ou Disallow, a Cloudflare **põe regras antes das suas**. Sem robots.txt na origem, ela cria um.
- Leia sempre o arquivo no ar (`curl https://exemplo.com/robots.txt`), não o do repositório. Procure `BEGIN Cloudflare Managed`.
- Grupo criado por ela para um robô vale no lugar do seu `*` para esse robô (O4).
- O robots.txt fica em cache: depois de mudar, limpe o cache dessa URL. https://developers.cloudflare.com/cache/concepts/default-cache-behavior/

## Outros ajustes
- **Always Use HTTPS** faz o redirecionamento de HTTP (O15). Para www, use uma Redirect Rule 301.
- **Markdown for Agents** (planos pagos) e **Search for Agents** (beta) servem a agentes, não à Busca. Opcionais (S11). https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/
- Página de desafio responde 403 com o cabeçalho `cf-mitigated: challenge`. O `scripts/auditar.py` aponta quando recebe uma.
