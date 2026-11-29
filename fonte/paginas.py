"""Conteúdo das páginas do site da OMA (textos do Plano de Negócios, da Plataforma de marca,
do Catálogo de serviços e do Kit jurídico). Serviços sem preço por enquanto; só os vales de Natal têm valor."""
from html import escape
from componentes import (wa, MSG, msg_vale, botao_whats, foto, capsula, arvore, trajeto, carimbos, anotacoes,
                         chamada_final, ICONE_CONVERSA, WHATS, heroi, imagem, recorte, ico)

AVOS = [('Brasileira', 'Vó'), ('Portuguesa', 'Avó'), ('Italiana', 'Nonna'), ('Alemã', 'Oma'), ('Polonesa', 'Babcia'),
        ('Ucraniana', 'Babusia'), ('Espanhola', 'Abuela'), ('Tcheca', 'Babička'), ('Húngara', 'Nagymama'),
        ('Croata', 'Baka'), ('Libanesa', 'Sitti'), ('Japonesa', 'Obaachan')]


def fichas_avos():
    itens = ''.join(f'<div class="ficha"><span>{o}</span><strong lang="und">{n}</strong></div>' for o, n in AVOS)
    return f'<div class="avos">{itens}</div>'


def cartao_servico(nome, texto, itens, extra_classe=''):
    dl = ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in itens)
    return f'<article class="cartao {extra_classe}"><h3>{nome}</h3><p>{texto}</p><dl>{dl}</dl></article>'


# =====================================================================
def _oma(L, arquivo='oma-frente', alt='A Oma, boneca de feltro de cardigã bordô, com uma lupa e fichas na mão', carregar='lazy'):
    w, h = (272, 760) if arquivo == 'oma-frente' else (306, 760)
    return (f'<picture><source srcset="{L.asset(f"img/{arquivo}.webp")}" type="image/webp">'
            f'<img src="{L.asset(f"img/{arquivo}.png")}" alt="{alt}" width="{w}" height="{h}" loading="{carregar}"></picture>')


def secao_cabeca(etiqueta, titulo, id_, texto='', h='h2'):
    """Cabeça das seções da versão 3: etiqueta e título à esquerda, texto de apoio à direita."""
    apoio = f'<p class="lead texto-suave">{texto}</p>' if texto else ''
    return (f'<div class="cabeca"><div class="pilha pilha--curta"><p class="etiqueta">{etiqueta}</p>'
            f'<{h} class="titulo-2" id="{id_}">{titulo}</{h}></div>{apoio}</div>')


def _consulta(L, ancora='consulta', titulo='Comece pela consulta', h='h2'):
    itens = ['Até 1 hora de conversa, por vídeo', 'Plano de pesquisa por escrito, em até 5 dias úteis', 'O valor é abatido se você contratar a pesquisa']
    lis = ''.join(f'<li>{t}</li>' for t in itens)
    return f'''<section class="secao secao--atlantico" id="{ancora}" aria-labelledby="{ancora}-titulo">
  <div class="caixa dupla">
    <div class="pilha pilha--larga">
      <div class="pilha">
        <p class="etiqueta">Porta de entrada</p>
        <{h} class="titulo-2" id="{ancora}-titulo">{titulo}</{h}>
        <p class="lead texto-suave">Uma conversa e um plano por escrito: o que dá para encontrar, quanto custa e quanto tempo leva.</p>
      </div>
      <ul class="lista-check">{lis}</ul>
      <div class="botoes">{botao_whats('consulta', 'Quero agendar a consulta', 'botao botao--claro')}</div>
    </div>
    <div>{arvore(cor_linha='#C9D3E0', cor_texto='#C9D3E0', fundo='#1B3659')}</div>
  </div>
</section>'''


LINHAS4 = [
    ('pesquisa', 'Pesquisa', 'linha-pesquisa', 'O registro que a família procura', 'Busca em registros civis, paroquiais e de imigração, aqui e no exterior.'),
    ('documentacao', 'Documentação', 'dossie', 'Certidões conferidas e organizadas', 'Certidões brasileiras e portuguesas, apostila e o dossiê organizado.'),
    ('memoria', 'Memória', 'linha-memoria', 'A história para guardar e presentear', 'História de vida, árvore ilustrada, fotos restauradas e o livro da família.'),
    ('empresas', 'Empresas', 'linha-empresas', 'A família por trás da empresa', 'A história da empresa em livro, linha do tempo ou exposição.'),
]


def linhas4(L, h='h3'):
    """As quatro linhas como cartões de produto, cada um na cor da sua linha."""
    cards = ''.join(f'''<a class="sabor sabor--{linha}" href="{L(linha)}">
  {capsula(linha, nome)}
  <span class="sabor__img">{recorte(L, img, '')}</span>
  <{h} class="sabor__titulo">{frase}</{h}>
  <p>{texto}</p>
  <span class="sabor__mais">Detalhes e prazos {ico('seta')}</span>
</a>''' for linha, nome, img, frase, texto in LINHAS4)
    return f'<div class="linhas4">{cards}</div>\n<p class="legenda">Imagens ilustrativas</p>'


# o dossiê com etiquetas: (rótulo, texto, alvo x e y em % da imagem, lado do rótulo, altura do rótulo na cena de 1200 × 600)
PALCO = [
    ('Pasta', 'Uma por família, na cor da linha', 20, 12, 'esq', 20),
    ('Índice', 'Com arquivo, livro, folha e assento de cada documento', 27, 40, 'esq', 150),
    ('Certidões', 'Brasileiras e portuguesas, conferidas uma a uma', 70, 40, 'dir', 130),
    ('Apostila de Haia', 'Para o documento valer fora do país', 43, 77, 'dir', 470),
]


def palco(L):
    """A entrega no centro, com etiquetas de fio fino. No celular, as etiquetas viram uma lista numerada."""
    fios, pontos, rotulos = [], [], []
    for n, (rot, txt, fx, fy, lado, ry) in enumerate(PALCO, 1):
        ax, ay = 240 + fx * 7.2, 60 + fy * 4.91  # a imagem ocupa x 240–960 e y 60–551 na cena
        x0, x1, rx = (206, 220, 10) if lado == 'esq' else (994, 980, 1000)
        fios.append(f'<path d="M{x0} {ry + 9} H{x1} L{ax:.1f} {ay:.1f}"/>')
        pontos.append(f'<span class="palco__ponto" style="--x:{fx}%;--y:{fy}%"><b>{n}</b></span>')
        rotulos.append(f'<li class="palco__rot palco__rot--{lado}" style="--x:{rx / 12:.2f}%;--y:{ry / 6:.2f}%"><span class="palco__etq">{rot}</span>{txt}</li>')
    return f'''<div class="palco">
  <div class="palco__img">{recorte(L, 'dossie', 'O dossiê da OMA: pasta bordô aberta com o índice, um envelope, a apostila e as certidões')}{''.join(pontos)}</div>
  <svg class="palco__fios" viewBox="0 0 1200 600" aria-hidden="true" focusable="false">{''.join(fios)}</svg>
  <ol class="palco__lista">{''.join(rotulos)}</ol>
  <span class="legenda palco__legenda">Imagem ilustrativa</span>
</div>'''


METODOS = [('globo', 'Arquivos no Brasil e no exterior', 'Registros civis, paroquiais e listas de imigração.'),
           ('lupa', 'Cada fonte citada', 'Arquivo, livro, folha e assento em cada documento.'),
           ('calendario', 'Notícias a cada 30 dias', 'Uma atualização por escrito nas pesquisas longas.'),
           ('preco', 'Preço fechado, por escrito', 'Escopo, prazo e valor antes de começar.'),
           ('tela', 'Atendimento online', 'Conversas por vídeo e portal do cliente, para todo o Brasil.'),
           ('gente', 'Você fala com quem pesquisa', 'Sem intermediário entre a sua família e a pesquisa.')]


def secao_avos(texto, nota=True):
    n = '\n    <p class="avos__nota">A cidadania pode ser uma consequência da pesquisa, nunca uma promessa.</p>' if nota else ''
    return f'''<section class="secao secao--noite" aria-labelledby="avos">
  <div class="caixa pilha pilha--larga">
    {secao_cabeca('Origens', 'Cada pesquisa leva o nome da avó', 'avos', texto)}
    {fichas_avos()}{n}
  </div>
</section>'''


def chip(classe, cor, icone, etq, texto):
    return (f'<div class="chip {classe}" aria-hidden="true"><span class="chip__bola" style="background:{cor}">{ico(icone)}</span>'
            f'<span><span class="chip__etq">{etq}</span>{texto}</span></div>')


