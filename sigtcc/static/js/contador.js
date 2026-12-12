/*
  Contador de caracteres restantes, escrito do zero (nenhum código do protótipo). Só interface:
  para cada campo com data-contador, mostra abaixo dele quantos caracteres ainda cabem e atualiza
  durante a digitação. Campo desabilitado (somente leitura) não ganha contador. A regra do limite
  continua no formulário (maxlength no navegador e max_length no servidor).
  [US-13][RBN-CAD-07.1][FR-001] (passo 2 e E3 da US-13)

  Aviso de limite (spec 006, FR-055; Q-163; DF-45-01 a 03, DF-19-01 e 02, DF-61-01 e 02,
  DF-62-01): o limite vem do maxlength (ou do valor de data-contador, se não houver). Se o campo
  tem data-limite-msg (texto de mensagens.py, posto pelo formulário), ao chegar a 0 o contador
  fica em vermelho e a mensagem aparece junto ao campo, anunciada pelo aria-live; ao apagar, o
  aviso some. Campos sem data-limite-msg mantêm só o contador, como antes.
  [US-19][US-45][RBN-CAD-10.3][RBN-CAD-11.1][RBN-CAD-11.2]
*/
(function () {
  "use strict";

  function ligarContador(campo) {
    if (!("value" in campo) || campo.disabled) return;
    var limite =
      parseInt(campo.getAttribute("maxlength"), 10) ||
      parseInt(campo.getAttribute("data-contador"), 10);
    if (!limite) return;
    var mensagem = campo.getAttribute("data-limite-msg");
    var saida = document.createElement("div");
    saida.className = "dica contador";
    saida.setAttribute("aria-live", "polite");
    campo.insertAdjacentElement("afterend", saida);
    // UX-14: com o contador ativo, a dica fixa "Até N caracteres" seria repetição; sem JavaScript
    // ela continua visível.
    var dicaFixa = document.getElementById((campo.id || "") + "_helptext");
    if (dicaFixa && /caracteres/i.test(dicaFixa.textContent)) dicaFixa.hidden = true;
    var aviso = null;
    // O mesmo texto já veio do servidor (campo.html, .msg-erro)? Então não repete o aviso.
    var doServidor = Array.prototype.some.call(
      campo.parentElement.querySelectorAll(".msg-erro"),
      function (erro) { return erro.textContent.trim() === mensagem; }
    );
    if (mensagem && !doServidor) {
      aviso = document.createElement("div");
      aviso.className = "msg-erro";
      aviso.hidden = true;
      aviso.textContent = mensagem;
      aviso.id = (campo.id || campo.name) + "-limite";
      aviso.setAttribute("aria-live", "polite");
      saida.insertAdjacentElement("afterend", aviso);
    }
    function atualizar() {
      var restantes = Math.max(limite - campo.value.length, 0);
      saida.textContent = "Caracteres restantes: " + restantes;
      if (!mensagem) return;
      var esgotado = restantes === 0;
      saida.classList.toggle("esgotado", esgotado);
      if (!aviso) return;
      aviso.hidden = !esgotado;
      if (esgotado) campo.setAttribute("aria-describedby", aviso.id);
      else campo.removeAttribute("aria-describedby");
    }
    campo.addEventListener("input", atualizar);
    atualizar();
  }

  document.querySelectorAll("[data-contador]").forEach(ligarContador);
})();
