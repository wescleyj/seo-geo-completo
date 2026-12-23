# seo-geo-completo

Skill de SEO e GEO (visibilidade em buscas com IA) para o Claude. Ela separa o que tem confirmação do que é só prática de mercado. Revisada em **23/12/2026**.

> Cumprir tudo não garante indexação, posição nem citação por IA.

| Bloco | Qtde. | O que é | Como a skill age |
|---|---|---|---|
| **Obrigatório (O)** | 35 | confirmado por buscador, fornecedor do robô ou protocolo | o site tem que ter, quando a condição se aplica |
| **Proibido (P)** | 25 | confirmado que prejudica, engana ou não funciona | não pode existir |
| **Sugestão (S)** | 24 | comunidade, estudos, testes e sites grandes | desempate: aplica o que o visitante não percebe e propõe o resto |

## Instalação

### Claude Code

```bash
git clone https://github.com/wescleyj/seo-geo-completo.git ~/.claude/skills/seo-geo-completo
```

Para usar só em um projeto, clone em `.claude/skills/seo-geo-completo` dentro dele.

### Claude (web, desktop e celular)

1. Baixe o [`dist/seo-geo-completo.skill`](dist/seo-geo-completo.skill) deste repositório (botão de download na página do arquivo).
2. Ative a execução de código (Settings > Capabilities).
3. Em Customize > Skills, clique em "+" e envie o arquivo. Se o seletor não aceitar `.skill`, renomeie para `.zip`.

Os menus mudam; o passo a passo oficial está em [Use skills in Claude](https://support.claude.com/en/articles/12512180).

A skill segue o formato `SKILL.md`, mas só foi testada com o Claude.

## Como usar

Peça normalmente. Exemplos:

- "Audite o SEO deste projeto."
- "Vou criar uma landing page; já deixe o SEO certo."
- "Por que esta página não indexa?"
- "Essa dica de GEO tem fonte?"

### Scripts (Python 3, sem bibliotecas extras)

```bash
# auditar um site no ar
python3 scripts/auditar.py https://seusite.com

# auditar o HTML gerado antes do deploy
python3 scripts/auditar.py --pasta dist --base https://seusite.com

# IndexNow: criar a chave (uma vez)
python3 scripts/indexnow.py --gerar-chave public

# IndexNow: mostrar o que mudou; acrescente --enviar para enviar de verdade
python3 scripts/indexnow.py --antes sitemap-antigo.xml --depois sitemap-novo.xml --chave SUA_CHAVE
```

## Estrutura

```
SKILL.md                  regras O, P e S
references/evidencias/    pesquisa com fontes (Google, Bing, outros buscadores, IA, Cloudflare, mitos, implementação)
references/sugestoes/     material complementar (checklists, GEO, Next.js, schemas)
scripts/                  auditar.py e indexnow.py
dist/                     pacote pronto para enviar ao Claude
```

## Documentação

- [PROCESSO.md](PROCESSO.md): como foi feita, o que foi conferido e os testes.
- [REFERENCIAS.md](REFERENCIAS.md): todas as fontes citadas.

## Limitações

- Regras de busca mudam. Antes de afirmar algo ligado a data, reabra a fonte.
- 25 informações estão marcadas `[2ª mão]`: lidas em fonte secundária, sem abrir a página original.
- O `auditar.py` foi testado em sites de teste, não em um site público.

## Autor

**Wescley Júnior Gonçalves Navarro**
GitHub [@wescleyj](https://github.com/wescleyj) · [wescley.dev](https://wescley.dev) · <wescleyjnavarro@gmail.com>

A pesquisa, a redação e os testes foram feitos com o Claude, a pedido e sob direção do autor.

## Licença e créditos

[MIT](LICENSE). Ao copiar ou redistribuir, mantenha o aviso de copyright.

`references/sugestoes/` deriva de [AndreasH96/seo-geo-consultant](https://github.com/AndreasH96/seo-geo-consultant), também MIT: veja [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