def inicio(L):
    metodos = ''.join(f'<div class="metodo"><span class="metodo__ico">{ico(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in METODOS)
    perguntas = []
    for p, rs in PERGUNTAS:
        if p in ('Por onde eu começo?', 'Vocês encontram qualquer documento?', 'Quanto tempo leva?', 'Vocês cuidam do pedido de cidadania?'):
            perguntas.append(f'<details><summary>{p}</summary><div class="resposta">{"".join(f"<p>{r}</p>" for r in rs)}</div></details>')
    corpo = f'''<section class="casa" aria-labelledby="casa-titulo">
  <div class="caixa casa__grade">
    <div class="casa__texto">
      <p class="etiqueta">Pesquisa genealógica · Documentos · Memória</p>
      <p class="abertura">Toda família tem uma <strong>origem</strong>.</p>
      <h1 class="titulo" id="casa-titulo">Encontramos quem veio antes de você</h1>
      <p class="casa__lead">Registros no Brasil e no exterior, documentos conferidos e a história da família para guardar.</p>
      <div class="botoes">{botao_whats('geral', 'Fale com a gente', 'botao botao--passaporte')}<a class="botao botao--contorno-claro" href="{L('servicos')}">Conheça os serviços</a></div>
    </div>
    <p class="casa__prova"><strong>60+</strong><span>famílias pesquisadas<br>desde 2009</span><i aria-hidden="true"></i><strong>10+</strong><span>origens<br>diferentes</span></p>
  </div>
  <div class="casa__foto">
    {recorte(L, 'casa-dupla', 'Um homem segura uma pasta bordô e uma mulher mostra o retrato antigo de um casal', carregar='eager', prioridade=True)}
    {chip('chip--a', 'var(--passaporte)', 'pasta', 'OMA Documentação', 'Dossiê com 14 documentos')}
    {chip('chip--b', 'var(--atlantico)', 'check', 'Documento encontrado', 'Certidão de casamento, 1952')}
  </div>
  <span class="casa__legenda">Imagem ilustrativa</span>
</section>

<section class="secao" aria-labelledby="linhas">
  <div class="caixa pilha pilha--larga">
    {secao_cabeca('Serviços', 'Uma marca, quatro linhas', 'linhas', 'Você contrata só o que precisa, ou o caminho inteiro, da busca pelo registro ao livro da família.')}
    {linhas4(L)}
  </div>
</section>

<section class="secao secao--papel-escuro" aria-labelledby="geracoes">
  <div class="caixa pilha pilha--larga">
    {secao_cabeca('Do retrato ao documento', 'A mesma família, três gerações depois', 'geracoes', 'A pesquisa liga quem chegou a quem procura: registros, certidões e a história contada em ordem.')}
    <div class="par">
      <figure class="par__lado par__lado--antes"><span class="par__ano">1948</span>{recorte(L, 'par-1948', 'Mulher de casaco, em 1948, segura uma mala de viagem')}<figcaption class="legenda">Imagem ilustrativa</figcaption></figure>
      <figure class="par__lado par__lado--hoje"><span class="par__ano">Hoje</span>{recorte(L, 'par-hoje', 'Mulher de hoje segura uma pasta bordô')}<figcaption class="legenda">Imagem ilustrativa</figcaption></figure>
      <span class="par__meio">A mala vira dossiê</span>
    </div>
  </div>
</section>

<section class="secao" aria-labelledby="recebe">
  <div class="caixa">
    <div class="pilha palco__cabeca">
      <p class="etiqueta">O que você recebe</p>
      <h2 class="titulo-2" id="recebe">Documentos conferidos, organizados e explicados</h2>
      <p class="lead texto-suave">Cada entrega sai pronta para guardar, apresentar e passar adiante.</p>
    </div>
    {palco(L)}
  </div>
</section>

<section class="secao secao--papel-escuro" aria-labelledby="rigor">
  <div class="caixa pilha pilha--larga">
    {secao_cabeca('Por que a OMA', 'Rigor de historiador, acabamento de arquiteto', 'rigor', 'Cada documento vem com arquivo, livro, folha e assento. E você fala direto com quem pesquisa.')}
    <div class="metodos">{metodos}</div>
  </div>
</section>

{secao_avos('Oma é avó em alemão. Cada pesquisa por origem ganha a palavra avó na língua do país.')}

<section class="secao secao--passaporte" data-ate="2026-12-24" aria-labelledby="natal">
  <div class="caixa natal-casa">
    <figure class="natal-casa__foto">{imagem(L, 'vale-natal', 'Caixa de presente com o vale da OMA e um envelope lacrado com cera bordô')}<figcaption class="legenda legenda--pilula">Imagem ilustrativa</figcaption></figure>
    <div class="pilha">
      <p class="etiqueta">Natal 2026</p>
      <h2 class="titulo-2" id="natal">Dê de presente a história da família</h2>
      <p class="lead texto-suave">Vales para a consulta ou para qualquer serviço de Memória. A partir de R$ 100, pedidos até 23/12.</p>
      <div class="botoes"><a class="botao botao--claro" href="{L('vale-presente')}">Conheça os vales</a></div>
    </div>
  </div>
</section>

<section class="secao" aria-labelledby="pergunte">
  <div class="caixa duvidas-casa">
    <div class="pilha">
      <p class="etiqueta">Dúvidas</p>
      <h2 class="titulo-2" id="pergunte">Pergunte à Oma</h2>
      <div class="duvidas-casa__oma">{_oma(L)}<p class="bolha">Ah, essa pergunta eu conheço… deixa eu pegar a lupa.</p></div>
    </div>
    <div class="pilha pilha--larga">
      <div class="perguntas">{''.join(perguntas)}</div>
      <div class="botoes"><a class="botao botao--contorno" href="{L('duvidas')}">Ver todas as dúvidas</a></div>
    </div>
  </div>
</section>
{chamada_final(L)}'''
    return dict(caminho='', atual='', titulo='OMA Genealogia · Pesquisa genealógica e memória de família',
                descricao='Encontramos os registros dos seus antepassados no Brasil e no exterior, emitimos documentos e transformamos a história da família em memória para guardar. Atendimento online.',
                corpo=corpo)


# =====================================================================
def servicos(L):
    def bloco(linha, nome, titulo, itens, destino):
        lis = ''.join(f'<li>{n}</li>' for n in itens)
        return f'''<article class="linha-card cor-{linha}">
  {capsula(linha, nome)}
  <h3 class="titulo-3">{titulo}</h3>
  <ul class="lista-check">{lis}</ul>
  <a class="mais" href="{L(destino)}">Detalhes e prazos</a>
</article>'''
    corpo = heroi(L, variante='atlantico', tipo='objeto', imagem_nome='kit',
                  alt='O dossiê bordô, o livro da família e o celular com o portal do cliente',
                  legenda='Imagens ilustrativas',
                  topo='<p class="etiqueta">Serviços</p>',
                  titulo='Uma marca, quatro linhas',
                  lead='Você contrata só a etapa de que precisa, ou o caminho inteiro, da busca pelo registro ao livro da família.',
                  botoes=botao_whats('geral', 'Fale com a gente', 'botao botao--passaporte')
                  + '<a class="botao botao--contorno" href="#entrada">Comece pela consulta</a>')
    corpo += f'''
<section class="secao" aria-labelledby="as-linhas">
  <div class="caixa pilha pilha--larga">
    <h2 class="visualmente-oculto" id="as-linhas">As quatro linhas</h2>
    {linhas4(L)}
  </div>
</section>

{_consulta(L, ancora='entrada', titulo='Consulta de viabilidade')}

<section class="secao secao--papel-escuro" aria-labelledby="inclui">
  <div class="caixa pilha pilha--larga">
    {secao_cabeca('Catálogo', 'O que cada linha inclui', 'inclui', 'Cada serviço tem escopo, prazo e valor por escrito antes de começar.')}
    <div class="grade grade--2">
      {bloco('pesquisa', 'Pesquisa', 'Pesquisa genealógica', ['Pesquisa de certidão brasileira', 'Pesquisa avançada, no Brasil e no exterior', 'Consulta de viabilidade'], 'pesquisa')}
      {bloco('documentacao', 'Documentação', 'Certidões e dossiê', ['Emissão de certidão brasileira', 'Emissão de certidão portuguesa', 'Apostila de Haia', 'Dossiê documental'], 'documentacao')}
      {bloco('memoria', 'Memória', 'Memória de família', ['História de vida', 'Restauração, colorização e animação de fotos', 'Retrospectiva e vídeo da entrevista', 'Árvore ilustrada e relatório narrativo', 'Livreto e livro da família', 'Orientação de acervo'], 'memoria')}
      {bloco('empresas', 'Empresas', 'História de empresas familiares', ['Livro, linha do tempo, vídeo ou exposição', 'Pesquisa em acervos e entrevistas'], 'empresas')}
    </div>
  </div>
</section>

<section class="secao secao--noite" aria-labelledby="valores">
  <div class="caixa dupla dupla--topo">
    <div class="pilha">
      <p class="etiqueta">Valores</p>
      <h2 class="titulo-2" id="valores">Preço fechado, por escrito</h2>
      <p class="lead texto-suave">Cada caso tem preço fechado antes de começar. Mandamos os valores pelo WhatsApp e na proposta.</p>
      <div class="botoes">{botao_whats('geral', 'Pedir os valores', 'botao botao--claro')}</div>
    </div>
    <ul class="lista-check">
      <li>Condições especiais quando você junta serviços.</li>
      <li>Pacote família: condição especial para o segundo parente no mesmo ramo.</li>
      <li>Indicou, fechou, ganhou: <a href="{L('como-funciona', 'indicacao')}">veja como funciona</a>.</li>
      <li>Vale-presente para a consulta ou para qualquer serviço de Memória: <a href="{L('vale-presente')}">conheça os vales</a>.</li>
    </ul>
  </div>
</section>
{chamada_final(L)}'''
    return dict(caminho='servicos', atual='servicos', titulo='Serviços',
                descricao='Pesquisa genealógica, emissão de certidões, dossiê, histórias de vida, restauração de fotos, árvores, livros e história de empresas familiares.',
                corpo=corpo)


# =====================================================================
BASTIDORES = [
    ('bast-registro', 'Mãos com lupa e lápis sobre um livro de registros antigo', 'Leitura de registros paroquiais'),
    ('bast-luva', 'Mãos de luvas brancas seguram um documento antigo com foto', 'Documento antigo, com luva'),
    ('bast-documentos', 'Passaporte, documentos e fotos antigas de imigrantes, em tons de bordô', 'Documentos de imigração'),
    ('bast-relatorio', 'Homem lê no tablet o relatório da pesquisa', 'Relatório a cada 30 dias'),
]


def pesquisa(L):
    corpo = heroi(L, variante='atlantico', tipo='objeto', imagem_nome='linha-pesquisa',
                  alt='Celular com o portal do cliente: a etapa da pesquisa, a árvore da família e os documentos encontrados',
                  topo=capsula('pesquisa', 'Pesquisa'),
                  titulo='Achamos o registro que a sua família procura',
                  lead='Nascimentos, casamentos e óbitos no Brasil e no exterior, com cada fonte citada.',
                  botoes=botao_whats('pesquisa', 'Quero descobrir a origem', 'botao botao--passaporte')
                  + '<a class="botao botao--contorno" href="#consulta">Comece pela consulta</a>')
    figs = ''.join(f'<figure class="bastidor">{imagem(L, n, alt)}<figcaption>{leg}</figcaption></figure>' for n, alt, leg in BASTIDORES)
    corpo += f'''
<section class="secao" aria-labelledby="servicos-pesquisa">
  <div class="caixa pilha pilha--larga">
    {secao_cabeca('Pesquisa genealógica', 'Duas pesquisas, conforme o caso', 'servicos-pesquisa', 'Preço fechado, por escrito, antes de começar.')}
    <div class="grade grade--2">
      {cartao_servico('Pesquisa de certidão brasileira', 'Um registro de nascimento, casamento ou óbito no Brasil, em geral depois de 1910.', [
          ('Inclui', 'Até 8 horas de busca, contato com até 3 cartórios ou paróquias e até R$ 50 de custas de busca.'),
          ('Entrega', 'Relatório em PDF com o resultado e as fontes.'),
          ('Prazo', '30 a 60 dias.')])}
      {cartao_servico('Pesquisa avançada', 'Registros difíceis, anteriores a 1910 ou no exterior, seguindo o imigrante até a origem.', [
          ('Inclui', 'Até 45 horas de busca no Brasil e no exterior, com leitura e tradução simples dos registros.'),
          ('Entrega', 'Relatório parcial e final em PDF, com as imagens dos registros.'),
          ('Prazo', '3 a 12 meses.')])}
    </div>
  </div>
</section>

{_consulta(L, ancora='consulta', titulo='Consulta de viabilidade')}

<section class="secao secao--papel-escuro" aria-labelledby="bastidores">
  <div class="caixa pilha pilha--larga">
    {secao_cabeca('Bastidores', 'Como a pesquisa acontece', 'bastidores', 'Da leitura do registro à entrega organizada, com cuidado de arquivo em cada etapa.')}
    <div class="bastidores">{figs}</div>
    <div class="linha-rodape"><p class="legenda">Imagens ilustrativas</p><a class="mais-link" href="{L('como-funciona')}">Todas as etapas, do primeiro contato à entrega →</a></div>
  </div>
</section>

{secao_avos('Oma é avó em alemão. O pacote não muda o preço: dá nome e afeto à pesquisa.', nota=False)}

<section class="secao" aria-label="Perguntas sobre a pesquisa">
  <div class="caixa grade grade--2">
    <div class="pilha">
      <h2 class="titulo-2">E se o documento não aparecer?</h2>
      <p class="texto-suave">Pesquisa é trabalho de meio. Você recebe o relatório de onde e como procuramos, com as pistas que a busca deixou. A OMA fica com o que já foi pago e dispensa a última parcela.</p>
    </div>
    <div class="pilha">
      <h2 class="titulo-2">E a cidadania?</h2>
      <p class="texto-suave">Pode ser uma consequência da pesquisa, nunca uma promessa. A OMA não presta serviço jurídico. <a href="{L('documentacao', 'limites')}">Veja o que fazemos e o que não fazemos</a>.</p>
    </div>
  </div>
</section>
{chamada_final(L, msg='pesquisa', rotulo='Quero descobrir a origem da família')}'''
    return dict(caminho='pesquisa', atual='pesquisa', titulo='OMA Pesquisa · Pesquisa genealógica',
                descricao='Pesquisa de registros de nascimento, casamento e óbito no Brasil e no exterior, com relatório e a referência completa de cada fonte. Comece pela consulta de viabilidade.',
                corpo=corpo)


# =====================================================================
def documentacao(L):
    faz = ['Pesquisa em arquivos, cartórios, paróquias e acervos digitais', 'Emissão de certidões brasileiras e portuguesas',
           'Apostilamento de documentos', 'Conferência de divergências e organização do dossiê', 'Indicar um advogado quando for preciso']
    nao = ['Protocolar pedido de cidadania em seu nome', 'Representar você perante órgão estrangeiro',
           'Dar parecer jurídico sobre direito à cidadania', 'Retificações judiciais', 'Prometer resultado de processo']
    linhas = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in zip(faz, nao))
    corpo = heroi(L, variante='passaporte', tipo='objeto', imagem_nome='dossie', alt='Pasta bordô da OMA aberta, com envelope, apostila e certidões',
                  topo=capsula('documentacao', 'Documentação'),
                  titulo='Seus documentos conferidos e organizados',
                  lead='Certidões brasileiras e portuguesas, apostila e dossiê, prontos para o seu pedido.',
                  botoes=botao_whats('documentacao', 'Falar sobre os documentos', 'botao botao--passaporte')
                  + '<a class="botao botao--contorno" href="#limites">O que fazemos e o que não</a>')
    corpo += f'''
<section class="secao" aria-labelledby="servicos-doc">
  <div class="caixa pilha pilha--larga">
    {secao_cabeca('Serviços', 'Do pedido ao dossiê', 'servicos-doc', 'Custas de cartório, taxas oficiais e correio são repassados com comprovante.')}
    <div class="grade grade--2">
      {cartao_servico('Emissão de certidão brasileira', 'Breve relato ou inteiro teor, pedida ao cartório certo e acompanhada até a entrega.', [('Prazo', 'Conforme o cartório.')])}
      {cartao_servico('Emissão de certidão portuguesa', 'Pedida pelo canal oficial, com os dados já conhecidos.', [('Prazo', '15 a 30 dias.')])}
      {cartao_servico('Apostila de Haia', 'Apostilamento em cartório, para usar o documento no exterior.', [('Prazo', 'Conforme o cartório.')])}
      {cartao_servico('Dossiê documental', 'Nomes, datas e lugares conferidos entre as certidões, com a lista das divergências e os documentos em ordem.', [('Prazo', '15 dias depois de receber as certidões.')])}
    </div>
  </div>
</section>

<section class="secao secao--atlantico" id="limites" aria-labelledby="limites-titulo">
  <div class="caixa dupla">
    <div class="pilha">
      <h2 class="titulo-2" id="limites-titulo">O que a OMA faz e o que não faz</h2>
      <p class="texto-suave">A OMA não presta serviço jurídico: quem protocola um pedido de cidadania é você ou o seu advogado.</p>
      <div class="rolagem"><table class="tabela"><thead><tr><th scope="col">A OMA faz</th><th scope="col">A OMA não faz</th></tr></thead><tbody>{linhas}</tbody></table></div>
    </div>
    <div>{carimbos('doc', cor1='#EBCDD2', cor2='#C9D3E0')}</div>
  </div>
</section>
{chamada_final(L, msg='documentacao', rotulo='Falar sobre os documentos')}'''
    return dict(caminho='documentacao', atual='documentacao', titulo='OMA Documentação · Certidões e dossiê',
                descricao='Emissão de certidões brasileiras e portuguesas, apostila de Haia e dossiê documental conferido e organizado, pronto para o seu pedido.',
                corpo=corpo)


