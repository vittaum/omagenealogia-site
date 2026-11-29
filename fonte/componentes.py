"""Peças comuns do site da OMA: links, botões, grafismos, topo e rodapé."""
from urllib.parse import quote
from html import escape

WHATS = '5542991243804'
DOMINIO = 'https://omagenealogia.com.br'

# Mensagens que chegam no WhatsApp (tom equilibrado: um emoji na saudação, um no fim)
MSG = {
    'geral': 'Olá, OMA! 👋\nVim pelo site e quero saber mais sobre a história da minha família. Podemos conversar? 🌳',
    'consulta': 'Olá, OMA! 👋\nVim pelo site e quero agendar uma consulta de viabilidade. Podemos conversar? 🌳',
    'pesquisa': 'Olá, OMA! 👋\nVim pelo site e quero descobrir a origem da minha família. Podemos conversar? 🌳',
    'documentacao': 'Olá, OMA! 👋\nVim pelo site e preciso de ajuda com certidões e documentos da minha família. Podemos conversar? 📜',
    'memoria': 'Olá, OMA! 👋\nVim pelo site e quero guardar a história de alguém da minha família. Podemos conversar? 🌳',
    'empresas': 'Olá, OMA! 👋\nVim pelo site e quero contar a história da nossa empresa familiar. Podemos conversar? 🌳',
    'vale': 'Olá, OMA! 👋\nVim pelo site e quero dar um vale-presente. Como funciona? 🎁',
}

def msg_vale(nome):
    return f'Olá, OMA! 👋\nVim pelo site e quero o vale {nome}. Como faço para comprar? 🎁'

def wa(msg):
    return f'https://wa.me/{WHATS}?text={quote(msg, safe="")}'


class Link:
    """Gera links relativos. modo 'site' usa pastas (/servicos/); modo 'previa' aponta para index.html."""
    def __init__(self, modo, pagina):
        self.modo = modo
        self.pagina = pagina  # '' para o início, 'servicos' etc., '404' para a página de erro
        prof = 0 if pagina in ('', '404') else pagina.count('/') + 1
        self.prefixo = '../' * prof

    def __call__(self, destino='', ancora=''):
        anc = f'#{ancora}' if ancora else ''
        if self.pagina == '404' and self.modo == 'site':
            return (f'/{destino}/' if destino else '/') + anc
        if self.modo == 'site':
            base = self.prefixo + (f'{destino}/' if destino else '')
            return (base or './') + anc
        return self.prefixo + (f'{destino}/index.html' if destino else 'index.html') + anc

    def asset(self, caminho):
        if self.pagina == '404' and self.modo == 'site':
            return f'/assets/{caminho}'
        return f'{self.prefixo}assets/{caminho}'


ICONE_CONVERSA = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" '
                  'd="M12 3.2c-5 0-9 3.5-9 7.9 0 2.3 1.1 4.3 2.8 5.8l-.7 3.9 4-2.1c.9.2 1.9.3 2.9.3 5 0 9-3.5 9-7.9S17 3.2 12 3.2z"/></svg>')


def botao_whats(msg_chave_ou_texto, rotulo, classe='botao'):
    msg = MSG.get(msg_chave_ou_texto, msg_chave_ou_texto)
    return f'<a class="{classe}" href="{escape(wa(msg))}" target="_blank" rel="noopener">{ICONE_CONVERSA}<span>{rotulo}</span></a>'


def foto(L, nome, alt, legenda='Imagem ilustrativa', classe='foto', carregar='lazy'):
    leg = f'<figcaption class="legenda">{legenda}</figcaption>' if legenda else ''
    return f'<figure class="{classe}">{imagem(L, nome, alt, carregar=carregar)}{leg}</figure>'


def capsula(linha, nome):
    return f'<span class="capsula cor-{linha}"><b>OMA</b> {nome}</span>'


# ---------- logo ----------
import os as _os
_larg, _alt, _d = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'logo_path.txt')).read().split('|', 2)
# a caixa inclui a sobra do O (de -1,3 a 71,3) para a letra não ser cortada
LOGO_SVG = f'<svg viewBox="0 -1.4 {_larg} {float(_alt) + 2.8:.1f}" aria-hidden="true" focusable="false"><path fill="currentColor" d="{_d}"/></svg>'


def assinatura_horizontal(L, rotulo='OMA Genealogia, página inicial'):
    return f'<a class="assinatura" href="{L()}" aria-label="{rotulo}">{LOGO_SVG}<span>Genealogia</span></a>'


