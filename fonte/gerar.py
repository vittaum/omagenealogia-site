"""Gera o site da OMA Genealogia.

Uso:
  python3 fonte/gerar.py site   <pasta>   # páginas com endereços limpos (/servicos/), para o GitHub Pages
  python3 fonte/gerar.py previa <pasta>   # mesmas páginas com links para index.html, para ver sem servidor

Os textos ficam em paginas.py; topo, rodapé, botões e grafismos em componentes.py.
O estilo, o script, as fontes e as imagens ficam na pasta assets/ do site.
"""
import json
import os
import shutil
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from componentes import Link, documento, DOMINIO, WHATS  # noqa: E402
import paginas  # noqa: E402

ATUALIZADO = '2026-11-27'
CAMINHOS = {'inicio': '', 'nao_encontrada': '404'}

ORGANIZACAO = {
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "name": "OMA Genealogia",
    "description": "Pesquisa genealógica, documentos e memória de família. Atendimento online para todo o Brasil.",
    "url": DOMINIO + "/",
    "logo": DOMINIO + "/assets/img/favicon.png",
    "image": DOMINIO + "/assets/img/og.jpg",
    "telephone": "+55 42 99124-3804",
    "email": "contato@omagenealogia.com.br",
    "areaServed": "BR",
    "address": {"@type": "PostalAddress", "addressLocality": "Guarapuava", "addressRegion": "PR", "addressCountry": "BR"},
    "sameAs": ["https://www.instagram.com/omagenealogia/"],
    "slogan": "Toda história merece ser lembrada.",
}


def caminho_de(func):
    return CAMINHOS.get(func.__name__, func.__name__.replace('_', '-'))


def gerar(modo, raiz, assets=None):
    os.makedirs(raiz, exist_ok=True)
    if assets and os.path.abspath(assets) != os.path.abspath(os.path.join(raiz, 'assets')):
        destino_assets = os.path.join(raiz, 'assets')
        if os.path.exists(destino_assets):
            shutil.rmtree(destino_assets)
        shutil.copytree(assets, destino_assets)
    urls = []
    for func in paginas.PAGINAS:
        cam = caminho_de(func)
        L = Link(modo, cam)
        p = func(L)
        assert p['caminho'] == cam, (func.__name__, p['caminho'])
        json_ld = p.get('json_ld', '')
        if cam == '':
            json_ld = '<script type="application/ld+json">' + json.dumps(ORGANIZACAO, ensure_ascii=False) + '</script>' + json_ld
        html = documento(L, caminho=cam, titulo=p['titulo'], descricao=p['descricao'], corpo=p['corpo'],
                         atual=p['atual'], json_ld=json_ld)
        html = '\n'.join(linha.rstrip() for linha in html.splitlines() if linha.strip()) + '\n'
        if cam == '404':
            arquivo = os.path.join(raiz, '404.html')
        elif cam == '':
            arquivo = os.path.join(raiz, 'index.html')
        else:
            os.makedirs(os.path.join(raiz, cam), exist_ok=True)
            arquivo = os.path.join(raiz, cam, 'index.html')
        with open(arquivo, 'w', encoding='utf-8') as f:
            f.write(html)
        if cam != '404':
            urls.append(cam)
    if modo == 'site':
        itens = ''.join(f'<url><loc>{DOMINIO}/{(u + "/") if u else ""}</loc><lastmod>{ATUALIZADO}</lastmod></url>' for u in urls)
        with open(os.path.join(raiz, 'sitemap.xml'), 'w', encoding='utf-8') as f:
            f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + itens + '</urlset>\n')
        with open(os.path.join(raiz, 'robots.txt'), 'w', encoding='utf-8') as f:
            f.write(f'User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n')
    return urls


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('site', 'previa'):
        print(__doc__)
        sys.exit(1)
    modo, raiz = sys.argv[1], sys.argv[2]
    assets = sys.argv[3] if len(sys.argv) > 3 else None
    feitas = gerar(modo, raiz, assets)
    print(f'{len(feitas) + 1} páginas geradas em {raiz} ({modo})')