# =====================================================================
def memoria(L):
    outros = [
        ('Retrospectiva em vídeo', 'Até 3 minutos e 30 fotos, com música licenciada.', '10 dias.'),
        ('Animação de foto antiga', 'Movimento leve num retrato antigo, feito com IA. Resultado ilustrativo.', '5 dias.'),
        ('Restauração de fotos', 'Manchas, riscos, rasgos e dobras. Colorização como adicional.', '5 a 10 dias úteis.'),
        ('Árvore ilustrada', 'Até 4 gerações e 30 nomes, pronta para imprimir.', '10 dias.'),
        ('Relatório narrativo', 'A história de uma linhagem, com contexto e linha do tempo.', '20 dias.'),
        ('Orientação de acervo', 'Como organizar, digitalizar e guardar o que a família tem.', '7 dias.'),
        ('Livreto da família', 'Até 40 páginas com entrevistas, pesquisa, árvore e fotos.', '2 a 3 meses.'),
        ('Livro da família', 'De 80 a 120 páginas, pronto para a gráfica.', '4 a 6 meses.'),
    ]
    cards = ''.join(f'<article class="cartao"><h3>{n}</h3><p>{t}</p><dl><dt>Prazo</dt><dd>{p}</dd></dl></article>' for n, t, p in outros)
    corpo = heroi(L, variante='memoria', tipo='objeto', imagem_nome='linha-memoria', alt='Livro da família aberto, com fotos antigas, ao lado de um livro fechado',
                  topo=capsula('memoria', 'Memória'),
                  titulo='A história da família para guardar',
                  lead='Histórias de vida, fotos restauradas, árvores, vídeos e livros, para guardar e presentear.',
                  botoes=botao_whats('memoria', 'Quero guardar uma história', 'botao botao--passaporte')
                  + f'<a class="botao botao--contorno" href="{L("vale-presente")}">Dar de presente</a>')
    corpo += f'''
<section class="secao" aria-labelledby="historia-de-vida">
  <div class="caixa dupla">
    {foto(L, 'memoria-familia', 'Avó, mãe e filho sorriem juntos; o menino segura um livro da família', classe='foto foto--paisagem')}
    <div class="pilha">
      <p class="etiqueta">História de vida</p>
      <h2 class="titulo-2" id="historia-de-vida">A história de uma pessoa, contada por ela</h2>
      <p class="texto-suave">Uma entrevista de até 1 hora, por vídeo ou presencial, que vira um texto editado com até 10 fotos, pronto para guardar e imprimir.</p>
      <ul class="lista-check">
        <li>Entrega em 30 dias, com o áudio da entrevista.</li>
        <li>Adicional: vídeo editado de até 10 minutos.</li>
      </ul>
      <div class="botoes">{botao_whats('memoria', 'Quero uma história de vida')}</div>
    </div>
  </div>
</section>

<section class="secao secao--noite" aria-labelledby="mais-memoria">
  <div class="caixa pilha pilha--larga">
    {secao_cabeca('Também na Memória', 'Fotos, árvores, vídeos e livros', 'mais-memoria', 'Os originais ficam sempre com você.')}
    <div class="grade grade--4">{cards}</div>
  </div>
</section>
{chamada_final(L, msg='memoria', rotulo='Quero guardar uma história')}'''
    return dict(caminho='memoria', atual='memoria', titulo='OMA Memória · Histórias de vida e fotos',
                descricao='Histórias de vida, restauração e animação de fotos antigas, árvores ilustradas, vídeos, livretos e livros de família.',
                corpo=corpo)