# ---------- grafismos do manual (vetores de traço único) ----------
def arvore(cor_linha='#1B3659', cor_texto='#4E4E4E', fundo='#F2F2F2', titulo='Árvore genealógica com linhas retas: bisavós, avós e você'):
    return f'''<svg class="grafismo" viewBox="0 0 480 270" role="img" aria-label="{titulo}">
<g fill="none" stroke="{cor_linha}" stroke-width="1.5"><path d="M60 52 V82 H180 V52"/><path d="M120 82 V120"/><path d="M300 52 V82 H420 V52"/><path d="M360 82 V120"/><path d="M120 144 V174 H360 V144"/><path d="M240 174 V206"/></g>
<g fill="{fundo}" stroke="{cor_linha}" stroke-width="1.5"><rect x="48" y="28" width="24" height="24"/><rect x="168" y="28" width="24" height="24"/><rect x="288" y="28" width="24" height="24"/><rect x="408" y="28" width="24" height="24"/><rect x="108" y="120" width="24" height="24"/><rect x="348" y="120" width="24" height="24"/></g>
<rect x="228" y="206" width="24" height="24" fill="#B4924F"/>
<g fill="{cor_texto}" font-size="11" font-weight="500" letter-spacing="1.5"><text x="120" y="18" text-anchor="middle">BISAVÓS</text><text x="360" y="18" text-anchor="middle">BISAVÓS</text><text x="142" y="137">AVÔ</text><text x="338" y="137" text-anchor="end">AVÓ</text></g>
<text x="240" y="252" text-anchor="middle" fill="#B4924F" font-size="12" font-weight="700" letter-spacing="1.5">VOCÊ</text>
</svg>'''


def trajeto():
    return '''<svg class="grafismo" viewBox="0 0 960 360" role="img" aria-label="Linha tracejada ligando Klein-Lafferde, na Alemanha, a Lagoa Seca, em Guarapuava, sobre um mapa abstrato" preserveAspectRatio="xMidYMid meet">
<g fill="none" stroke="#2A3F5F" stroke-width="1"><path d="M0 60 Q480 20 960 60"/><path d="M0 140 Q480 105 960 140"/><path d="M0 220 Q480 195 960 220"/><path d="M0 300 Q480 280 960 300"/><path d="M150 0 Q110 180 150 360"/><path d="M380 0 Q365 180 380 360"/><path d="M600 0 Q615 180 600 360"/><path d="M830 0 Q870 180 830 360"/></g>
<path d="M800 80 C640 0 260 120 220 280" fill="none" stroke="#B4924F" stroke-width="2.5" stroke-dasharray="8 8"/>
<circle cx="800" cy="80" r="7" fill="#F2F2F2"/><circle cx="220" cy="280" r="7" fill="#F2F2F2"/><circle cx="220" cy="280" r="15" fill="none" stroke="#F2F2F2" stroke-width="1"/>
<text x="812" y="120" text-anchor="end" fill="#C9D3E0" font-size="15" font-weight="500" letter-spacing="2">KLEIN-LAFFERDE · ALEMANHA</text>
<text x="248" y="318" fill="#C9D3E0" font-size="15" font-weight="500" letter-spacing="2">LAGOA SECA · GUARAPUAVA</text>
</svg>'''


def carimbos(uid='c1', data_txt='21 · 11 · 2026', cor1='{cor1}', cor2='{cor2}'):
    return f'''<svg class="grafismo" viewBox="0 0 480 270" role="img" aria-label="Carimbo redondo de arquivo da OMA e carimbo retangular de história registrada">
<defs><path id="aro-{uid}" d="M150,135 m-90,0 a90,90 0 1,1 180,0 a90,90 0 1,1 -180,0"/></defs>
<g transform="rotate(-10 150 135)" opacity="0.92"><circle cx="150" cy="135" r="106" fill="none" stroke="{cor1}" stroke-width="3"/><circle cx="150" cy="135" r="74" fill="none" stroke="{cor1}" stroke-width="1.5"/>
<text fill="{cor1}" font-family="Roboto Mono, monospace" font-size="12.5" font-weight="500" letter-spacing="2"><textPath href="#aro-{uid}">ARQUIVO DE FAMÍLIA · OMA GENEALOGIA · GUARAPUAVA ·</textPath></text>
<text x="150" y="146" text-anchor="middle" fill="{cor1}" font-family="Halo Grotesk PT, sans-serif" font-size="40">OMA</text>
<text x="150" y="172" text-anchor="middle" fill="{cor1}" font-family="Roboto Mono, monospace" font-size="11" letter-spacing="1">Nº 0001</text></g>
<g transform="translate(345 150) rotate(7)" opacity="0.92"><rect x="-108" y="-56" width="216" height="112" rx="10" fill="none" stroke="{cor2}" stroke-width="3"/><rect x="-99" y="-47" width="198" height="94" rx="6" fill="none" stroke="{cor2}" stroke-width="1"/>
<text x="0" y="-12" text-anchor="middle" fill="{cor2}" font-family="Roboto Mono, monospace" font-size="20" font-weight="500" letter-spacing="2">HISTÓRIA</text>
<text x="0" y="14" text-anchor="middle" fill="{cor2}" font-family="Roboto Mono, monospace" font-size="20" font-weight="500" letter-spacing="2">REGISTRADA</text>
<text x="0" y="36" text-anchor="middle" fill="{cor2}" font-family="Roboto Mono, monospace" font-size="11" letter-spacing="2">{data_txt}</text></g>
</svg>'''


