# Como a skill foi feita

Data: 23/12/2026. Ferramenta: Claude. Duração da criação: cerca de 1 hora.

## Objetivo

Revisar uma skill de SEO/GEO anterior sem perder conteúdo, corrigindo e ampliando, em três blocos: obrigatório, proibido e sugestões.

## Etapas

1. **Leitura da skill anterior** e mapeamento de cada afirmação.
2. **Teste de base:** a versão antiga respondeu perguntas antes da reescrita. Faltavam ou estavam incertos: a mudança do `noarchive` no Bing, o limite de 2 MB do Googlebot, o Next.js 16, DuckDuckGo e Brave, a evidência sobre cliques e o alcance do Crawler Hints.
3. **Fontes oficiais:** Google (documentação e blog), Bing e Copilot, DuckDuckGo, Brave, Apple, Yandex; fornecedores de robôs de IA (OpenAI, Anthropic, Perplexity, Mistral, Amazon, Meta); protocolos (robots.txt, sitemaps, IndexNow, schema.org, rascunhos da IETF sobre uso por IA); Cloudflare.
4. **Estudos e comunidade:** artigos no arXiv, estudos de empresas de SEO, casos de testes A/B, Web Almanac 2025 e o código público de sites conhecidos (react.dev, Cloudflare Docs, GitHub Docs, dev.to/Forem, Supabase, TabNews, MDN, Node.js).
5. **Outras skills de SEO/GEO**, baixadas para comparação (lista no fim).
6. **Reescrita** com cada item classificado.
7. **Testes.**

## Como a evidência é marcada

| Marca | Significado |
|---|---|
| Oficial | buscador, fornecedor do robô ou protocolo |
| Estudo | pesquisa publicada |
| Correlação | aparecem juntos; não prova causa |
| Caso | relato de uma empresa |
| Código | lido no repositório público de um site |
| Medição | dado agregado (Web Almanac) |
| Mercado | prática comum, sem confirmação |
| Julgamento | opinião de quem escreveu a skill |
| 2ª mão | lido em fonte secundária que cita a página original |

## Principais correções

- O Crawler Hints da Cloudflare não cobre páginas HTML na configuração padrão; a skill passou a ter um script de IndexNow próprio.
- Quem usa `noarchive` para ficar fora do Copilot precisa trocar de regra até 1º de março de 2027.
- O Googlebot lê os primeiros 2 MB de cada arquivo.
- Um estudo com 1.885 páginas não viu ganho de citação por IA ao adicionar schema.

## Testes

| Teste | Resultado |
|---|---|
| 12 perguntas de consulta | todas respondidas com fonte |
| Pedido sob pressão com itens inválidos (2 vezes) | recusou todos e deu alternativa |
| Auditoria de um site de exemplo com erros | problemas apontados pelo script: de 23 para 2 (dependiam do dono) |
| Site criado do zero | nenhum problema; 1 aviso sobre `lastmod` |
| Leitura de robots.txt, 80.000 casos | nenhuma diferença para o leitor oficial do Google |
| Leitura do `<head>`, 5.000 documentos | nenhuma diferença para o html5lib |
| IndexNow contra servidor simulado | passou |
| Exemplos de Next.js 16.5.3, Nginx, Caddy e schemas | compilaram ou responderam como esperado |

Esses testes rodaram no ambiente de trabalho e **não** estão incluídos neste repositório.

Para publicar, a única mudança na skill foi retirar de uma sugestão a referência a um blog pessoal.

## O que não foi feito

- O script de auditoria não rodou em um site público.
- Os links externos não foram testados um a um.
- A pesquisa foi ampla, mas não dá para garantir que cobriu tudo.

## Repositórios baixados para consulta

### Documentação e código oficial ou de referência

- https://github.com/google/robotstxt
- https://github.com/GoogleChrome/lighthouse
- https://github.com/GoogleChrome/web-vitals
- https://github.com/vercel/next.js
- https://github.com/duckduckgo/duckduckgo-help-pages
- https://github.com/ietf-wg-aipref/drafts
- https://github.com/AnswerDotAI/llms-txt
- https://github.com/ai-robots-txt/ai.robots.txt
- https://github.com/HTTPArchive/almanac.httparchive.org
- https://github.com/GEO-optim/GEO
- https://github.com/parameterlab/c-seo-bench

### Código de sites conhecidos

- https://github.com/reactjs/react.dev
- https://github.com/cloudflare/cloudflare-docs
- https://github.com/github/docs
- https://github.com/forem/forem
- https://github.com/supabase/supabase
- https://github.com/filipedeschamps/tabnews.com.br
- https://github.com/mdn/fred
- https://github.com/nodejs/nodejs.org

### Skills comparadas

- https://github.com/aaron-he-zhu/seo-geo-claude-skills
- https://github.com/addyosmani/web-quality-skills
- https://github.com/Bhanunamikaze/Agentic-SEO-Skill
- https://github.com/anthropics/knowledge-work-plugins
- https://github.com/anthropics/skills
- https://github.com/sickn33/antigravity-awesome-skills
- https://github.com/AgriciDaniel/claude-seo
- https://github.com/zhtyyx/codex-seo
- https://github.com/github/awesome-copilot
- https://github.com/everyinfra/seo-skills
- https://github.com/google-gemini/gemini-skills
- https://github.com/zubair-trabzada/geo-seo-claude
- https://github.com/google/skills
- https://github.com/lhitches/claude-seo-skills
- https://github.com/Illyism/seo-skills
- https://github.com/coreyhaines31/marketingskills
- https://github.com/ReScienceLab/opc-skills
- https://github.com/openai/skills
- https://github.com/seranking/seo-skills
- https://github.com/squirrelscan/skills
- https://github.com/visibian/seo-geo-skills
- https://github.com/AndreasH96/seo-geo-consultant (origem de `references/sugestoes/`)