# =====================================================================
def empresas(L):
    corpo = heroi(L, variante='simplicidade', tipo='objeto', imagem_nome='linha-empresas', alt='Livro de capa cinza e uma linha do tempo dobrável com fotos antigas de uma empresa',
                  topo=capsula('empresas', 'Empresas'),
                  titulo='A família por trás da sua empresa',
                  lead='Livro, linha do tempo, vídeo ou exposição sobre quem fundou e construiu a empresa.',
                  botoes=botao_whats('empresas', 'Contar a história da empresa', 'botao botao--passaporte'))
    corpo += f'''
<section class="secao" aria-labelledby="quando">
  <div class="caixa pilha pilha--larga">
    {secao_cabeca('Quando', 'Momentos de contar a história', 'quando')}
    <div class="grade grade--4">
      <div class="pilha"><h3 class="titulo-3">Aniversário de fundação</h3><p class="texto-suave">Uma data redonda pede um registro à altura.</p></div>
      <div class="pilha"><h3 class="titulo-3">Sucessão</h3><p class="texto-suave">A passagem entre gerações, contada por quem viveu.</p></div>
      <div class="pilha"><h3 class="titulo-3">Nova sede</h3><p class="texto-suave">Uma exposição ou linha do tempo para as paredes.</p></div>
      <div class="pilha"><h3 class="titulo-3">Campanha de marca</h3><p class="texto-suave">A origem da empresa como presente para clientes e equipe.</p></div>
    </div>
  </div>
</section>

<section class="secao secao--noite" aria-labelledby="como-empresas">
  <div class="caixa pilha pilha--larga">
    {secao_cabeca('Como funciona', 'Sob medida, do começo ao fim', 'como-empresas')}
    <ol class="passos">
      <li><h3>Conversa</h3><p class="texto-suave">A empresa, a família e o que vocês querem contar.</p></li>
      <li><h3>Proposta</h3><p class="texto-suave">Formato, prazo e valor por escrito.</p></li>
      <li><h3>Pesquisa e entrevistas</h3><p class="texto-suave">Documentos, fotos, acervos e quem viveu cada fase.</p></li>
      <li><h3>Entrega</h3><p class="texto-suave">No formato combinado.</p></li>
    </ol>
  </div>
</section>
{chamada_final(L, texto='Conte um pouco sobre a sua empresa e a família que está por trás dela.', msg='empresas', rotulo='Contar a história da empresa')}'''
    return dict(caminho='empresas', atual='empresas', titulo='OMA Empresas · História de empresas familiares',
                descricao='A história da família por trás da sua empresa em livro, linha do tempo, vídeo ou exposição, com pesquisa em acervos e entrevistas.',
                corpo=corpo)


# =====================================================================
VALES = [
    ('Foto viva', 'R$ 100', 'Uma foto antiga restaurada e animada.', ''),
    ('Primeira pergunta', 'R$ 150', 'Uma consulta de viabilidade sobre um sobrenome ou antepassado, com plano de pesquisa por escrito. Se virar pesquisa, o valor é abatido.', ''),
    ('Árvore', 'R$ 350', 'Uma árvore genealógica ilustrada da família, pronta para imprimir.', ''),
    ('História de vida', 'R$ 750', 'Uma entrevista com um avô, uma avó, um pai ou uma mãe e um texto com a história dessa pessoa, com fotos.', ''),
    ('Memória completa', 'R$ 990', 'História de vida e árvore ilustrada juntas.', 'Combo'),
    ('Vale livre', 'a partir de R$ 100', 'Crédito para qualquer serviço da OMA, no valor que você escolher.', ''),
]

REGRAS = [
    ('O que o vale dá.', 'O vale de serviço dá direito ao serviço escrito nele, conforme o escopo da OMA, mesmo que o preço suba depois da compra. O vale livre é um crédito do valor escrito.'),
    ('Validade.', '12 meses a partir da compra, com a data escrita no vale. Basta agendar dentro da validade; o serviço pode terminar depois. Nos vales de Natal de 2026, a OMA sugere agendar entre janeiro e março de 2027.'),
    ('Como usar.', 'Quem recebeu chama a OMA no WhatsApp (42) 99124-3804 e informa o código do vale. A OMA agenda e envia o contrato do serviço, que é assinado por quem recebeu o vale.'),
    ('Trocar de serviço.', 'O valor pago pode ser usado em outro serviço. Se o novo custar mais, paga-se a diferença; se custar menos, o saldo fica como crédito até o fim da validade.'),
    ('Repassar.', 'O vale pode ser dado a outra pessoa. Basta avisar a OMA.'),
    ('Desistência.', 'Quem comprou pode desistir em até 7 dias da compra e recebe de volta o valor pago (Código de Defesa do Consumidor, art. 49). Depois desse prazo, o vale não é trocado por dinheiro.'),
    ('O que não está incluído.', 'Custas, deslocamentos e impressões, quando houver, seguem o contrato da OMA.'),
    ('Perdeu o PDF?', 'O código fica registrado na OMA. É só pedir outra via.'),
    ('Nota fiscal.', 'Emitida em nome de quem comprou.'),
]