def anotacoes(cor_logo='#1B3659', cor_guia='#D9D9D9', cor_seta='#8A8A8A', cor_texto='#4E4E4E'):
    return f'''<svg class="grafismo" viewBox="0 0 480 270" role="img" aria-label="Logo OMA com anotações em fio fino: as lacunas das letras são o que a pesquisa encontra; os arcos, o tempo entre as gerações">
<g stroke="{cor_guia}" stroke-width="1"><path d="M120 0 V270"/><path d="M240 0 V270"/><path d="M360 0 V270"/><path d="M0 90 H480"/><path d="M0 180 H480"/></g>
<g transform="translate(140 104) scale(0.84)" fill="{cor_logo}"><path d="{_d}"/></g>
<g fill="none" stroke="{cor_seta}" stroke-width="1"><path d="M330 56 C372 60 384 82 352 108"/><path d="M346 104 L352 108 L354 100"/><path d="M132 196 C120 220 150 238 190 232"/><path d="M184 228 L190 232 L184 236"/></g>
<text x="468" y="40" text-anchor="end" fill="{cor_texto}" font-size="12">lacunas: o que a pesquisa encontra</text>
<text x="200" y="236" fill="{cor_texto}" font-size="12">arcos: o tempo entre as gerações</text>
</svg>'''


# ---------- versão 2: imagens com tamanho real, aberturas e painéis ----------
from PIL import Image as _Image
_ASSETS = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'assets')


def tamanho(nome):
    try:
        return _Image.open(_os.path.join(_ASSETS, 'img', nome + '.jpg')).size
    except OSError:
        return (1000, 1000)


def imagem(L, nome, alt, carregar='lazy', prioridade=False):
    w, h = tamanho(nome)
    fp = ' fetchpriority="high"' if prioridade else ''
    return (f'<picture><source srcset="{L.asset(f"img/{nome}.webp")}" type="image/webp">'
            f'<img src="{L.asset(f"img/{nome}.jpg")}" alt="{escape(alt)}" width="{w}" height="{h}" loading="{carregar}" decoding="async"{fp}></picture>')


def recorte(L, nome, alt, carregar='lazy', prioridade=False, classe=''):
    """Imagem recortada, sem fundo: WebP com transparência e PNG de reserva."""
    try:
        w, h = _Image.open(_os.path.join(_ASSETS, 'img', nome + '.webp')).size
    except OSError:
        w, h = (1000, 1000)
    fp = ' fetchpriority="high"' if prioridade else ''
    cl = f' class="{classe}"' if classe else ''
    return (f'<picture{cl}><source srcset="{L.asset(f"img/{nome}.webp")}" type="image/webp">'
            f'<img src="{L.asset(f"img/{nome}.png")}" alt="{escape(alt)}" width="{w}" height="{h}" loading="{carregar}" decoding="async"{fp}></picture>')


ICONES = {
    'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    'pasta': '<path d="M3 6h7l2 2h9v11H3z"/><path d="M9 13.5l2 2 4-4"/>',
    'globo': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3.2 3.6 3.2 14.4 0 18M12 3c-3.2 3.6-3.2 14.4 0 18"/>',
    'lupa': '<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/>',
    'calendario': '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
    'preco': '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
    'tela': '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M8 20h8M12 16v4"/>',
    'gente': '<circle cx="9" cy="8" r="3.5"/><path d="M3 20c0-3.5 2.7-6 6-6s6 2.5 6 6"/><path d="M16 4.6a3.5 3.5 0 010 6.8M18 14.2c1.9.7 3 2.7 3 5.8"/>',
    'seta': '<path d="M5 12h14M13 6l6 6-6 6"/>',
}


