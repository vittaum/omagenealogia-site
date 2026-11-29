/* OMA Genealogia · site · menu, datas da campanha e formulário de triagem */
(function () {
  // Menu no celular
  var botao = document.querySelector('.abrir-menu');
  var menu = document.getElementById('menu');
  if (botao && menu) {
    botao.addEventListener('click', function () {
      var aberto = menu.classList.toggle('aberto');
      botao.setAttribute('aria-expanded', aberto ? 'true' : 'false');
      botao.textContent = aberto ? 'Fechar' : 'Menu';
    });
  }

  // Conteúdo com data: data-ate some na data indicada; data-desde aparece a partir dela
  var hoje = new Date();
  var hojeTxt = hoje.getFullYear() + '-' + String(hoje.getMonth() + 1).padStart(2, '0') + '-' + String(hoje.getDate()).padStart(2, '0');
  document.querySelectorAll('[data-ate]').forEach(function (el) {
    if (hojeTxt >= el.getAttribute('data-ate')) el.hidden = true;
  });
  document.querySelectorAll('[data-desde]').forEach(function (el) {
    if (hojeTxt >= el.getAttribute('data-desde')) el.hidden = false;
  });

  // Formulário de triagem: monta a mensagem e abre o WhatsApp. Nada é gravado no site.
  var form = document.getElementById('triagem');
  if (!form) return;
  var numero = form.getAttribute('data-whatsapp');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var v = function (nome) { var c = form.elements[nome]; return c ? String(c.value || '').trim() : ''; };
    var procura = [].slice.call(form.querySelectorAll('input[name="procura"]:checked')).map(function (i) { return i.value; });
    var ok = v('nome') && v('cidade') && procura.length && v('origem');
    document.getElementById('erro').classList.toggle('visivel', !ok);
    if (!ok) { document.getElementById('erro').focus(); return; }
    var linhas = ['Olá, OMA! 👋 Preenchi a triagem no site:', '', 'Nome: ' + v('nome'), 'Cidade: ' + v('cidade'), 'Procuro: ' + procura.join(', ')];
    if (v('antepassado')) linhas.push('Antepassado: ' + v('antepassado'));
    if (v('pais')) linhas.push('País de origem: ' + v('pais'));
    if (v('ano')) linhas.push('Ano aproximado: ' + v('ano'));
    if (v('documentos')) linhas.push('Documentos que já tenho: ' + v('documentos'));
    linhas.push('Como conheci a OMA: ' + v('origem'));
    linhas.push('', 'Podemos conversar? 🌳');
    var url = 'https://wa.me/' + numero + '?text=' + encodeURIComponent(linhas.join('\n'));
    var aviso = document.getElementById('depois');
    var link = document.getElementById('link-whatsapp');
    if (link) link.href = url;
    if (aviso) aviso.classList.add('visivel');
    // abre a conversa numa aba nova; se o navegador bloquear, o link do aviso continua disponível
    try { var aba = window.open(url, '_blank'); if (aba) aba.opener = null; } catch (erro) { /* usa o link */ }
  });
})();