def vale_presente(L):
    cards = []
    for nome, preco, texto, selo in VALES:
        preco_html = preco if not preco.startswith('a partir') else '<small>a partir de</small> R$ 100'
        selo_html = f'<span class="vale__selo">{selo}</span>' if selo else ''
        classe = 'vale vale--destaque' if selo else 'vale'
        cards.append(f'''<article class="{classe}">{selo_html}
  <h3 class="vale__nome">{nome}</h3>
  <p class="vale__preco">{preco_html}</p>
  <p>{texto}</p>
  {botao_whats(msg_vale(nome), 'Quero este vale', 'botao botao--pequeno')}
</article>''')
    regras = ''.join(f'<li><strong>{t}</strong> {d}</li>' for t, d in REGRAS)
    corpo = heroi(L, variante='passaporte', tipo='foto', imagem_nome='vale-natal', alt='Caixa de presente com o vale da OMA e um envelope lacrado com cera bordô',
                  topo='<p class="etiqueta">Vale-presente</p>',
                  titulo='Dê de presente a história da família',
                  lead='Quem recebe ganha um serviço da OMA, com 12 meses para usar. O vale chega em PDF no dia do pagamento.',
                  botoes=botao_whats('vale', 'Quero dar um vale', 'botao botao--passaporte')
                  + '<a class="botao botao--contorno" href="#regras">Regras do vale</a>')
    corpo += f'''
<section class="secao secao--atlantico" aria-labelledby="vales-natal" data-ate="2026-12-24">
  <div class="caixa pilha pilha--larga">
    <div class="cabeca">
      <div class="pilha"><p class="etiqueta">Natal 2026 · pedidos até 23/12</p><h2 class="titulo-2" id="vales-natal">Escolha o vale</h2></div>
      <p class="texto-suave">Pix ou cartão. Em Guarapuava, o vale também pode ir em cartão impresso.</p>
    </div>
    <div class="vales">{''.join(cards)}</div>
  </div>
</section>

<section class="secao secao--atlantico" data-desde="2026-12-24" hidden>
  <div class="caixa"><div class="pilha leitura">
    <h2 class="titulo-2">Os vales de Natal foram até 23/12</h2>
    <p class="lead">Quer dar um vale em outra data? Chame a gente no WhatsApp que montamos o vale com você.</p>
    <div class="botoes">{botao_whats('vale', 'Quero dar um vale', 'botao botao--claro')}</div>
  </div></div>
</section>

<section class="secao secao--papel-escuro" aria-labelledby="como-vale">
  <div class="caixa dupla">
    {foto(L, 'memoria-arvore', 'Árvore genealógica ilustrada, emoldurada sobre um móvel, ao lado de um livro e de um retrato antigo', classe='foto foto--vertical')}
    <div class="pilha pilha--larga">
      <h2 class="titulo-2" id="como-vale">Do pedido ao presente</h2>
      <ol class="passos passos--lista">
        <li><h3>Escolha o vale</h3><p class="texto-suave">E chame a gente no WhatsApp.</p></li>
        <li><h3>Pague por Pix ou cartão</h3><p class="texto-suave">No cartão, em até 12x, com a taxa repassada.</p></li>
        <li><h3>Receba o PDF</h3><p class="texto-suave">No mesmo dia, com o código e a validade.</p></li>
        <li><h3>Quem ganha agenda</h3><p class="texto-suave">Dentro de 12 meses. Sugerimos de janeiro a março de 2027.</p></li>
      </ol>
    </div>
  </div>
</section>

<section class="secao" id="regras" aria-labelledby="regras-titulo">
  <div class="caixa"><div class="pilha leitura">
    <h2 class="titulo-2" id="regras-titulo">Regras do vale-presente</h2>
    <p class="texto-suave">O vale de serviço vale pelo serviço, mesmo que o preço mude.</p>
    <ol class="lista-simples">{regras}</ol>
  </div></div>
</section>
{chamada_final(L, texto='Escolha o vale e a gente prepara o presente com você.', msg='vale', rotulo='Quero dar um vale')}'''
    return dict(caminho='vale-presente', atual='vale-presente', titulo='Vale-presente',
                descricao='Dê de presente a história da família: vales de foto viva, consulta, árvore ilustrada, história de vida e memória completa, válidos por 12 meses.',
                corpo=corpo)


# =====================================================================
ETAPAS = [
    ('Você conta o que sabe', 'Pelo WhatsApp ou pelo site. Respondemos em até 1 dia útil.'),
    ('Conversa e triagem', 'Quem você procura e o que a família já sabe.'),
    ('Consulta ou primeiro serviço', 'Na pesquisa, a consulta mostra caminho, prazo e valor.'),
    ('Proposta por escrito', 'Escopo, prazo e valor, válida por 30 dias.'),
    ('Contrato no portal', 'Com 7 dias para desistir e devolução integral.'),
    ('Pesquisa ou produção', 'Notícias a cada 30 dias nas pesquisas longas.'),
    ('Entrega', 'Relatório com as fontes, arquivos e nota fiscal.'),
    ('Depois', 'Os originais ficam com você, e as indicações ganham presente.'),
]


def como_funciona(L):
    corpo = heroi(L, variante='passaporte', tipo='foto', imagem_nome='consulta-video',
                  alt='Mulher faz anotações durante uma consulta por vídeo, com uma caixa de fotos antigas na mesa',
                  topo='<p class="etiqueta">Como funciona</p>',
                  titulo='Do primeiro contato à entrega',
                  lead='Você sabe o que está incluso, quanto custa e em que etapa está.',
                  botoes=botao_whats('geral', 'Fale com a gente', 'botao botao--passaporte')
                  + '<a class="botao botao--contorno" href="#pagamento">Prazos e pagamento</a>')
    etapas = ''.join(f'<li><span class="linha-tempo__etapa">Etapa {n:02d}</span><h3>{t}</h3><p>{d}</p></li>' for n, (t, d) in enumerate(ETAPAS, 1))
    corpo += f'''
<section class="secao secao--atlantico" aria-labelledby="etapas">
  <div class="caixa pilha pilha--larga">
    {secao_cabeca('Etapas', 'Transparência em todas as etapas', 'etapas', 'Escopo, prazo e valor por escrito antes de começar. Depois, notícias a cada 30 dias.')}
    <ol class="linha-tempo">{etapas}</ol>
  </div>
</section>

<section class="secao" aria-labelledby="pagamento">
  <div class="caixa dupla dupla--topo">
    <div class="pilha">
      <p class="etiqueta">Pagamento</p>
      <h2 class="titulo-2" id="pagamento">Preço fechado, pago em partes</h2>
      <div class="rolagem"><table class="tabela">
        <thead><tr><th scope="col">Serviço</th><th scope="col">Como paga</th></tr></thead>
        <tbody>
          <tr><td>Consulta, emissões, apostila, fotos, árvore, vídeos e orientação de acervo</td><td>100% no pedido</td></tr>
          <tr><td>Pesquisa de certidão brasileira, história de vida, relatório narrativo e dossiê</td><td>50% na assinatura e 50% na entrega</td></tr>
          <tr><td>Pesquisa avançada, livreto, livro e empresas</td><td>40% na assinatura, 30% no relatório parcial e 30% na entrega</td></tr>
        </tbody>
      </table></div>
      <p class="pequeno texto-suave">Pix sem taxa ou cartão em até 12x, com a taxa repassada. Custas de cartório e impressões são repassadas com comprovante; na pesquisa, até R$ 50 de custas de busca já estão incluídos.</p>
    </div>
    <div class="pilha">
      <div class="cartao cartao--destaque">
        <h3>Portal do cliente</h3>
        <p>A etapa do serviço, os documentos, as mensagens e a aprovação de custas ficam em app.omagenealogia.com.br.</p>
        <p><a href="https://app.omagenealogia.com.br" target="_blank" rel="noopener">Entrar no portal</a></p>
      </div>
      <div class="cartao">
        <h3>Nossos compromissos</h3>
        <ul class="lista-check">
          <li>Resposta em até 1 dia útil.</li>
          <li>Toda fonte citada, com arquivo, livro, folha e assento.</li>
          <li>Nenhuma despesa extra sem a sua aprovação.</li>
          <li>Nenhum caso publicado sem autorização por escrito.</li>
          <li>Seus dados conforme a <a href="{L('privacidade')}">Política de privacidade</a>.</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="secao secao--atlantico" id="indicacao" aria-labelledby="indicacao-titulo">
  <div class="caixa dupla">
    <div class="pilha">
      <p class="etiqueta">Indicou, fechou, ganhou</p>
      <h2 class="titulo-2" id="indicacao-titulo">Indicações ganham presente</h2>
      <p class="lead">Quem indica um cliente que fecha escolhe uma restauração de foto, 10% de desconto no próximo serviço ou outro serviço básico de valor parecido.</p>
      <p class="texto-suave">Quem chega indicado ganha a animação de uma foto. Sem limite de indicações.</p>
    </div>
    <div>{arvore(cor_linha='#C9D3E0', cor_texto='#C9D3E0', fundo='#1B3659', titulo='Árvore genealógica com linhas retas, de bisavós até você')}</div>
  </div>
</section>
{chamada_final(L)}'''
    return dict(caminho='como-funciona', atual='como-funciona', titulo='Como funciona',
                descricao='Do primeiro contato à entrega: consulta, proposta por escrito, contrato no portal do cliente, notícias a cada 30 dias e pagamento em partes.',
                corpo=corpo)


