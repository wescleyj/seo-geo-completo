#!/usr/bin/env python3
"""Confere por máquina as regras O (obrigatório), P (proibido) e S (sugestão) da skill.

Site no ar:      python3 scripts/auditar.py https://exemplo.com
Build local:     python3 scripts/auditar.py --pasta dist --base https://exemplo.com
Opções:          --max 60 (páginas)  --json saida.json  --pausa 0.2

Lê o HTML sem executar JavaScript, como a maioria dos robôs de IA. Só usa a biblioteca padrão.
Código de saída: 0 sem problemas, 1 com problemas de O/P, 2 se não conseguiu auditar.
"""
import argparse
import gzip
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from urllib.parse import quote, unquote, urldefrag, urljoin, urlsplit

AGENTE = 'auditar-seo/1.0 (+auditoria do próprio site)'
LIMITE_GOOGLEBOT = 2 * 1024 * 1024
LIMITE_ROBOTS = 500 * 1024
LIMITE_LEITURA = 15 * 1024 * 1024

# Elementos que podem existir no <head> (WHATWG / Google valid-page-metadata).
HEAD_VALIDOS = {'head', 'title', 'meta', 'link', 'script', 'style', 'base', 'noscript', 'template'}
VAZIOS = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
SEM_TEXTO = {'script', 'style', 'noscript', 'template', 'title'}

ROBOS = {
    'busca': ['Googlebot', 'Bingbot', 'DuckDuckBot', 'Applebot', 'YandexBot'],
    'busca com IA': ['OAI-SearchBot', 'PerplexityBot', 'Claude-SearchBot', 'DuckAssistBot',
                     'Amzn-SearchBot', 'meta-webindexer', 'MistralAI-Index'],
    'visita a pedido': ['ChatGPT-User', 'Claude-User', 'Perplexity-User'],
    'treino': ['GPTBot', 'ClaudeBot', 'Google-Extended', 'Applebot-Extended', 'CCBot',
               'meta-externalagent', 'Amazonbot', 'MistralAI-Training', '__usage_ai-training'],
}
TOKENS_ERRADOS = {
    'googleextended': 'Google-Extended', 'google_extended': 'Google-Extended',
    'oaisearchbot': 'OAI-SearchBot', 'oai-search-bot': 'OAI-SearchBot', 'chatgptuser': 'ChatGPT-User',
    'gpt-bot': 'GPTBot', 'claude-bot': 'ClaudeBot', 'claudesearchbot': 'Claude-SearchBot',
    'perplexity-bot': 'PerplexityBot', 'bing-bot': 'Bingbot', 'google-bot': 'Googlebot',
}
TITULOS_VAZIOS = {'home', 'inicio', 'início', 'index', 'untitled', 'sem título', 'sem titulo', 'página inicial',
                  'pagina inicial', 'document', 'new page', 'blog', 'react app', 'vite app', 'next.js'}
ANCORAS_VAGAS = {'clique aqui', 'aqui', 'leia mais', 'saiba mais', 'veja mais', 'ver mais', 'mais', 'link', 'ir',
                 'mais informações', 'mais informação', 'click here', 'here', 'read more', 'learn more', 'more',
                 'see more', 'this', 'go'}
TIPOS_SEM_RESULTADO = {
    'FAQPage': 'o resultado de FAQ deixou de aparecer no Google em 07/05/2026',
    'HowTo': 'o resultado de HowTo deixou de aparecer em 2023',
    'SearchAction': 'a caixa de busca nos sitelinks foi retirada em 2024',
    'SpecialAnnouncement': 'tipo retirado em 2025',
    'ClaimReview': 'o Google anunciou a retirada em 12/06/2025',
}
PAGINAS_DE_ERRO = {'404.html', '500.html', '_error.html', '_not-found.html', '_global-error.html'}
MESES_PT = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro',
            'outubro', 'novembro', 'dezembro']
MESES_EN = ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september',
            'october', 'november', 'december']


def limpa(url):
    """Tira o #fragmento e trata https://site e https://site/ como o mesmo endereço."""
    p = urlsplit(urldefrag(url)[0])
    if p.scheme.lower() not in ('http', 'https'):
        return url
    return p._replace(scheme=p.scheme.lower(), netloc=p.netloc.lower(), path=p.path or '/').geturl()


# --------------------------------------------------------------------------- leitura do HTML

