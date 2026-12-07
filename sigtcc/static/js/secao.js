/*
  Abre a aba Meu TCC já na seção indicada por ?secao= (orientacao, atas ou publicacao), escrito
  do zero (nenhum código do protótipo). O fragmento # se perde no POST do login; o parâmetro
  sobrevive ao "next" da spec 003 (research R12). Sem o parâmetro, com outro valor ou sem
  JavaScript, a página abre normalmente no topo.
  DF-45-04 (CT-45-22): as mensagens do topo (includes/mensagens.html, [data-mensagem]) ficavam
  fora da tela depois da rolagem, como a MO-25 do coorientador externo reaproveitado. Antes de
  rolar, elas passam para o início da seção, logo abaixo do título.
  [US-17][US-19][US-45][US-46][FR-042][research R12]
*/
(function () {
  "use strict";

  var SECOES = ["orientacao", "atas", "publicacao"];
  var secao = new URLSearchParams(window.location.search).get("secao");
  if (SECOES.indexOf(secao) === -1) return;
  var alvo = document.getElementById(secao);
  if (!alvo) return;
  var titulo = alvo.querySelector(":scope > .sec-tit");
  var depois = titulo ? titulo.nextSibling : alvo.firstChild;
  document.querySelectorAll("[data-mensagem]").forEach(function (mensagem) {
    alvo.insertBefore(mensagem, depois);
  });
  alvo.scrollIntoView({ block: "start" });
})();