# =====================================================================
def sobre(L):
    valores = [('Rigor', 'Toda informação vem com a fonte.'),
               ('Cuidado', 'Histórias de família com sigilo e respeito, inclusive as difíceis.'),
               ('Clareza', 'O que está incluso, quanto custa e em que etapa está.'),
               ('Honestidade', 'Sem promessa de resultado. Quando um documento não existe, a OMA diz.'),
               ('Acabamento', 'O que a OMA entrega é bonito de guardar.'),
               ('Todas as origens', 'Imigrantes, indígenas, africanos e afrodescendentes.')]
    vals = ''.join(f'<div class="pilha"><h3 class="titulo-3">{n}</h3><p class="texto-suave">{t}</p></div>' for n, t in valores)
    corpo = heroi(L, variante='noite', topo='<p class="etiqueta">Sobre a OMA</p>',
                  titulo='Toda história merece ser lembrada',
                  lead='A OMA começou em 2009, com um acervo de família que ia para o lixo.',
                  lado=anotacoes(cor_logo='#F2F2F2', cor_guia='#2A3F5F', cor_seta='#C9D3E0', cor_texto='#C9D3E0'))
    corpo += f'''
<section class="secao" aria-labelledby="comeco">
  <div class="caixa dupla">
    <div class="pilha">
      <h2 class="titulo-2" id="comeco">Um acervo que ia para o lixo</h2>
      <p class="texto-suave">Entre 2008 e 2009, Vitor viu tias-bisavós morrerem e os acervos delas irem para o lixo: fotos, cartas, documentos. Em 2009, aos 12 anos, começou a pesquisar e arquivar a história da própria família. A pesquisa chegou a amigos e virou ofício.</p>
    </div>
    <div>{carimbos('sobre', cor1='#73202F', cor2='#1B3659')}</div>
  </div>
</section>

<section class="secao secao--firmeza" aria-labelledby="albertina">
  <div class="caixa albertina">
    <div class="pilha">
      <p class="etiqueta">Por que Oma</p>
      <h2 class="titulo-2" id="albertina">Uma trisavó com duas histórias</h2>
      <p>Oma é avó em alemão. A avó por trás do nome é Albertina Gertrudes Stalmann, trisavó de Vitor, nascida em 1893 em Lagoa Seca, Guarapuava, hoje Goioxim (PR).</p>
      <p>Ela era filha de Theodor Stalmann, alemão de Klein-Lafferde e primeiro escrivão do cartório de Lagoa Seca, e de Guilhermina Maria de Lacerda, uma mulher que foi escravizada. Albertina carrega a história de quem escrevia os registros e a de quem os registros quase não contam.</p>
      <p>A OMA nasce para contar todas as origens, inclusive as que ficaram de fora dos papéis.</p>
    </div>
    <figure class="ficha-arquivo">
      <p class="ficha-arquivo__topo"><span>Arquivo de família</span><span>Nº 0001</span></p>
      <dl>
        <dt>Nome</dt><dd>Albertina Gertrudes Stalmann</dd>
        <dt>Nascimento</dt><dd>1893</dd>
        <dt>Pai</dt><dd>Theodor Stalmann</dd>
        <dt>Mãe</dt><dd>Guilhermina Maria de Lacerda</dd>
      </dl>
      <img class="ficha-arquivo__assinatura" src="{L.asset('img/assinatura-albertina.svg')}" alt="Assinatura de Albertina Gertrudes Stalmann" width="491" height="48" loading="lazy">
      <figcaption>Assinatura publicada com autorização da família.</figcaption>
    </figure>
  </div>
</section>

<section class="secao secao--noite" aria-label="O caminho da família Stalmann">
  <div class="caixa pilha">
    {trajeto()}
    <p class="pequeno texto-suave">O caminho de Theodor Stalmann, de Klein-Lafferde, na Alemanha, a Lagoa Seca, em Guarapuava.</p>
  </div>
</section>

<section class="secao" aria-labelledby="cores">
  <div class="caixa dupla">
    <div class="pilha">
      <p class="etiqueta">As cores</p>
      <h2 class="titulo-2" id="cores">O azul e o bordô vêm dos passaportes</h2>
      <p class="texto-suave">O Atlântico é o azul do passaporte brasileiro e o oceano que as famílias atravessaram. O Passaporte é o bordô dos europeus, o documento que muitas buscam hoje.</p>
    </div>
    <div class="pilha">
      <div class="cores">
        <figure class="cor">{imagem(L, 'sobre-chegada', 'Imigrantes desembarcam de um navio com as malas, em tons de azul')}<figcaption><strong>Atlântico</strong><span>#1B3659</span></figcaption></figure>
        <figure class="cor cor--passaporte">{imagem(L, 'bast-documentos', 'Passaporte, documentos e fotos antigas de imigrantes, em tons de bordô')}<figcaption><strong>Passaporte</strong><span>#73202F</span></figcaption></figure>
      </div>
      <p class="legenda">Imagens ilustrativas</p>
    </div>
  </div>
</section>

<section class="secao secao--atlantico" aria-labelledby="quem">
  <div class="caixa dupla dupla--topo">
    <div class="pilha">
      <p class="etiqueta">Quem pesquisa</p>
      <h2 class="titulo-2" id="quem">História, arquitetura e memória</h2>
    </div>
    <div class="pilha">
      <p class="lead">Vitor Stalmann é arquiteto e urbanista e mestre em História, com formação na Tecnologia Social da Memória, do Museu da Pessoa.</p>
      <p class="texto-suave">Já pesquisou famílias de origem portuguesa, italiana, polonesa, ucraniana, alemã, espanhola, húngara, tcheca, libanesa, croata e japonesa, além de histórias indígenas e de origem africana.</p>
    </div>
  </div>
</section>

<section class="secao" aria-labelledby="valores">
  <div class="caixa pilha pilha--larga">
    {secao_cabeca('Valores', 'O que guia a OMA', 'valores')}
    <div class="grade grade--3">{vals}</div>
  </div>
</section>
{chamada_final(L)}'''
    return dict(caminho='sobre', atual='sobre', titulo='Sobre',
                descricao='A OMA começou com um acervo de família que ia para o lixo e ganhou nome por causa de Albertina, uma trisavó que reúne duas origens. Conheça a história e quem pesquisa.',
                corpo=corpo)


# =====================================================================
PERGUNTAS = [
    ('Por onde eu começo?', ['Conte o que você já sabe da família pelo WhatsApp ou pelo formulário de contato: nomes, cidades, datas aproximadas e documentos que tem em casa.',
                            'Na pesquisa, o primeiro passo é a consulta de viabilidade, que mostra o caminho, o prazo e o valor antes de você contratar a busca. Na memória, dá para começar direto pelo serviço.']),
    ('Vocês encontram qualquer documento?', ['Não dá para prometer. Pesquisa é trabalho de meio: alguns registros se perderam, outros nunca existiram.',
                                             'Se o documento não aparecer, você recebe o relatório de onde e como procuramos, com as pistas que a busca deixou. Nesse caso, a OMA fica com o que já foi pago e dispensa a última parcela.']),
    ('Quanto custa?', ['Cada caso tem preço fechado e por escrito antes de começar, com o que está incluso e o prazo. Chame a gente no WhatsApp e mandamos os valores do serviço que você procura.']),
    ('Quanto tempo leva?', ['Depende do serviço. Uma pesquisa de certidão brasileira leva de 30 a 60 dias; uma pesquisa avançada, de 3 a 12 meses. Uma história de vida fica pronta 30 dias depois da entrevista.',
                            'Quando um arquivo ou cartório demora para responder, avisamos e o prazo fica suspenso até a resposta chegar.']),
    ('Preciso morar perto de Guarapuava?', ['Não. O atendimento é online para todo o Brasil: conversas por vídeo, documentos por WhatsApp ou pelo portal e entregas em arquivo digital. As entrevistas também podem ser presenciais, com o deslocamento combinado à parte.']),
    ('Vocês cuidam do pedido de cidadania?', ['Não. A OMA não presta serviço jurídico e não protocola pedidos. Encontramos os documentos, conferimos e organizamos tudo; quem faz o pedido é você ou um advogado contratado por você.',
                                              'A cidadania pode ser uma consequência da pesquisa, nunca uma promessa.']),
    ('Como acompanho o andamento?', ['Pelo portal do cliente, em app.omagenealogia.com.br, onde ficam a etapa do serviço, os documentos liberados e as mensagens. Nas pesquisas longas, você recebe uma atualização escrita a cada 30 dias.']),
    ('Como posso pagar?', ['Por Pix, sem taxa, ou no cartão em até 12x, com a taxa da maquininha repassada. Serviços longos são pagos em partes: uma entrada na assinatura e o restante ao longo do trabalho.']),
    ('Posso desistir?', ['Sim. Em até 7 dias da contratação pela internet ou pelo WhatsApp, você recebe de volta todo o valor pago. Depois disso, a OMA cobra só a parte proporcional às horas já trabalhadas.']),
    ('E as fotos e os documentos originais?', ['Os originais ficam com você. Você digitaliza com a nossa orientação, ou combinamos a digitalização na sua casa, com custo à parte. Quando precisamos levar um original, ele sai com um termo de guarda e volta do mesmo jeito.']),
    ('Meus dados e os da minha família ficam protegidos?', ['Sim. Os dados são usados só para o serviço contratado, com acesso restrito e verificação em duas etapas, e nenhum caso é publicado sem autorização por escrito.',
                                                           'As regras completas estão na Política de privacidade.']),
    ('Quais origens vocês pesquisam?', ['Portuguesa, italiana, alemã, polonesa, ucraniana, espanhola, tcheca, húngara, croata, libanesa, japonesa, brasileira e outras, inclusive histórias indígenas e de origem africana. Cada pesquisa por origem leva o nome da avó na língua do país.']),
    ('Como é a animação de fotos antigas?', ['A animação dá um movimento leve ao rosto de um retrato antigo e é feita com inteligência artificial. O resultado é ilustrativo: serve para homenagens e lembranças, não como registro histórico.']),
    ('Como funciona o vale-presente?', ['Você escolhe o vale, paga por Pix ou cartão e recebe um PDF com o código no mesmo dia. Quem ganha tem 12 meses para agendar.']),
]


