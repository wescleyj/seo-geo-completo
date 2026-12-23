# Checklist de auditoria

Para cada item: estado, evidência, classe (problema / melhoria / ignorar). `[auto]` = `scripts/auditar.py` confere; olhe só o que ele apontar. O resto é à mão.

## Site
- [ ] HTTPS e um só host (com ou sem www); redirects permanentes, sem cadeia (O3, O15) `[auto]`
- [ ] robots.txt **no ar** não bloqueia páginas, recursos ou bots desejados (grupos não se somam); nomes certos; CDN idem (O4, O34, P15) `[auto, menos CDN]`
- [ ] CDN e firewall: eventos de segurança sem bloqueio de Bingbot, Googlebot, OAI-SearchBot, PerplexityBot, Claude-SearchBot; políticas de IA e Bot Fight Mode conferidos (O9)
- [ ] Regras que a CDN acrescenta ao robots.txt foram escolha do dono (O9)
- [ ] 404 real para inexistentes (conferir status, não só a tela); nada de mandar tudo para a home (P13) `[auto]`
- [ ] Sitemap: só canônicas 200; lastmod verdadeiro; enviado ao Google e ao Bing (O6, P11, P14) `[auto, menos o envio]`
- [ ] IndexNow: envia criado, alterado e removido, em todos os idiomas; não reenvia o que não mudou (O7, P12)
- [ ] Quem confia no Crawler Hints: `cf-cache-status` do HTML não é `DYNAMIC` (O7) `[auto]`
- [ ] Search Console e Bing Webmaster Tools verificados; cobertura conferida URL a URL (O17)
- [ ] Search Console, "Search generative AI": site incluído, ou fora por decisão do dono (O17, O32)
- [ ] Treino de IA: o dono decidiu, e robots.txt e CDN dizem a mesma coisa (O35)

## Cada página (HTML sem JavaScript)
- [ ] 200, sem noindex, canonical absoluto autorreferente (O3, O10) `[auto]`
- [ ] `<head>` só com elementos permitidos; canonical e hreflang antes de qualquer defeito (P17) `[auto]`
- [ ] Título único e descritivo; description única (O24, O25) `[auto; se é bom, à mão]`
- [ ] H1 claro; conteúdo principal presente (O2, O20) `[auto]`
- [ ] Links `<a href>` de entrada e saída; nenhuma página órfã; texto do link diz o destino (O1) `[auto]`
- [ ] hreflang recíproco quando há tradução, com a própria página e `x-default`; `lang` correto (O12) `[auto]`
- [ ] Sem redirecionamento por idioma do navegador ou IP (O12)
- [ ] Imagens `<img>` com alt, nome, dimensões; LCP sem lazy (O26, P18) `[auto]`
- [ ] JSON-LD válido, fiel ao visível, sem duplicado, tipos com utilidade (O28, P10, P16) `[auto]`
- [ ] og:title/description/image (compartilhamento; og:image também é sinal de imagem preferida) (S3) `[auto]`
- [ ] HTML abaixo de 2 MB (O8) `[auto]`
- [ ] `noarchive`, `nocache`, `nosnippet`, `max-snippet` só se o dono quis; migrar para `ai-grounding`/`ai-training` antes de 2027-03 (P21, O33) `[auto]`
- [ ] Nenhum script apaga o `#` da URL, força a rolagem ou prende o botão voltar (P9, P20) `[auto]`
- [ ] Texto que importa não está só em acordeão, aba, imagem ou script (P20)
- [ ] No celular: mesmo conteúdo e links; nada cobre o texto na chegada (O14, P19)

## Texto (leitura humana)
- [ ] Um assunto por página, e o principal logo no começo (O11, O19)
- [ ] Fatos com número, unidade, data e condição; dá para entender o trecho sozinho (O19)
- [ ] Tem algo que só quem fez sabe: medida, erro, foto, código (O18)
- [ ] Quem escreveu, com link; data verdadeira (O21, O22)
- [ ] Nada desatualizado: versões, preços, prints, links quebrados (O23)
- [ ] O título responde à busca que a pessoa faria (S15)

## Por tipo
- Home: WebSite (nome do site) só na raiz; favicon em PNG ou ICO (O27) `[auto]`
- Sobre/autor: ProfilePage + Person, foto, sameAs; perfis externos apontando de volta (S5, S23)
- Artigo: autor com link, data visível igual à do JSON-LD, dateModified só com mudança real (O21, O22, P11) `[auto]`
- Listagem: conteúdo e links no HTML; cada página da lista com URL e canonical próprios (O13)
- Produto ou software: preço e avaliação reais e visíveis (O29, P8)
- Página de usuário ou gerada: texto próprio suficiente, 404 real, moderação, `noindex` no que é fraco (O31)
- 404: status certo (com ele, `noindex` é dispensável, mas não atrapalha), links úteis (S20)
- Feeds e llms.txt: coerentes com o sitemap (llms.txt é opcional) (S7, S11)

## Desempenho
- [ ] Dados de campo (CrUX/Search Console) no p75; sem dados de campo, dizer isso e usar Lighthouse só como diagnóstico (O16)

## Fora do site
- [ ] Nome igual nos perfis; link para o site; canonical em textos republicados (S23)
- [ ] Links externos legítimos (sem compra nem troca) (P5)
- [ ] Link pago ou de afiliado com `sponsored`, de usuário com `ugc` (O30)

## Migração ou site novo
- [ ] 301 de cada URL antiga para a equivalente, uma a uma; nada de tudo para a home (O3, P13)
- [ ] Sitemap novo enviado; IndexNow com as antigas e as novas (O6, O7)
- [ ] "Mudança de endereço" no Search Console, se o domínio mudou
- [ ] Servidor de teste com senha ou `noindex`; nenhuma regra dele foi para o ar
- [ ] Analytics e Search Console medindo antes e depois, com a data anotada