def ico(nome):
    return f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONES[nome]}</svg>'


def heroi(L, *, titulo, variante='atlantico', topo='', abertura='', lead='', botoes='', imagem_nome=None, alt='',
          legenda='Imagem ilustrativa', lado='', extra='', tipo='objeto', classe_titulo='titulo', **_):
    """Abertura das páginas internas (versão 3): fundo claro, texto à esquerda e um bloco na cor da linha à direita,
    com a entrega (objeto), uma pessoa recortada (recorte), uma foto (foto) ou um desenho (lado)."""
    texto = [topo] if topo else []
    if abertura:
        texto.append(f'<p class="abertura">{abertura}</p>')
    texto.append(f'<h1 class="{classe_titulo}">{titulo}</h1>')
    if extra:
        texto.append(extra)
    if lead:
        texto.append(f'<p class="abre__lead">{lead}</p>')
    if botoes:
        texto.append(f'<div class="botoes">{botoes}</div>')
    bloco = ''
    if imagem_nome:
        if tipo == 'foto':
            midia = f'<div class="abre__foto">{imagem(L, imagem_nome, alt, carregar="eager", prioridade=True)}</div>'
        else:
            midia = recorte(L, imagem_nome, alt, carregar='eager', prioridade=True, classe=f'abre__{tipo}')
        leg = f'<span class="abre__legenda">{legenda}</span>' if legenda else ''
        bloco = f'<div class="abre__bloco abre__bloco--{tipo}">{midia}{leg}</div>'
    elif lado:
        bloco = f'<div class="abre__bloco abre__bloco--lado">{lado}</div>'
    classes = f'abre abre--{variante}' + ('' if bloco else ' abre--simples')
    return f'''<section class="{classes}">
  <div class="caixa abre__grade">
    <div class="abre__texto">{''.join(texto)}</div>
    {bloco}
  </div>
</section>'''


# ---------- topo e rodapé ----------
NAV = [
    ('servicos', 'Serviços'),
    ('vale-presente', 'Vale-presente'),
    ('como-funciona', 'Como funciona'),
    ('sobre', 'Sobre'),
    ('duvidas', 'Dúvidas'),
    ('contato', 'Contato'),
]
LINHAS = {'pesquisa', 'documentacao', 'memoria', 'empresas'}


def topo(L, atual, escuro=False):
    itens = []
    for dest, nome in NAV:
        ativo = dest == atual or (dest == 'servicos' and atual in LINHAS)
        cur = ' aria-current="page"' if ativo else ''
        itens.append(f'<li><a href="{L(dest)}"{cur}>{nome}</a></li>')
    natal = (f'<div class="faixa-natal" data-ate="2026-12-24"><div class="caixa"><p><strong>Natal 2026:</strong> dê de presente a história da família. '
             f'Vales a partir de R$ 100, pedidos até 23/12.</p><a href="{L("vale-presente")}">Ver os vales</a></div></div>') if atual != 'vale-presente' else ''
    return f'''<a class="pular" href="#conteudo">Pular para o conteúdo</a>
{natal}
<header class="topo{' topo--escuro' if escuro else ''}">
  <div class="caixa topo__barra">
    {assinatura_horizontal(L)}
    <button class="abrir-menu" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
    <nav class="menu" id="menu" aria-label="Principal">
      <ul>{''.join(itens)}</ul>
      {botao_whats('geral', 'Fale com a gente', 'botao botao--pequeno')}
    </nav>
  </div>
</header>'''