def duvidas(L):
    itens = []
    for i, (p, rs) in enumerate(PERGUNTAS):
        corpo_r = ''.join(f'<p>{r}</p>' for r in rs)
        if p.startswith('Meus dados'):
            corpo_r = corpo_r.replace('Política de privacidade.', f'<a href="{L("privacidade")}">Política de privacidade</a>.')
        if p.startswith('Como funciona o vale'):
            corpo_r += f'<p><a href="{L("vale-presente")}">Veja os vales e as regras</a>.</p>'
        aberto = ' open' if i == 0 else ''
        itens.append(f'<details{aberto}><summary>{p}</summary><div class="resposta">{corpo_r}</div></details>')
    corpo = heroi(L, variante='atlantico', topo='<p class="etiqueta">Dúvidas</p>',
                  titulo='Pergunte à Oma',
                  extra='<p class="oma__fala">Ah, essa pergunta eu conheço… deixa eu pegar a lupa.</p>',
                  lead='A Oma é a avó da nossa marca: guarda tudo e conhece sobrenome de todo canto. Aqui estão as perguntas que mais chegam.',
                  lado=f'<div class="heroi__oma">{_oma(L, carregar="eager")}</div>')
    corpo += f'''
<section class="secao" aria-label="Perguntas frequentes">
  <div class="caixa">
    <div class="perguntas">{''.join(itens)}</div>
  </div>
</section>
{chamada_final(L, texto='Não achou a sua pergunta? Conte o que você procura que a gente responde.')}'''
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": ' '.join(rs)}} for p, rs in PERGUNTAS]}
    import json
    ld = '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False) + '</script>'
    return dict(caminho='duvidas', atual='duvidas', titulo='Dúvidas',
                descricao='Perguntas frequentes sobre pesquisa genealógica, documentos, prazos, pagamento, cidadania e vale-presente.',
                corpo=corpo, json_ld=ld)


# =====================================================================
def contato(L):
    procura = ['Descobrir a origem da família', 'Encontrar ou emitir um documento', 'Registrar a história de alguém',
               'Restaurar ou animar fotos', 'Árvore, livreto ou livro da família', 'História da empresa', 'Vale-presente', 'Outro']
    ops = ''.join(f'<label><input type="checkbox" name="procura" value="{escape(p)}"> {p}</label>' for p in procura)
    paises = ['Brasil', 'Portugal', 'Itália', 'Alemanha', 'Polônia', 'Ucrânia', 'Espanha', 'República Tcheca', 'Hungria', 'Croácia', 'Líbano', 'Japão', 'Não sei', 'Outro']
    pais_ops = '<option value="">Selecione</option>' + ''.join(f'<option>{p}</option>' for p in paises)
    origens = ['Indicação', 'Instagram', 'Facebook', 'Google', 'Vale-presente', 'Parceiro ou evento', 'Outro']
    orig_ops = '<option value="">Selecione</option>' + ''.join(f'<option>{o}</option>' for o in origens)
    corpo = heroi(L, variante='atlantico', tipo='recorte', imagem_nome='contato-retrato', alt='Mulher sorri e segura o retrato antigo de uma antepassada',
                  topo='<p class="etiqueta">Contato</p>',
                  titulo='Conte a sua história',
                  lead='Com o formulário, chegamos à conversa sabendo o que você procura. Respondemos em até 1 dia útil.',
                  botoes=botao_whats('geral', 'Abrir o WhatsApp', 'botao botao--passaporte')
                  + '<a class="botao botao--contorno" href="#triagem">Preencher o formulário</a>')
    corpo += f'''
<section class="secao" aria-label="Canais e formulário">
  <div class="caixa dupla dupla--topo">
    <div class="pilha pilha--larga">
      <div class="pilha">
        <h2 class="titulo-2">Fale direto</h2>
        <p class="texto-suave">Atendimento online para todo o Brasil, a partir de Guarapuava (PR).</p>
      </div>
      <div class="cartao">
        <h3>WhatsApp</h3>
        <p>(42) 99124-3804</p>
        <div class="botoes">{botao_whats('geral', 'Abrir conversa', 'botao botao--pequeno')}</div>
      </div>
      <div class="cartao"><h3>E-mail</h3><p><a href="mailto:contato@omagenealogia.com.br">contato@omagenealogia.com.br</a></p></div>
      <div class="cartao"><h3>Instagram</h3><p><a href="https://www.instagram.com/omagenealogia/" target="_blank" rel="noopener">@omagenealogia</a></p></div>
      <div class="cartao"><h3>Já é cliente?</h3><p>Acompanhe o seu serviço no <a href="https://app.omagenealogia.com.br" target="_blank" rel="noopener">portal do cliente</a>.</p></div>
    </div>
    <div class="cartao">
      <h2 class="titulo-3">Formulário de triagem</h2>
      <p>Responda o que souber. Ao enviar, a mensagem abre pronta no seu WhatsApp.</p>
      <form id="triagem" class="formulario" data-whatsapp="{WHATS}" novalidate>
        <div class="duas-colunas">
          <div class="campo"><label for="nome">Seu nome *</label><input type="text" id="nome" name="nome" autocomplete="name" required></div>
          <div class="campo"><label for="cidade">Sua cidade e estado *</label><input type="text" id="cidade" name="cidade" autocomplete="address-level2" required></div>
        </div>
        <fieldset class="campo"><legend>O que você procura? *</legend><div class="opcoes">{ops}</div></fieldset>
        <div class="duas-colunas">
          <div class="campo"><label for="antepassado">Nome do antepassado, se for o caso</label><input type="text" id="antepassado" name="antepassado"></div>
          <div class="campo"><label for="pais">País de origem dele</label><select id="pais" name="pais">{pais_ops}</select></div>
        </div>
        <div class="duas-colunas">
          <div class="campo"><label for="ano">Ano aproximado de nascimento ou de chegada ao Brasil</label><input type="text" id="ano" name="ano" inputmode="numeric"></div>
          <div class="campo"><label for="origem">Como você conheceu a OMA? *</label><select id="origem" name="origem" required>{orig_ops}</select></div>
        </div>
        <div class="campo"><label for="documentos">Quais documentos ou fotos você já tem?</label><textarea id="documentos" name="documentos"></textarea></div>
        <p class="aviso-erro" id="erro" tabindex="-1" role="alert">Preencha os campos marcados com * para enviar.</p>
        <div class="botoes"><button class="botao" type="submit">{ICONE_CONVERSA}<span>Enviar pelo WhatsApp</span></button></div>
        <p class="depois-de-enviar" id="depois">Se o WhatsApp não abriu, <a id="link-whatsapp" href="#" target="_blank" rel="noopener">toque aqui para abrir a conversa</a>.</p>
        <p class="pequeno texto-suave">Nada é gravado no site: as respostas vão só para a conversa no WhatsApp. Veja a <a href="{L('privacidade')}">Política de privacidade</a>.</p>
      </form>
    </div>
  </div>
</section>'''
    return dict(caminho='contato', atual='contato', titulo='Contato',
                descricao='Fale com a OMA Genealogia pelo WhatsApp (42) 99124-3804 ou pelo formulário de triagem. Atendimento online para todo o Brasil.',
                corpo=corpo)


