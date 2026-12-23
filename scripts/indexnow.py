#!/usr/bin/env python3
"""Avisa os buscadores do IndexNow só sobre o que mudou entre dois sitemaps (regras O7 e P12).

Criar a chave:   python3 scripts/indexnow.py --gerar-chave public
Conferir:        python3 scripts/indexnow.py --antes sitemap-anterior.xml --depois dist/sitemap.xml --chave CHAVE
Enviar:          o mesmo comando com --enviar, depois do deploy

--antes e --depois aceitam arquivo local ou URL. Guarde o sitemap publicado antes de cada deploy:
ele é o "antes" do próximo. Sem --enviar, o script só mostra o que mandaria.
IndexNow avisa Bing, Yandex, Naver, Seznam, Yep e Amazon; o Google não participa e nada disso garante indexação.
"""
import argparse
import gzip
import json
import os
import re
import secrets
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict
from urllib.parse import urljoin, urlsplit

LOTE = 10000
RESPOSTAS = {
    200: 'recebido',
    202: 'recebido; a chave ainda está em validação',
    400: 'formato inválido',
    403: 'chave não encontrada ou diferente do arquivo publicado',
    422: 'URL de outro domínio ou chave fora do padrão',
    429: 'pedidos demais; espere antes de repetir',
}


def abre(origem):
    if origem.startswith(('http://', 'https://')):
        pedido = urllib.request.Request(origem, headers={'User-Agent': 'indexnow-sitemap/1.0'})
        with urllib.request.urlopen(pedido, timeout=30) as r:
            dados = r.read()
    else:
        with open(origem, 'rb') as f:
            dados = f.read()
    return gzip.decompress(dados) if dados[:2] == b'\x1f\x8b' else dados


def le_sitemap(origem, vistos=None):
    """Devolve {url: lastmod}, seguindo os arquivos de um índice de sitemaps."""
    vistos = vistos if vistos is not None else set()
    if origem in vistos:
        return {}
    vistos.add(origem)
    urls = {}
    for item in ET.fromstring(abre(origem)):
        campos = {c.tag.rsplit('}', 1)[-1]: (c.text or '').strip() for c in item}
        loc = campos.get('loc')
        if not loc:
            continue
        if item.tag.rsplit('}', 1)[-1] == 'sitemap':
            # Índice lido do disco: procura o arquivo filho ao lado dele.
            local = os.path.join(os.path.dirname(origem), os.path.basename(urlsplit(loc).path))
            remoto = origem.startswith(('http://', 'https://'))
            urls.update(le_sitemap(loc if remoto or not os.path.exists(local) else local, vistos))
        else:
            urls[loc] = campos.get('lastmod', '')
    return urls


def compara(antes, depois):
    novas = [u for u in depois if u not in antes]
    removidas = [u for u in antes if u not in depois]
    alteradas = [u for u in depois if u in antes and depois[u] != antes[u]]
    return novas, alteradas, removidas


def envia(urls, chave, local_da_chave, destino):
    """Um pedido por domínio, com até 10.000 URLs. Devolve True se tudo foi aceito."""
    por_dominio = defaultdict(list)
    for u in urls:
        por_dominio[urlsplit(u).netloc].append(u)
    tudo_certo = True
    for dominio, lista in por_dominio.items():
        for i in range(0, len(lista), LOTE):
            corpo = {'host': dominio, 'key': chave, 'urlList': lista[i:i + LOTE]}
            if local_da_chave:
                corpo['keyLocation'] = local_da_chave
            pedido = urllib.request.Request(destino, json.dumps(corpo).encode(), method='POST',
                                            headers={'Content-Type': 'application/json; charset=utf-8'})
            try:
                with urllib.request.urlopen(pedido, timeout=30) as r:
                    status = r.status
            except urllib.error.HTTPError as e:
                status = e.code
            tudo_certo &= status in (200, 202)
            print(f'{dominio}: {len(corpo["urlList"])} URL(s), resposta {status} ({RESPOSTAS.get(status, "inesperada")})')
    return tudo_certo


def main():
    ap = argparse.ArgumentParser(description='IndexNow só para o que mudou no sitemap.')
    ap.add_argument('--gerar-chave', metavar='PASTA', help='cria a chave e grava CHAVE.txt na pasta pública do site')
    ap.add_argument('--antes', help='sitemap que estava no ar')
    ap.add_argument('--depois', help='sitemap novo')
    ap.add_argument('--chave', help='chave publicada em https://dominio/CHAVE.txt')
    ap.add_argument('--local-da-chave', help='URL do arquivo da chave, se ele não estiver na raiz')
    ap.add_argument('--primeira-vez', action='store_true', help='não há sitemap anterior: manda todas as URLs uma única vez')
    ap.add_argument('--todas-mudaram', action='store_true', help='confirma que todas as páginas mudaram de verdade')
    ap.add_argument('--enviar', action='store_true', help='envia de verdade; sem isto, só mostra')
    ap.add_argument('--destino', default='https://api.indexnow.org/indexnow', help=argparse.SUPPRESS)
    o = ap.parse_args()

    if o.gerar_chave:
        chave = secrets.token_hex(16)
        caminho = os.path.join(o.gerar_chave, chave + '.txt')
        with open(caminho, 'x', encoding='ascii') as f:
            f.write(chave)
        print(f'Chave: {chave}\nArquivo: {caminho}\nEle precisa responder 200 em https://SEU-DOMINIO/{chave}.txt')
        return 0

    if not o.depois or not o.chave or not (o.antes or o.primeira_vez):
        ap.error('use --depois e --chave, junto com --antes (ou --primeira-vez)')
    if not re.fullmatch(r'[A-Za-z0-9-]{8,128}', o.chave):
        ap.error('a chave tem de 8 a 128 letras, números ou hífens')
    try:
        depois = le_sitemap(o.depois)
        antes = le_sitemap(o.antes) if o.antes else {}
    except (OSError, ET.ParseError) as e:
        print(f'Não consegui ler o sitemap: {e}', file=sys.stderr)
        return 2
    if not depois:
        print('O sitemap novo está vazio; não vou avisar que tudo foi removido.', file=sys.stderr)
        return 2

    novas, alteradas, removidas = compara(antes, depois)
    for nome, lista in (('novas', novas), ('alteradas', alteradas), ('removidas', removidas)):
        print(f'{nome}: {len(lista)}')
        for u in lista[:20]:
            print('  ', u)
        if len(lista) > 20:
            print(f'   ... e mais {len(lista) - 20}')
    sem_data = sum(1 for u in depois if u in antes and not depois[u])
    if sem_data:
        print(f'{sem_data} URL(s) sem lastmod: não dá para saber se mudaram, então ficam de fora.')
    if antes and len(depois) > 3 and len(alteradas) == len([u for u in depois if u in antes]):
        print('ATENÇÃO: todas as páginas aparecem como alteradas. O lastmod parece ser a hora do build (P11); corrija antes de enviar.')
        print('Se todas mudaram mesmo, repita com --todas-mudaram.')
        if o.enviar and not o.todas_mudaram:
            return 1
    urls = novas + alteradas + removidas
    if not urls:
        print('Nada mudou; nada a enviar.')
        return 0
    if not o.enviar:
        print('Simulação. Acrescente --enviar para avisar os buscadores.')
        return 0
    return 0 if envia(urls, o.chave, o.local_da_chave, o.destino) else 1


if __name__ == '__main__':
    sys.exit(main())