def rodape(L):
    return f'''<footer class="rodape">
  <div class="caixa">
    <div class="rodape__grade">
      <div class="rodape__marca">
        {assinatura_horizontal(L)}
        <p class="rodape__frase">Toda história merece ser lembrada.</p>
        <p class="pequeno">Pesquisa genealógica, documentos e memória de família. Atendimento online para todo o Brasil, a partir de Guarapuava (PR).</p>
      </div>
      <nav aria-label="Serviços">
        <h2>Serviços</h2>
        <ul>
          <li><a href="{L('pesquisa')}">OMA Pesquisa</a></li>
          <li><a href="{L('documentacao')}">OMA Documentação</a></li>
          <li><a href="{L('memoria')}">OMA Memória</a></li>
          <li><a href="{L('empresas')}">OMA Empresas</a></li>
          <li><a href="{L('vale-presente')}">Vale-presente</a></li>
        </ul>
      </nav>
      <nav aria-label="A OMA">
        <h2>A OMA</h2>
        <ul>
          <li><a href="{L('como-funciona')}">Como funciona</a></li>
          <li><a href="{L('sobre')}">Sobre</a></li>
          <li><a href="{L('duvidas')}">Dúvidas</a></li>
          <li><a href="{L('contato')}">Contato</a></li>
          <li><a href="https://app.omagenealogia.com.br" target="_blank" rel="noopener">Portal do cliente</a></li>
        </ul>
      </nav>
      <div>
        <h2>Fale com a gente</h2>
        <ul>
          <li><a href="{escape(wa(MSG['geral']))}" target="_blank" rel="noopener">WhatsApp (42) 99124-3804</a></li>
          <li><a href="mailto:contato@omagenealogia.com.br">contato@omagenealogia.com.br</a></li>
          <li><a href="https://www.instagram.com/omagenealogia/" target="_blank" rel="noopener">Instagram @omagenealogia</a></li>
        </ul>
      </div>
    </div>
    <div class="rodape__fim">
      <p>OMA Genealogia · CNPJ 59.927.680/0001-36 · Guarapuava (PR). A OMA não presta serviço jurídico.</p>
      <p><a href="{L('privacidade')}">Política de privacidade</a> · <a href="{L('vale-presente', 'regras')}">Regras do vale-presente</a></p>
      <p>As fotos de pessoas neste site são imagens ilustrativas. Fonte Halo Grotesk, de liccibeam (CC BY 4.0), com acentos adicionados.</p>
    </div>
  </div>
</footer>'''


def carimbo_redondo(cor='#EBCDD2', texto='ARQUIVO DE FAMÍLIA · OMA GENEALOGIA · ', uid='chamada'):
    return f'''<svg class="carimbo" viewBox="0 0 200 200" aria-hidden="true" focusable="false"><defs><path id="aro-{uid}" d="M100,100 m-72,0 a72,72 0 1,1 144,0 a72,72 0 1,1 -144,0"/></defs>
<g transform="rotate(-14 100 100)"><circle cx="100" cy="100" r="90" fill="none" stroke="{cor}" stroke-width="3"/><circle cx="100" cy="100" r="56" fill="none" stroke="{cor}" stroke-width="1.4"/>
<text fill="{cor}" font-family="Roboto Mono, monospace" font-size="13" font-weight="500"><textPath href="#aro-{uid}" textLength="446" lengthAdjust="spacing">{texto}</textPath></text>
<g transform="translate(64.1 89.5) scale(0.3)" fill="{cor}"><path d="{_d}"/></g></g></svg>'''


def chamada_final(L, texto='Conte o que você sabe da sua família. A gente diz por onde começar.', msg='geral', rotulo='Fale com a gente no WhatsApp'):
    return f'''<section class="secao chamada" aria-label="Fale com a OMA">
  <div class="caixa chamada__grade">
    <div class="pilha pilha--larga">
      <p class="assinatura-frase">Toda história merece ser lembrada.</p>
      <p class="lead chamada__texto">{texto}</p>
      <div class="botoes">{botao_whats(msg, rotulo, 'botao botao--claro')}</div>
    </div>
    {carimbo_redondo()}
  </div>
</section>'''


def documento(L, *, caminho, titulo, descricao, corpo, atual, imagem_og='og.jpg', json_ld=''):
    canon = DOMINIO + ('/' + caminho + '/' if caminho not in ('', '404') else '/')
    tit = titulo if titulo.startswith('OMA Genealogia') else f'{titulo} · OMA Genealogia'
    robots = '<meta name="robots" content="noindex">' if caminho == '404' else ''
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(tit)}</title>
<meta name="description" content="{escape(descricao)}">
{robots}
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="OMA Genealogia">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{escape(tit)}">
<meta property="og:description" content="{escape(descricao)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMINIO}/assets/img/{imagem_og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1B3659">
<link rel="icon" href="{L.asset('img/favicon.svg')}" type="image/svg+xml">
<link rel="icon" href="{L.asset('img/favicon.png')}" type="image/png" sizes="512x512">
<link rel="apple-touch-icon" href="{L.asset('img/apple-touch-icon.png')}">
<link rel="preload" href="{L.asset('fonts/halo-grotesk-pt.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{L.asset('fonts/roboto-latin.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{L.asset('style.css')}">
{json_ld}
</head>
<body>
{topo(L, atual, escuro=(caminho == ''))}
<main id="conteudo">
{corpo}
</main>
{rodape(L)}
<script src="{L.asset('site.js')}" defer></script>
</body>
</html>
'''
