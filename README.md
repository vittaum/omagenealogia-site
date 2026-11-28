# Site da OMA Genealogia

Site estático de [omagenealogia.com.br](https://omagenealogia.com.br), publicado pelo GitHub Pages a partir da branch `main`. O domínio está no arquivo `CNAME`.

## Como está organizado

- `index.html`, uma pasta por página e `404.html`. As páginas são `servicos/`, `pesquisa/`, `documentacao/`, `memoria/`, `empresas/`, `vale-presente/`, `como-funciona/`, `sobre/`, `duvidas/`, `contato/` e `privacidade/`.
- `assets/style.css`: a identidade visual do site, com as cores, a Halo Grotesk PT nos títulos (só a primeira letra maiúscula), a Roboto no texto e os grafismos.
- `assets/site.js`: o menu do celular, a faixa de Natal por data e o formulário de triagem. O formulário abre a conversa no WhatsApp e não grava nada no site.
- `assets/fonts/`: as fontes ficam no próprio site, sem Google Fonts.
- `assets/img/`: as fotos em duotone, a Oma e o retrato de Albertina.
- `fonte/`: o gerador das páginas.

## Como mudar um texto

1. Os textos ficam em `fonte/paginas.py`. O topo, o rodapé, os botões, as mensagens do WhatsApp e os grafismos ficam em `fonte/componentes.py`.
2. Para gerar as páginas, rode na raiz do repositório `python3 fonte/gerar.py site .`. É preciso ter o Python 3 e o Pillow instalados.
3. Para ver o site sem servidor, rode `python3 fonte/gerar.py previa /tmp/previa assets` e abra `/tmp/previa/index.html`.

## Datas automáticas

- A faixa e os vales de Natal saem sozinhos em 24/12/2026, pelo atributo `data-ate`.
- No lugar deles entra o aviso de que os vales de Natal foram até 23/12, pelo atributo `data-desde`.

## Créditos

- A fonte Halo Grotesk é de liccibeam (CC BY 4.0), com acentos do português adicionados pela OMA.
- A Roboto e a Roboto Mono são fontes livres do Google Fonts.
- As fotos de pessoas são imagens ilustrativas geradas por IA. A exceção é o retrato de Albertina Gertrudes Stalmann, publicado com autorização da família.