# =====================================================================
def privacidade(L):
    secoes = [
        ('1. Quem cuida dos dados', ['A OMA Genealogia é o nome fantasia de 59.927.680 Vitor dos Santos Amaral Stalmann, microempreendedor individual, CNPJ 59.927.680/0001-36, com sede na Rua Quinze de Novembro, 7833, Centro, Guarapuava/PR. A OMA é a controladora dos dados. Para qualquer assunto de privacidade, fale com o titular, Vitor dos Santos Amaral Stalmann, pelo e-mail contato@omagenealogia.com.br ou pelo WhatsApp (42) 99124-3804.']),
    ]
    corpo_txt = f'''
{heroi(L, variante='noite', topo='<p class="etiqueta">Privacidade</p>', titulo='Política de privacidade', lead='Atualizada em 27 de novembro de 2026.')}
<section class="secao">
  <div class="caixa texto-longo">
    <p>Esta política explica como a OMA Genealogia cuida dos dados pessoais de clientes, familiares, entrevistados e de quem fala com ela. A OMA segue a Lei Geral de Proteção de Dados (Lei nº 13.709/2018, a LGPD).</p>

    <h2>1. Quem cuida dos dados</h2>
    <p>{secoes[0][1][0]}</p>

    <h2>2. Que dados a OMA trata</h2>
    <div class="rolagem"><table class="tabela"><thead><tr><th scope="col">De quem</th><th scope="col">Dados</th></tr></thead><tbody>
      <tr><td>Quem fala com a OMA (site, WhatsApp, redes)</td><td>nome, telefone, e-mail e mensagens</td></tr>
      <tr><td>Cliente</td><td>nome, CPF, endereço, e-mail, telefone, dados de pagamento e de nota fiscal</td></tr>
      <tr><td>Família pesquisada</td><td>nomes, datas, lugares, parentesco, certidões e registros, fotos, cartas e histórias</td></tr>
      <tr><td>Entrevistados</td><td>imagem, voz, relato e dados que a pessoa mencionar</td></tr>
      <tr><td>Quem visita o site</td><td>dados técnicos de navegação, como cookies e estatísticas de visita</td></tr>
    </tbody></table></div>
    <p>Documentos antigos podem trazer dados sensíveis, como origem racial ou étnica, religião (em registros paroquiais) e saúde (causa da morte). A OMA trata esses dados só para o serviço contratado, com o consentimento de quem contrata ou dá entrevista.</p>
    <p>Números de cartão ficam com o banco ou a operadora de pagamento. A OMA não os guarda.</p>

    <h2>3. Para que a OMA usa os dados</h2>
    <div class="rolagem"><table class="tabela"><thead><tr><th scope="col">Finalidade</th><th scope="col">Base legal na LGPD</th></tr></thead><tbody>
      <tr><td>Responder contatos e preparar propostas</td><td>procedimentos anteriores ao contrato (art. 7º, V)</td></tr>
      <tr><td>Fazer o serviço contratado</td><td>execução do contrato (art. 7º, V)</td></tr>
      <tr><td>Tratar dados sensíveis que aparecem nos documentos e nas entrevistas</td><td>consentimento específico (art. 11, I)</td></tr>
      <tr><td>Emitir nota fiscal e guardar registros</td><td>obrigação legal (art. 7º, II)</td></tr>
      <tr><td>Enviar novidades e conteúdos por e-mail ou WhatsApp</td><td>consentimento, que pode ser retirado a qualquer momento (art. 7º, I)</td></tr>
      <tr><td>Mostrar trabalhos no portfólio</td><td>consentimento por termo próprio (art. 7º, I)</td></tr>
    </tbody></table></div>
    <p>A OMA não usa os dados para outras finalidades e não toma decisões automatizadas sobre ninguém.</p>

    <h2>4. Com quem a OMA compartilha</h2>
    <ul>
      <li>Cartórios, arquivos, paróquias e órgãos públicos, só com o necessário para a busca.</li>
      <li>Empresas que prestam serviço à OMA e tratam dados em nome dela: armazenamento e organização de arquivos (Google Drive e Notion), site e e-mail (GitHub e Hostinger), banco e pagamentos (Cora), assinatura eletrônica e portal do cliente (Autentique e Netlify), mensagens e anúncios (WhatsApp, Meta e Google) e ferramentas de edição e de inteligência artificial usadas em textos e imagens.</li>
      <li>Tradutores, revisores e editores contratados para um trabalho, sob sigilo.</li>
      <li>Autoridades, quando a lei exigir.</li>
    </ul>
    <p>A OMA não vende dados e não publica dados da família em árvores ou sites públicos sem autorização.</p>

    <h2>5. Dados fora do Brasil</h2>
    <p>Alguns desses serviços guardam dados em servidores fora do Brasil. A OMA só usa empresas que se comprometem a proteger os dados em nível compatível com a LGPD (art. 33).</p>

    <h2>6. Por quanto tempo</h2>
    <div class="rolagem"><table class="tabela"><thead><tr><th scope="col">Dados</th><th scope="col">Prazo de guarda</th></tr></thead><tbody>
      <tr><td>Contrato, nota fiscal e pagamentos</td><td>5 anos após o fim do serviço</td></tr>
      <tr><td>Arquivos do trabalho (documentos, fotos, gravações)</td><td>5 anos após a entrega, salvo pedido para apagar antes</td></tr>
      <tr><td>Contatos que não viraram contrato</td><td>2 anos após a última conversa</td></tr>
      <tr><td>Lista de novidades</td><td>até a pessoa pedir para sair</td></tr>
    </tbody></table></div>
    <p>Depois desses prazos, os dados são apagados ou anonimizados.</p>

    <h2>7. Como a OMA protege os dados</h2>
    <ul>
      <li>Só o titular da OMA tem acesso; prestadores, apenas quando preciso e sob sigilo.</li>
      <li>Senhas fortes e verificação em duas etapas nas contas usadas.</li>
      <li>Cópia de segurança em HD externo guardado em local seguro.</li>
      <li>Originais físicos guardados conforme o Termo de guarda de acervo.</li>
    </ul>
    <p>Se houver um incidente de segurança que possa causar risco ou dano relevante, a OMA avisa as pessoas afetadas e a Autoridade Nacional de Proteção de Dados (art. 48).</p>

    <h2>8. Seus direitos</h2>
    <p>Você pode pedir à OMA, a qualquer momento (art. 18):</p>
    <ul>
      <li>confirmação de que ela trata seus dados e acesso a eles;</li>
      <li>correção de dados incompletos, inexatos ou desatualizados;</li>
      <li>anonimização, bloqueio ou eliminação de dados desnecessários ou tratados em desacordo com a lei;</li>
      <li>portabilidade dos dados;</li>
      <li>eliminação dos dados tratados com consentimento;</li>
      <li>informação sobre com quem ela compartilha os dados e sobre a possibilidade de não consentir;</li>
      <li>revogação do consentimento.</li>
    </ul>
    <p>Peça pelo e-mail contato@omagenealogia.com.br ou pelo WhatsApp (42) 99124-3804. A OMA responde em até 15 dias. Você também pode reclamar à Autoridade Nacional de Proteção de Dados.</p>

    <h2>9. Crianças e adolescentes</h2>
    <p>Dados de menores de 18 anos, como netos numa árvore, só entram num trabalho com autorização de um responsável e no interesse deles (art. 14).</p>

    <h2>10. Familiares que não contrataram</h2>
    <p>Pessoas vivas que aparecem numa pesquisa podem pedir à OMA informação, correção ou retirada dos seus dados dos materiais que ainda estão com ela.</p>

    <h2>11. Mudanças</h2>
    <p>A OMA pode atualizar esta política. A data no topo indica a versão em vigor.</p>
  </div>
</section>'''
    return dict(caminho='privacidade', atual='privacidade', titulo='Política de privacidade',
                descricao='Como a OMA Genealogia cuida dos dados pessoais de clientes, familiares, entrevistados e de quem fala com ela, conforme a LGPD.',
                corpo=corpo_txt)


# =====================================================================
def nao_encontrada(L):
    corpo = heroi(L, variante='atlantico', topo='<p class="etiqueta">Erro 404</p>',
                  titulo='Página não encontrada',
                  lead='Procuramos em todos os arquivos e esta página não apareceu. Ela pode ter mudado de endereço.',
                  botoes=f'<a class="botao" href="{L()}">Ir para o início</a><a class="botao botao--contorno" href="{L("servicos")}">Ver os serviços</a>',
                  lado=f'<div class="heroi__oma">{_oma(L, "oma-tres-quartos", "A Oma, boneca de feltro, procura com a lupa", carregar="eager")}</div>')
    return dict(caminho='404', atual='', titulo='Página não encontrada',
                descricao='Esta página não foi encontrada no site da OMA Genealogia.', corpo=corpo)


PAGINAS = [inicio, servicos, pesquisa, documentacao, memoria, empresas, vale_presente, como_funciona, sobre, duvidas, contato, privacidade, nao_encontrada]