class Leitor(HTMLParser):
    """Extrai o que importa e simula o fim implícito do <head>, como faz um navegador."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pilha = []
        self.no_head = True
        self.viu_body = False
        self.fim_do_head = None          # elemento inválido que encerrou o <head>
        self.noscript_no_head = None     # elemento inválido dentro de <noscript> no <head>
        self.lang = None
        self.titulos, self.metas, self.links = [], [], []
        self.titulos_do_corpo = []       # (nível, texto)
        self.ancoras, self.cliques, self.imagens, self.iframes = [], [], [], []
        self.jsonld, self.scripts = [], []
        self.texto = []
        self.tempos = []
        self.formularios_sem_rotulo = 0
        self._capta = None
        self._ancora = None
        self._cab = None

    def _encerra_head(self, motivo):
        if self.no_head:
            self.no_head = False
            if motivo:
                self.fim_do_head = motivo

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or '') for k, v in attrs}
        if tag == 'html':
            self.lang = a.get('lang') or None
            return
        if tag == 'body':
            self._encerra_head(None)
            self.viu_body = True
            return
        if self.no_head and tag not in HEAD_VALIDOS:
            if 'noscript' in self.pilha:
                self.noscript_no_head = self.noscript_no_head or tag
            else:
                # Sem <body> antes, um elemento de corpo abre o corpo sozinho.
                self._encerra_head(tag)
        no_head = self.no_head
        if tag == 'meta':
            self.metas.append({'nome': (a.get('name') or a.get('property') or a.get('http-equiv') or '').lower(),
                               'conteudo': a.get('content', ''), 'no_head': no_head, 'charset': a.get('charset')})
        elif tag == 'link':
            self.links.append({'rel': a.get('rel', '').lower().split(), 'href': a.get('href', '').strip(),
                               'hreflang': a.get('hreflang', '').strip(), 'type': a.get('type', '').lower(),
                               'no_head': no_head})
        elif tag == 'title' and 'svg' not in self.pilha:
            self._capta = ('title', no_head, [])
        elif tag == 'script':
            tipo = a.get('type', '').lower()
            self._capta = ('jsonld' if 'ld+json' in tipo else 'script', no_head, [])
        elif tag == 'a':
            self._ancora = {'href': a.get('href'), 'rel': a.get('rel', '').lower().split(), 'texto': [],
                            'rotulo': a.get('aria-label', '') or a.get('title', '')}
            self.ancoras.append(self._ancora)
        elif tag == 'img':
            self.imagens.append({'src': a.get('src', ''), 'alt': a.get('alt') if 'alt' in a else None,
                                 'largura': a.get('width'), 'altura': a.get('height'),
                                 'loading': a.get('loading', '').lower(), 'no_head': no_head,
                                 'estilo': a.get('style', '')})
            if self._ancora is not None and a.get('alt'):
                self._ancora['texto'].append(a['alt'])
        elif tag == 'iframe':
            self.iframes.append(a)
        elif tag == 'time' and a.get('datetime'):
            self.tempos.append(a['datetime'])
        elif re.fullmatch(r'h[1-6]', tag):
            self._cab = [int(tag[1]), []]
        if tag != 'a' and 'onclick' in a and re.search(r'location|navigate|window\.open', a['onclick']):
            self.cliques.append((tag, a['onclick'][:80]))
        if tag not in VAZIOS:
            self.pilha.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VAZIOS and self.pilha and self.pilha[-1] == tag:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if self._capta and tag in ('title', 'script'):
            tipo, no_head, partes = self._capta
            conteudo = ''.join(partes)
            if tipo == 'title':
                self.titulos.append({'texto': re.sub(r'\s+', ' ', conteudo).strip(), 'no_head': no_head})
            elif tipo == 'jsonld':
                self.jsonld.append(conteudo)
            else:
                self.scripts.append(conteudo)
            self._capta = None
        if tag == 'a':
            self._ancora = None
        if re.fullmatch(r'h[1-6]', tag) and self._cab:
            self.titulos_do_corpo.append((self._cab[0], re.sub(r'\s+', ' ', ''.join(self._cab[1])).strip()))
            self._cab = None
        if tag == 'head':
            self._encerra_head(None)
        if tag in self.pilha:
            while self.pilha and self.pilha.pop() != tag:
                pass

    def handle_data(self, dado):
        if self._capta:
            self._capta[2].append(dado)
            return
        if any(t in SEM_TEXTO for t in self.pilha):
            return
        if not dado.strip():
            return
        if self.no_head:
            self._encerra_head('texto solto')
        self.texto.append(dado)
        if self._ancora is not None:
            self._ancora['texto'].append(dado)
        if self._cab:
            self._cab[1].append(dado)

    # atalhos
    def meta(self, *nomes):
        return [m for m in self.metas if m['nome'] in nomes]

    def rel(self, nome):
        return [l for l in self.links if nome in l['rel']]

    def visivel(self):
        return re.sub(r'\s+', ' ', ' '.join(self.texto)).strip()


class Pagina:
    def __init__(self, url, status, cabecalhos, corpo, final=None, erro=None):
        self.url, self.status, self.cabecalhos = url, status, cabecalhos
        self.corpo, self.final, self.erro = corpo, final or url, erro
        self.leitor = None
        tipo = cabecalhos.get('content-type', 'text/html')
        self.e_html = 'html' in tipo
        if corpo and self.e_html:
            self.leitor = Leitor()
            try:
                self.leitor.feed(decodifica(corpo, tipo))
                self.leitor.close()
            except Exception as e:  # HTML muito quebrado
                self.erro = f'HTML ilegível: {e}'

    def robots(self):
        """Diretivas de indexação (meta em qualquer lugar da página + X-Robots-Tag)."""
        d = set()
        for m in (self.leitor.meta('robots', 'googlebot', 'bingbot') if self.leitor else []):
            d |= {x.strip().lower() for x in m['conteudo'].split(',')}
        for parte in self.cabecalhos.get('x-robots-tag', '').split(','):
            d.add(parte.split(': ')[-1].strip().lower())
        d.discard('')
        return d

    def noindex(self):
        return bool(self.robots() & {'noindex', 'none'})


def decodifica(corpo, tipo=''):
    m = re.search(r'charset=([\w-]+)', tipo) or re.search(rb'charset=["\']?([\w-]+)', corpo[:2048])
    nome = (m.group(1).decode() if m and isinstance(m.group(1), bytes) else m.group(1)) if m else 'utf-8'
    try:
        return corpo.decode(nome, 'replace')
    except LookupError:
        return corpo.decode('utf-8', 'replace')


# --------------------------------------------------------------------------- robots.txt (RFC 9309)

def le_robots(texto):
    """Devolve (grupos, sitemaps, linhas estranhas). grupo = {'agentes': [...], 'regras': [(tipo, caminho)]}"""
    grupos, sitemaps, estranhas = [], [], []
    atual, aceita_agente = None, False
    for linha in texto.lstrip('\ufeff').splitlines():
        linha = linha.split('#', 1)[0].strip()
        if ':' not in linha:
            continue
        chave, valor = (p.strip() for p in linha.split(':', 1))
        chave = chave.lower()
        if chave == 'user-agent':
            if atual is None or not aceita_agente:
                atual = {'agentes': [], 'regras': []}
                grupos.append(atual)
            token = valor if valor == '*' else re.match(r'[A-Za-z0-9_-]*', valor).group(0)
            atual['agentes'].append(token.lower() or valor.lower())
            aceita_agente = True
        elif chave in ('allow', 'disallow'):
            aceita_agente = False
            if atual is not None and valor:
                atual['regras'].append((chave, valor))
        elif chave == 'sitemap':
            sitemaps.append(valor)
        elif chave in ('noindex', 'nofollow', 'crawl-delay', 'host', 'clean-param', 'request-rate'):
            estranhas.append(chave)
    return grupos, sitemaps, estranhas


def regras_de(grupos, robo):
    nome = robo.lower()
    juntas = [r for g in grupos if nome in g['agentes'] for r in g['regras']]
    if any(nome in g['agentes'] for g in grupos):
        return juntas, True
    if nome == 'applebot' and any('googlebot' in g['agentes'] for g in grupos):
        return regras_de(grupos, 'googlebot')        # regra documentada pela Apple
    return [r for g in grupos if '*' in g['agentes'] for r in g['regras']], False


def _normal(caminho):
    """Só codifica o que não é ASCII e padroniza %xx; %2F continua diferente de / (RFC 9309)."""
    caminho = quote(caminho, safe="/*$?&=:;,@+!~'()%-._#[]|\\^`{}\"<> ")
    return re.sub(r'%[0-9a-fA-F]{2}', lambda m: m.group(0).upper(), caminho)


def _casa(padrao, caminho):
    padrao = _normal(padrao)
    fim = padrao.endswith('$')
    if fim:
        padrao = padrao[:-1]
    expr = '.*'.join(re.escape(p) for p in padrao.split('*'))
    return re.match(expr + ('$' if fim else ''), caminho, re.S) is not None


def permitido(regras, caminho):
    caminho = _normal(caminho or '/')
    melhor, ok = -1, True
    for tipo, padrao in regras:
        if _casa(padrao, caminho):
            tam = len(_normal(padrao))
            if tam > melhor or (tam == melhor and tipo == 'allow'):
                melhor, ok = tam, tipo == 'allow'
    return ok


# --------------------------------------------------------------------------- fontes: rede ou pasta

class SemRedirecionar(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


class Rede:
    no_ar = True

    def __init__(self, base, pausa):
        self.base, self.pausa = base, pausa
        self.abre = urllib.request.build_opener(SemRedirecionar)

    def _um(self, url):
        ped = urllib.request.Request(url, headers={'User-Agent': AGENTE, 'Accept': 'text/html,*/*;q=0.8',
                                                   'Accept-Encoding': 'gzip'})
        try:
            r = self.abre.open(ped, timeout=20)
        except urllib.error.HTTPError as e:
            r = e
        corpo = r.read(LIMITE_LEITURA)
        cab = {}
        for k, v in r.headers.items():
            cab[k.lower()] = f'{cab[k.lower()]}, {v}' if k.lower() in cab else v
        if cab.get('content-encoding') == 'gzip':
            corpo = gzip.decompress(corpo)
        time.sleep(self.pausa)
        return r.status if hasattr(r, 'status') else r.code, cab, corpo

    def busca(self, url, seguir=True):
        saltos, atual = [], url
        try:
            for _ in range(11):
                status, cab, corpo = self._um(atual)
                if seguir and status in (301, 302, 303, 307, 308) and cab.get('location'):
                    saltos.append(status)
                    atual = urljoin(atual, cab['location'])
                    continue
                p = Pagina(url, status, cab, corpo, atual)
                p.saltos = saltos
                return p
            erro = 'mais de 10 redirecionamentos'
        except Exception as e:
            erro = f'{type(e).__name__}: {e}'
        p = Pagina(url, 0, {}, b'', atual, erro)
        p.saltos = saltos
        return p


class Pasta:
    no_ar = False
    TIPOS = {'.html': 'text/html', '.htm': 'text/html', '.xml': 'application/xml', '.txt': 'text/plain'}

    def __init__(self, base, raiz):
        self.base, self.raiz = base, os.path.realpath(raiz)

    def busca(self, url, seguir=True):
        caminho = unquote(urlsplit(url).path).lstrip('/')
        # .body é como o Next.js guarda robots.txt e sitemap.xml em .next/server/app
        for c in (caminho, caminho + '.html', os.path.join(caminho, 'index.html'), caminho + '.body'):
            alvo = os.path.realpath(os.path.join(self.raiz, c))
            if alvo.startswith(self.raiz) and os.path.isfile(alvo):
                with open(alvo, 'rb') as f:
                    corpo = f.read(LIMITE_LEITURA)
                tipo = self.TIPOS.get(os.path.splitext(alvo.removesuffix('.body'))[1].lower(), 'application/octet-stream')
                p = Pagina(url, 200, {'content-type': tipo}, corpo)
                p.saltos, p.arquivo = [], alvo
                return p
        p = Pagina(url, 404, {'content-type': 'text/plain'}, b'')
        p.saltos = []
        return p

    def todas(self):
        for pasta, _, arquivos in os.walk(self.raiz):
            for nome in sorted(arquivos):
                if nome.lower().endswith(('.html', '.htm')) and nome.lower() not in PAGINAS_DE_ERRO:
                    rel = os.path.relpath(os.path.join(pasta, nome), self.raiz).replace(os.sep, '/')
                    if rel == 'index.html':
                        rel = ''
                    elif rel.endswith('/index.html'):
                        rel = rel[:-len('index.html')]
                    yield urljoin(self.base, quote(rel))


# --------------------------------------------------------------------------- auditoria

class Auditoria:
    def __init__(self, fonte, base, maximo):
        self.f, self.base, self.maximo = fonte, base, maximo
        self.host = urlsplit(base).netloc
        self.achados = []
        self.paginas = {}
        self.grupos = []
        self.no_sitemap = {}
        self.linkadas = defaultdict(int)
        self.nao_visto = []

    def anota(self, codigo, onde, texto, tipo='PROBLEMA'):
        self.achados.append({'codigo': codigo, 'tipo': tipo, 'onde': onde, 'texto': texto})

    def interna(self, url):
        return urlsplit(url).netloc.lower().removeprefix('www.') == self.host.lower().removeprefix('www.')

    # ---- site
    def robots_txt(self):
        url = urljoin(self.base, '/robots.txt')
        p = self.f.busca(url)
        if p.status == 0 or p.status >= 500 or p.status == 429:
            self.anota('P15', url, f'robots.txt respondeu {p.status or p.erro}: os buscadores tratam como site bloqueado.')
            return
        if p.status >= 400:
            causa = 'Sem robots.txt' if p.status in (404, 410) else f'robots.txt respondeu {p.status}'
            self.anota('O4', url, f'{causa}: o Google age como se não houvesse regra. Publique o arquivo com a linha Sitemap.', 'AVISO')
            return
        texto = decodifica(p.corpo)
        if re.match(r'\s*<(!doctype|html)', texto, re.I):
            self.anota('P13', url, 'robots.txt devolve uma página HTML (rota inexistente respondendo 200).')
            return
        if len(p.corpo) > LIMITE_ROBOTS:
            self.anota('O4', url, 'robots.txt passa de 500 KiB; o Google ignora o que vem depois.')
        self.grupos, mapas, estranhas = le_robots(texto)
        self.mapas_declarados = mapas
        if not mapas:
            self.anota('O6', url, 'robots.txt sem linha "Sitemap:".', 'AVISO')
        if 'noindex' in estranhas or 'nofollow' in estranhas:
            self.anota('P14', url, 'noindex/nofollow no robots.txt não tem efeito no Google desde 2019; use a meta robots.')
        for g in self.grupos:
            for a in g['agentes']:
                if a in TOKENS_ERRADOS:
                    self.anota('P15', url, f'Token "{a}" não existe; o certo é {TOKENS_ERRADOS[a]}.')
        base_regras = [r for g in self.grupos if '*' in g['agentes'] for r in g['regras']]
        fechados = [c for t, c in base_regras if t == 'disallow' and c != '/']
        conhecidos = {r.lower(): r for l in ROBOS.values() for r in l}
        for agente in sorted({a for g in self.grupos for a in g['agentes'] if a != '*' and a not in TOKENS_ERRADOS}):
            regras, _ = regras_de(self.grupos, agente)
            abertos = [c for c in fechados
                       if permitido(regras, c.replace('*', 'x').rstrip('$'))
                       and not permitido(base_regras, c.replace('*', 'x').rstrip('$'))]
            if abertos:
                self.anota('P15', url, f'{conhecidos.get(agente, agente)} tem grupo próprio e por isso NÃO segue o grupo *: '
                                       f'pode ler {", ".join(abertos[:5])}. Repita os Disallow ou apague o grupo.')
        self.tabela_robos = {}
        for tipo, nomes in ROBOS.items():
            for nome in nomes:
                regras, _ = regras_de(self.grupos, nome)
                self.tabela_robos[nome] = (tipo, permitido(regras, '/'))
        for nome in ('Googlebot', 'Bingbot'):
            if not self.tabela_robos[nome][1]:
                self.anota('P15', url, f'{nome} está bloqueado na raiz do site.')
        fora = [n for n in ROBOS['busca com IA'] if not self.tabela_robos[n][1]]
        if fora:
            self.anota('O34', url, f'Robôs de busca de IA bloqueados: {", ".join(fora)}. Confirme se é intencional.', 'AVISO')

    def sitemaps(self):
        fila = deque(getattr(self, 'mapas_declarados', []) or [urljoin(self.base, '/sitemap.xml')])
        vistos, datas = set(), []
        while fila and len(vistos) < 30 and len(self.no_sitemap) < 20000:   # site enorme: amostra basta
            url = fila.popleft()
            if url in vistos:
                continue
            vistos.add(url)
            p = self.f.busca(url)
            if p.status != 200:
                self.anota('O6', url, f'Sitemap respondeu {p.status or p.erro}.')
                continue
            corpo = gzip.decompress(p.corpo) if url.endswith('.gz') and p.corpo[:2] == b'\x1f\x8b' else p.corpo
            try:
                raiz = ET.fromstring(corpo)
            except ET.ParseError as e:
                self.anota('O6', url, f'Sitemap não é XML válido ({e}).')
                continue
            nome = lambda el: el.tag.rsplit('}', 1)[-1]
            entradas = [el for el in raiz if nome(el) in ('url', 'sitemap')]
            if len(entradas) > 50000 or len(corpo) > 50 * 1024 * 1024:
                self.anota('O6', url, 'Sitemap passa de 50.000 URLs ou 50 MB; divida com um índice.')
            ignorados = set()
            for el in entradas:
                campos = {nome(c): (c.text or '').strip() for c in el}
                loc = campos.get('loc', '')
                if nome(el) == 'sitemap':
                    fila.append(loc)
                    continue
                self.no_sitemap[limpa(loc)] = campos.get('lastmod', '')
                ignorados |= {'priority', 'changefreq'} & set(campos)
                if campos.get('lastmod'):
                    datas.append((loc, campos['lastmod']))
                if not loc.startswith(('http://', 'https://')):
                    self.anota('O6', url, f'URL relativa no sitemap: {loc}')
                elif not self.interna(loc):
                    self.anota('O6', url, f'URL de outro domínio no sitemap: {loc}', 'AVISO')
            if ignorados:
                self.anota('O6', url, f'{" e ".join(sorted(ignorados))} não têm efeito no Google nem no Bing; pode remover.', 'INFO')
        if not self.no_sitemap and not any(a['codigo'] == 'O6' and a['tipo'] == 'PROBLEMA' for a in self.achados):
            self.anota('O6', self.base, 'Nenhuma URL encontrada no sitemap.')
        if len(datas) >= 3 and len({d for _, d in datas}) == 1:
            if 'T' in datas[0][1]:
                self.anota('P11', 'sitemap', f'As {len(datas)} URLs têm o mesmo lastmod ({datas[0][1]}): parece a hora do build, '
                                             'não a da mudança real.')
            else:                                # só o dia: pode ser um site publicado de uma vez
                self.anota('P11', 'sitemap', f'As {len(datas)} URLs têm o mesmo lastmod ({datas[0][1]}). Certo se todas mudaram '
                                             'nesse dia, como num site novo; errado se for a data do build.', 'AVISO')
        sem = [u for u, d in self.no_sitemap.items() if not d]
        if sem and len(sem) < len(self.no_sitemap):
            self.anota('O6', 'sitemap', f'{len(sem)} URLs sem lastmod.', 'INFO')
        elif sem:
            self.anota('O6', 'sitemap', 'Nenhuma URL tem lastmod; com data real, Google e Bing priorizam o que mudou.', 'AVISO')
        amanha = datetime.now(timezone.utc) + timedelta(days=1)
        for loc, d in datas:
            q = le_data(d)
            if q is None:
                self.anota('O6', loc, f'lastmod fora do formato W3C: {d}')
            elif q > amanha:
                self.anota('P11', loc, f'lastmod no futuro: {d}')

    def rede(self):
        """Só com o site no ar: redirecionamentos, 404 de verdade e cache da CDN."""
        falso = urljoin(self.base, '/pagina-que-nao-existe-7f3a9c')
        p = self.f.busca(falso)
        if p.status == 200:
            self.anota('P13', falso, 'URL inexistente respondeu 200 (soft 404). Deve responder 404.')
        elif getattr(p, 'saltos', None) and urlsplit(p.final).path in ('', '/'):
            self.anota('P13', falso, 'URL inexistente redireciona para a home; o Google trata como soft 404.')
        partes = urlsplit(self.base)
        if partes.scheme != 'https':
            self.anota('O15', self.base, 'O endereço base não usa HTTPS.')
        else:
            h = self.f.busca(f'http://{partes.netloc}/', seguir=False)
            if h.status and h.status not in (301, 308):
                self.anota('O15', f'http://{partes.netloc}/', f'HTTP respondeu {h.status}; use 301/308 para HTTPS.')
        outro = partes.netloc[4:] if partes.netloc.startswith('www.') else 'www.' + partes.netloc
        w = self.f.busca(f'https://{outro}/', seguir=False)
        if w.status == 200:
            self.anota('O15', f'https://{outro}/', 'www e sem-www respondem 200 os dois; escolha um e redirecione o outro com 301.')
        casa = self.paginas.get(self.base)
        if casa and 'cloudflare' in casa.cabecalhos.get('server', '').lower():
            estado = casa.cabecalhos.get('cf-cache-status', 'ausente')
            if estado == 'DYNAMIC':
                self.anota('O7', self.base, 'cf-cache-status: DYNAMIC. O Crawler Hints da Cloudflare NÃO avisa o IndexNow sobre '
                                            'páginas fora do cache; envie o IndexNow no deploy ou crie uma Cache Rule para o HTML.', 'AVISO')
        l = self.f.busca(urljoin(self.base, '/llms.txt'))
        if l.status == 200 and re.match(r'\s*<(!doctype|html)', decodifica(l.corpo[:300]), re.I):
            self.anota('P13', '/llms.txt', '/llms.txt devolve uma página HTML; deve dar 404 ou um arquivo de texto.')

    # ---- páginas
    def percorre(self):
        fila = deque([self.base])
        fila.extend(u for u in self.no_sitemap if self.interna(u))
        arquivos = set()
        resto = deque() if self.f.no_ar else deque(self.f.todas())   # órfãos do build entram por último
        while (fila or resto) and len(self.paginas) < self.maximo:
            url = limpa((fila or resto).popleft())
            if url in self.paginas:
                continue
            p = self.f.busca(url)
            if getattr(p, 'arquivo', None) in arquivos:
                continue                    # /post e /post.html são o mesmo arquivo
            arquivos.add(getattr(p, 'arquivo', url))
            self.paginas[url] = p
            if not p.leitor or p.status != 200:
                continue
            for a in p.leitor.ancoras:
                href = (a['href'] or '').strip()
                if not href or href.startswith(('mailto:', 'tel:', 'javascript:', '#', 'data:')):
                    continue
                alvo = limpa(urljoin(p.final, href))
                if not alvo.startswith('http') or not self.interna(alvo):
                    continue
                self.linkadas[alvo] += 1
                if not re.search(r'\.(png|jpe?g|webp|avif|gif|svg|pdf|zip|xml|txt|json|css|js|mp4|ico)$', urlsplit(alvo).path, re.I):
                    fila.append(alvo)
        self.truncado = len(self.paginas) >= self.maximo and any(
            limpa(u) not in self.paginas for u in list(fila) + list(resto))

    def pagina(self, url, p):
        em_mapa = url in self.no_sitemap
        saltos = getattr(p, 'saltos', [])
        if p.status == 0:
            self.anota('O3', url, f'Não abriu: {p.erro}')
            return
        if saltos:
            if em_mapa:
                self.anota('P14', url, f'URL do sitemap redireciona ({saltos[0]}) para {p.final}.')
            if len(saltos) > 1:
                self.anota('O3', url, f'Cadeia de {len(saltos)} redirecionamentos; aponte direto para o destino.')
            if self.linkadas.get(url):
                self.anota('O3', url, 'Link interno aponta para URL que redireciona.', 'AVISO')
            return
        if p.status in (401, 403, 429, 503):
            desafio = ' com um desafio da Cloudflare' if p.cabecalhos.get('cf-mitigated') else ''
            self.anota('O9', url, f'Respondeu {p.status}{desafio} a este script. Se foi o firewall ou a CDN, confira nos eventos '
                                  'de segurança se os robôs de busca passam.', 'AVISO')
            return
        if p.status != 200:
            origem = 'sitemap' if em_mapa else f'{self.linkadas.get(url, 0)} link(s) interno(s)'
            self.anota('O3', url, f'Responde {p.status} e ainda aparece em: {origem}.')
            return
        if not p.leitor:
            return
        L, diretivas = p.leitor, p.robots()
        if p.noindex():
            if em_mapa:
                self.anota('P14', url, 'Está no sitemap, mas tem noindex.')
            regras, _ = regras_de(self.grupos, 'Googlebot')
            if not permitido(regras, urlsplit(url).path):
                self.anota('P14', url, 'noindex em página bloqueada no robots.txt: o buscador nunca lê o noindex.')
            return
        if em_mapa:
            regras, _ = regras_de(self.grupos, 'Googlebot')
            if not permitido(regras, urlsplit(url).path):
                self.anota('P15', url, 'Está no sitemap, mas bloqueada no robots.txt.')

        # head
        depois = [n for n, l in (('canonical', L.rel('canonical')), ('hreflang', [x for x in L.links if x['hreflang']]),
                                 ('title', L.titulos), ('meta robots', L.meta('robots')), ('description', L.meta('description')))
                  if any(not x['no_head'] for x in l)]
        if L.fim_do_head and depois:
            self.anota('P17', url, f'<{L.fim_do_head}> dentro do <head> encerra o head; ficam no corpo: {", ".join(depois)}. '
                                   'O Google ignora canonical e hreflang fora do head.')
        elif L.noscript_no_head:
            self.anota('P17', url, f'<noscript> no <head> contém <{L.noscript_no_head}>; mova para o corpo.', 'AVISO')
        if len(p.corpo) > LIMITE_GOOGLEBOT:
            self.anota('O8', url, f'HTML com {len(p.corpo) / 1048576:.1f} MB; o Googlebot só lê os primeiros 2 MB.')

        # canonical
        canon = L.rel('canonical')
        no_head = [c for c in canon if c['no_head']]
        if not canon:
            self.anota('O10', url, 'Sem rel=canonical.')
        elif len({c['href'] for c in canon}) > 1:
            self.anota('O10', url, 'Mais de um canonical diferente.')
        pelo_cabecalho = re.search(r'<([^>]+)>\s*;[^,]*rel="?canonical', p.cabecalhos.get('link', ''), re.I)
        if pelo_cabecalho and canon and urljoin(url, pelo_cabecalho.group(1)) != urljoin(url, canon[0]['href']):
            self.anota('O10', url, f'O cabeçalho Link diz canonical {pelo_cabecalho.group(1)}, diferente do HTML.')
        for c in no_head[:1] or canon[:1]:
            if not c['href'].startswith(('http://', 'https://')):
                self.anota('O10', url, f'Canonical relativo ({c["href"]}); use a URL absoluta.')
            alvo = limpa(urljoin(url, c['href']))
            if alvo != url:
                q = self.paginas.get(alvo)
                if q and q.leitor and L.lang and q.leitor.lang and L.lang[:2] != q.leitor.lang[:2]:
                    self.anota('P14', url, f'Canonical aponta para a versão em outro idioma ({alvo}); cada idioma tem o seu.')
                elif self.interna(alvo) and any(x['hreflang'] and limpa(urljoin(alvo, x['href'])) == url
                                                for x in (q.leitor.links if q and q.leitor else [])):
                    self.anota('P14', url, f'Canonical aponta para {alvo}, que lista esta página como tradução; '
                                           'cada idioma usa o próprio canonical.')
                elif em_mapa:
                    self.anota('P14', url, f'Está no sitemap, mas o canonical aponta para {alvo}.')
                if q is not None and (q.status != 200 or getattr(q, 'saltos', []) or q.noindex()):
                    self.anota('P14', url, f'Canonical aponta para URL que não responde 200 indexável: {alvo}')

        # hreflang
        alts = {x['hreflang'].lower(): limpa(urljoin(url, x['href'])) for x in L.links if x['hreflang']}
        for cod in alts:
            if not re.fullmatch(r'x-default|[a-z]{2,3}(-[a-z]{4})?(-([a-z]{2}|\d{3}))?', cod) or cod.endswith('-uk'):
                self.anota('O12', url, f'Código de hreflang inválido: {cod} (use idioma-REGIÃO, como pt-BR ou en-GB).')
        if alts:
            if url not in alts.values():
                self.anota('O12', url, 'hreflang sem a própria página na lista.')
            if 'x-default' not in alts:
                self.anota('O12', url, 'hreflang sem x-default.', 'AVISO')
            for cod, alvo in alts.items():
                q = self.paginas.get(alvo)
                if q is None or alvo == url:
                    continue
                volta = {limpa(urljoin(alvo, x['href'])) for x in q.leitor.links if x['hreflang']} if q.leitor else set()
                if url not in volta:
                    self.anota('O12', url, f'hreflang {cod} sem retorno: {alvo} não lista esta página.')
        if not L.lang:
            self.anota('O12', url, '<html> sem atributo lang.', 'AVISO')
        else:
            certo = idioma_provavel(L.visivel())
            if certo and certo != L.lang[:2].lower():
                self.anota('O12', url, f'lang="{L.lang}", mas o texto parece estar em {certo}.')

        # título, description, cabeçalhos
        titulos = [t for t in L.titulos if t['texto']]
        if not titulos:
            self.anota('O24', url, 'Sem <title>.')
        else:
            t = titulos[0]['texto']
            if t.lower() in TITULOS_VAZIOS:
                self.anota('O24', url, f'<title> genérico: "{t}".')
            elif len(t) > 65:
                self.anota('S1', url, f'Title com {len(t)} caracteres; costuma ser cortado perto de 60. Ponha o principal no começo.', 'SUGESTAO')
        desc = [m['conteudo'].strip() for m in L.meta('description') if m['conteudo'].strip()]
        if not desc:
            self.anota('O25', url, 'Sem meta description.')
        elif not 70 <= len(desc[0]) <= 170:
            self.anota('S2', url, f'Description com {len(desc[0])} caracteres; o habitual é 120 a 160.', 'SUGESTAO')
        h1 = [x for n, x in L.titulos_do_corpo if n == 1 and x]
        if not h1:
            self.anota('O20', url, 'Sem <h1> com texto.')
        elif len(h1) > 1:
            self.anota('S6', url, f'{len(h1)} elementos <h1>; o habitual e um.', 'SUGESTAO')
        anterior = 0
        for n, x in L.titulos_do_corpo:
            if anterior and n > anterior + 1:
                self.anota('O20', url, f'Cabeçalho pula de h{anterior} para h{n} ("{x[:40]}").', 'AVISO')
                break
            anterior = n

        # conteúdo no HTML
        palavras = len(L.visivel().split())
        if palavras < 30:
            self.anota('O2', url, f'Só {palavras} palavras no HTML sem JavaScript; se a página mostra mais, o conteúdo depende de JS.', 'AVISO')
        if not L.meta('viewport'):
            self.anota('O14', url, 'Sem meta viewport.')

        # links
        for tag, codigo in L.cliques:
            self.anota('O1', url, f'<{tag} onclick="{codigo}"> navega sem <a href>; o robô não segue.')
        for a in L.ancoras:
            href = (a['href'] or '').strip()
            if href.startswith('#/') or '/#/' in href or href.startswith('#!'):
                self.anota('P20', url, f'Rota em fragmento ({href}); o Google não indexa. Use a History API com <a href>.')
            texto = re.sub(r'\s+', ' ', ' '.join(a['texto'])).strip().lower() or a['rotulo'].lower()
            if href and not href.startswith('#') and texto.strip(' .:»>→') in ANCORAS_VAGAS:
                self.anota('O1', url, f'Texto de link vago ("{texto}") para {href}.')

        # imagens
        conteudo = [i for i in L.imagens if not (i['largura'] in ('0', '1') or i['altura'] in ('0', '1') or i['no_head'])]
        sem_alt = [i['src'] for i in conteudo if i['alt'] is None]
        if sem_alt:
            self.anota('O26', url, f'{len(sem_alt)} imagem(ns) sem atributo alt: {", ".join(sem_alt[:3])}')
        sem_medida = [i['src'] for i in conteudo if not (i['largura'] and i['altura']) and 'aspect-ratio' not in i['estilo']]
        if sem_medida:
            self.anota('P18', url, f'{len(sem_medida)} imagem(ns) sem width/height (causa salto de layout): {", ".join(sem_medida[:3])}', 'AVISO')
        if conteudo and conteudo[0]['loading'] == 'lazy':
            self.anota('P18', url, f'A primeira imagem ({conteudo[0]["src"]}) usa loading="lazy"; se for a do topo, atrasa o LCP.')
        for i in conteudo:
            if re.search(r'(^|/)(img|image|dsc|screenshot|captura)[-_ ]?\d*[\w-]{0,6}\.\w+$', i['src'], re.I):
                self.anota('O26', url, f'Nome de arquivo genérico: {i["src"]}', 'AVISO')
                break

        # diretivas que escondem
        for d in sorted(diretivas):
            if d in ('noarchive', 'nocache'):
                self.anota('P21', url, f'"{d}" tira conteúdo do Copilot; a partir de 01/03/2027 o Bing deixa de ler essa regra '
                                       '(use ai-grounding / ai-training).', 'AVISO')
            elif d in ('nosnippet', 'max-snippet:0'):
                self.anota('P21', url, f'"{d}" impede trechos e a presença em AI Overviews e AI Mode.', 'AVISO')

        self.estruturados(url, L)
        self.javascript(url, L)
        self.extras(url, L)

    def estruturados(self, url, L):
        visivel = L.visivel()
        tipos_vistos = set()
        for bruto in L.jsonld:
            try:
                dado = json.loads(bruto)
            except ValueError as e:
                self.anota('O28', url, f'JSON-LD inválido: {e}')
                continue
            for no in nos(dado):
                tipos = no.get('@type')
                tipos = tipos if isinstance(tipos, list) else [tipos]
                for t in filter(None, tipos):
                    tipos_vistos.add(t)
                    if t in TIPOS_SEM_RESULTADO:
                        self.anota('P16', url, f'{t}: {TIPOS_SEM_RESULTADO[t]}. Não espere resultado especial.', 'INFO')
                    if t == 'FAQPage':
                        for q in no.get('mainEntity') or []:
                            nome = (q or {}).get('name', '') if isinstance(q, dict) else ''
                            if nome and nome.lower() not in visivel.lower():
                                self.anota('P10', url, f'Pergunta marcada que não aparece na página: "{nome}".')
                nota = no.get('aggregateRating')
                if isinstance(nota, dict):
                    valor = str(nota.get('ratingValue', ''))
                    if valor and valor not in visivel and valor.replace('.', ',') not in visivel:
                        self.anota('P10', url, f'aggregateRating {valor} no JSON-LD, mas a nota não aparece na página.')
                    if set(filter(None, tipos)) & {'Article', 'BlogPosting', 'NewsArticle', 'WebSite', 'Person'}:
                        self.anota('P10', url, f'aggregateRating em {tipos[0]}: confira se o tipo aceita avaliação na documentação '
                                               'do Google (review-snippet); artigo, pessoa e site não costumam aceitar.', 'AVISO')
                for campo in ('datePublished', 'dateModified'):
                    q = le_data(str(no.get(campo, ''))) if no.get(campo) else None
                    if no.get(campo) and q is None:
                        self.anota('O22', url, f'{campo} fora do ISO 8601: {no[campo]}')
                    elif q and not data_visivel(q, visivel, L.tempos):
                        self.anota('P11' if campo == 'dateModified' else 'O22', url,
                                   f'{campo} {str(no[campo])[:10]} no JSON-LD não aparece na página.', 'AVISO')
                autor = no.get('author')
                for a in autor if isinstance(autor, list) else [autor]:
                    if isinstance(a, dict) and a.get('name') and not (a.get('url') or a.get('sameAs') or a.get('@id')):
                        self.anota('O21', url, f'Autor "{a["name"]}" sem url para a página de autoria.', 'AVISO')
        self.tipos = getattr(self, 'tipos', {})
        self.tipos[url] = tipos_vistos

    def javascript(self, url, L):
        codigo = '\n'.join(L.scripts)
        if re.search(r'replaceState\([^)]*location\.pathname', codigo) and 'location.hash' not in codigo:
            self.anota('P20', url, 'Script apaga o #fragmento da URL ao carregar; quebra os links "Leia mais" do Google.')
        if re.search(r'(^|[;{}\s])(window\.)?scrollTo\(\s*(0\s*,\s*0|\{\s*top:\s*0)', codigo):
            self.anota('P20', url, 'Script força a rolagem para o topo ao carregar.', 'AVISO')
        if re.search(r'popstate', codigo) and re.search(r'pushState', codigo) and re.search(r'popstate[\s\S]{0,200}pushState', codigo):
            self.anota('P9', url, 'pushState dentro de popstate: confira se o botão voltar funciona (sequestro do voltar é spam).', 'AVISO')

    def extras(self, url, L):
        og = {m['nome'] for m in L.metas if m['nome'].startswith('og:')}
        faltam = [x for x in ('og:title', 'og:description', 'og:image', 'og:url', 'og:type') if x not in og]
        if faltam:
            self.anota('S3', url, f'Open Graph incompleto: falta {", ".join(faltam)}.', 'SUGESTAO')
        for m in L.meta('og:image')[:1]:
            if m['conteudo'] and not m['conteudo'].startswith(('http://', 'https://')):
                self.anota('S3', url, f'og:image com endereço relativo ({m["conteudo"]}); redes sociais pedem URL absoluta.', 'SUGESTAO')
        if L.meta('keywords'):
            self.anota('P22', url, 'meta keywords não tem efeito no Google; pode remover.', 'INFO')
        if not L.meta('twitter:card'):
            self.anota('S3', url, 'Sem twitter:card.', 'SUGESTAO')
        if not any('max-image-preview:large' in m['conteudo'].lower() for m in L.meta('robots', 'googlebot')):
            self.anota('S4', url, 'Sem max-image-preview:large.', 'SUGESTAO')
        if url == self.base:
            icones = [l for l in L.links if set(l['rel']) & {'icon', 'apple-touch-icon', 'apple-touch-icon-precomposed'}]
            if not icones:
                self.anota('O27', url, 'Home sem <link rel="icon">.', 'AVISO')
            elif all(re.search(r'\.(svg|webp)(\?|$)', l['href'], re.I) for l in icones):
                self.anota('O27', url, 'Favicon só em SVG/WebP; ofereça também PNG ou ICO quadrado com 48x48 ou mais.')
            if 'WebSite' not in getattr(self, 'tipos', {}).get(url, set()):
                self.anota('O27', url, 'Home sem JSON-LD WebSite (nome do site).', 'AVISO')
            if not any('rss' in l['type'] or 'atom' in l['type'] for l in L.links):
                self.anota('S7', url, 'Sem feed RSS/Atom anunciado no <head>.', 'SUGESTAO')
        for i in L.imagens:
            if i['src'].startswith('http://'):
                self.anota('O15', url, f'Conteúdo misto: {i["src"]}')
                break

    def conjunto(self):
        ok = {u: p for u, p in self.paginas.items() if p.status == 200 and p.leitor and not p.noindex()
              and not getattr(p, 'saltos', [])}
        for codigo, rotulo, pega in (('O24', 'title', lambda L: L.titulos[0]['texto'] if L.titulos else ''),
                                     ('O25', 'description', lambda L: (L.meta('description') or [{'conteudo': ''}])[0]['conteudo'])):
            iguais = defaultdict(list)
            for u, p in ok.items():
                v = pega(p.leitor).strip().lower()
                if v:
                    iguais[v].append(u)
            for v, us in iguais.items():
                if len(us) > 1:
                    self.anota(codigo, us[0], f'Mesmo {rotulo} em {len(us)} páginas: {", ".join(us[1:4])}')
        if not self.truncado:
            for u in self.no_sitemap:
                if u in ok and u != self.base and not self.linkadas.get(u):
                    self.anota('O1', u, 'Página órfã: está no sitemap, mas nenhum link interno aponta para ela.')
            if self.no_sitemap:
                for u in ok:
                    if u not in self.no_sitemap and limpa(urljoin(u, (ok[u].leitor.rel('canonical') or [{'href': u}])[0]['href'])) == u:
                        self.anota('O6', u, 'Página indexável fora do sitemap.', 'AVISO')

    def roda(self):
        self.robots_txt()
        self.sitemaps()
        self.percorre()
        for url, p in list(self.paginas.items()):
            self.pagina(url, p)
        self.conjunto()
        if self.f.no_ar:
            self.rede()
        else:
            self.nao_visto.append('status HTTP, redirecionamentos, soft 404, cabeçalhos e CDN (rode de novo com o site no ar)')
        self.nao_visto += ['posição, indexação e citações (Search Console e Bing Webmaster Tools)',
                           'Core Web Vitals (PageSpeed Insights, CrUX ou Search Console)',
                           'se o firewall/CDN desafia os robôs reais (logs e eventos de segurança)',
                           'qualidade, originalidade e veracidade do texto (leitura humana)']


# --------------------------------------------------------------------------- utilidades

def nos(dado):
    """Percorre todos os objetos de um JSON-LD, inclusive @graph e aninhados."""
    if isinstance(dado, list):
        for x in dado:
            yield from nos(x)
    elif isinstance(dado, dict):
        yield dado
        for v in dado.values():
            if isinstance(v, (dict, list)):
                yield from nos(v)


def le_data(texto):
    t = texto.strip().replace('Z', '+00:00')
    if re.fullmatch(r'\d{4}(-\d{2})?', t):
        t = (t + '-01-01')[:10] if len(t) == 4 else t + '-01'
    try:
        d = datetime.fromisoformat(t)
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def data_visivel(d, texto, tempos):
    if any(t[:10] == d.strftime('%Y-%m-%d') for t in tempos):
        return True
    baixo = texto.lower()
    pt, en = MESES_PT[d.month - 1], MESES_EN[d.month - 1]
    formas = [d.strftime('%Y-%m-%d'), d.strftime('%d/%m/%Y'), f'{d.day}/{d.month}/{d.year}', d.strftime('%m/%d/%Y'),
              d.strftime('%d.%m.%Y')]
    if any(f in baixo for f in formas):
        return True
    a, dia = d.year, f'0?{d.day}'
    padroes = [rf'\b{dia}º?\s+(de\s+)?({pt}|{pt[:3]}\.?)\s+(de\s+)?{a}', rf'\b({en}|{en[:3]}\.?)\s+{dia}(st|nd|rd|th)?,?\s+{a}',
               rf'\b{dia}\s+({en}|{en[:3]}\.?),?\s+{a}']
    return any(re.search(x, baixo) for x in padroes)


PALAVRAS = {
    'pt': {'que', 'não', 'uma', 'para', 'com', 'os', 'em', 'é', 'por', 'mais', 'dos', 'das', 'quando', 'você', 'são', 'ao'},
    'en': {'the', 'and', 'of', 'to', 'is', 'that', 'in', 'for', 'it', 'with', 'when', 'you', 'are', 'on', 'this', 'every'},
    'es': {'que', 'los', 'las', 'el', 'una', 'para', 'con', 'por', 'más', 'cuando', 'del', 'es', 'y', 'en', 'usted', 'está'},
}


def idioma_provavel(texto):
    ps = re.findall(r"[a-zà-ÿ]+", texto.lower())
    if len(ps) < 12:
        return None
    notas = {k: sum(1 for p in ps if p in v) for k, v in PALAVRAS.items()}
    ordem = sorted(notas.items(), key=lambda x: -x[1])
    return ordem[0][0] if ordem[0][1] >= 4 and ordem[0][1] >= 2 * max(1, ordem[1][1]) else None


def relatorio(a):
    grupos = [('PROBLEMA', 'PROBLEMAS (regras O e P)'), ('AVISO', 'CONFERIR'), ('SUGESTAO', 'SUGESTÕES'), ('INFO', 'INFORMAÇÃO')]
    print(f'Auditoria de {a.base}: {len(a.paginas)} página(s) lida(s), {len(a.no_sitemap)} no sitemap'
          + (' (limite atingido; use --max)' if a.truncado else ''))
    for tipo, titulo in grupos:
        juntos = defaultdict(list)
        for x in a.achados:
            if x['tipo'] == tipo:
                juntos[(x['codigo'], x['texto'])].append(x['onde'])
        print(f'\n{titulo}: {sum(len(v) for v in juntos.values())}')
        chave = lambda k: (k[0][0], int(re.sub(r'\D', '', k[0]) or 0))
        for (codigo, texto), onde in sorted(juntos.items(), key=lambda i: chave(i[0])):
            lugar = onde[0] if len(onde) == 1 else f'{onde[0]} e mais {len(onde) - 1}'
            print(f'  [{codigo}] {texto}\n        em {lugar}')
    if getattr(a, 'tabela_robos', None):
        print('\nROBÔS NO robots.txt (raiz do site)')
        for tipo in ROBOS:
            itens = [f'{n}: {"livre" if ok else "BLOQUEADO"}' for n, (t, ok) in a.tabela_robos.items() if t == tipo]
            print(f'  {tipo}: ' + ', '.join(itens))
    print('\nNÃO DÁ PARA SABER POR AQUI')
    for n in a.nao_visto:
        print('  -', n)


def main():
    for saida in (sys.stdout, sys.stderr):
        saida.reconfigure(errors='replace')          # terminal sem UTF-8 não derruba o relatório
    ap = argparse.ArgumentParser(description='Confere as regras O, P e S da skill seo-geo-completo.')
    ap.add_argument('url', nargs='?', help='endereco da home, com https://')
    ap.add_argument('--pasta', help='pasta com o HTML gerado (dist, out, build)')
    ap.add_argument('--base', help='endereco final do site, usado com --pasta')
    ap.add_argument('--max', type=int, default=60, help='máximo de páginas (padrão 60)')
    ap.add_argument('--pausa', type=float, default=0.2, help='segundos entre pedidos (padrão 0.2)')
    ap.add_argument('--json', help='grava os achados em um arquivo JSON')
    o = ap.parse_args()
    base = o.base or o.url
    if not base or not base.startswith(('http://', 'https://')) or (o.pasta and not o.base):
        ap.error('informe a URL com https://, ou --pasta junto com --base https://...')
    partes = urlsplit(base)
    base = f'{partes.scheme}://{partes.netloc}{partes.path or "/"}'
    fonte = Pasta(base, o.pasta) if o.pasta else Rede(base, o.pausa)
    casa = fonte.busca(base)
    if casa.status == 0 or (o.pasta and casa.status != 200):
        print(f'Não consegui abrir {base}: {casa.erro or "index.html não encontrado"}', file=sys.stderr)
        return 2
    if fonte.no_ar and casa.saltos:
        novo = urlsplit(casa.final)
        base = f'{novo.scheme}://{novo.netloc}{novo.path or "/"}'
        fonte.base = base
    a = Auditoria(fonte, base, o.max)
    a.roda()
    relatorio(a)
    if o.json:
        with open(o.json, 'w', encoding='utf-8') as f:
            json.dump({'base': a.base, 'paginas': list(a.paginas), 'achados': a.achados,
                       'robos': getattr(a, 'tabela_robos', {}), 'nao_verificado': a.nao_visto}, f, ensure_ascii=False, indent=1)
    return 1 if any(x['tipo'] == 'PROBLEMA' for x in a.achados) else 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except BrokenPipeError:                      # relatório cortado por "| head"
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        sys.exit(1)
