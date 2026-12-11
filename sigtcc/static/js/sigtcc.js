/*
  Comportamento de tela do SIGTCC, escrito do zero (nenhum código do protótipo).
  Só interface: abrir e fechar o menu lateral, fechar avisos temporários e mostrar os ícones
  quando a fonte carrega. Nenhuma regra de negócio.
  [FR-024] research A14
*/
(function () {
  "use strict";

  // Mostra os ícones só depois que a fonte Material Symbols carrega.
  function ativarIcones() {
    if (!document.fonts || !document.fonts.load) {
      document.body.classList.add("icones");
      return;
    }
    document.fonts
      .load('24px "Material Symbols Outlined"', "home")
      .then(function (fontes) {
        if (fontes.length) document.body.classList.add("icones");
      })
      .catch(function () {});
  }

  // Botão da barra superior abre e fecha o menu lateral. Em telas estreitas (até 900 px) o menu
  // começa recolhido, recolhe ao redimensionar, e fecha com Escape ou clique no fundo escurecido
  // (UX-10). Só interface.
  function ligarMenuLateral() {
    var botao = document.querySelector("[data-alternar-menu]");
    var gaveta = document.getElementById("menu-lateral");
    if (!botao || !gaveta) return;
    var estreita = window.matchMedia("(max-width: 900px)");
    var fundo = document.createElement("div");
    fundo.className = "drawer-backdrop";
    fundo.hidden = true;
    gaveta.parentNode.insertBefore(fundo, gaveta.nextSibling);

    function atualizar() {
      var oculto = gaveta.classList.contains("oculto");
      botao.setAttribute("aria-expanded", String(!oculto));
      fundo.hidden = oculto || !estreita.matches;
    }
    function fechar(devolverFoco) {
      gaveta.classList.add("oculto");
      atualizar();
      if (devolverFoco) botao.focus();
    }

    if (estreita.matches) gaveta.classList.add("oculto");
    atualizar();
    botao.addEventListener("click", function () {
      gaveta.classList.toggle("oculto");
      atualizar();
    });
    fundo.addEventListener("click", function () {
      fechar(true);
    });
    document.addEventListener("keydown", function (evento) {
      if (evento.key === "Escape" && estreita.matches && !gaveta.classList.contains("oculto")) {
        fechar(true);
      }
    });
    var aoMudar = function (evento) {
      if (evento.matches) gaveta.classList.add("oculto");
      else gaveta.classList.remove("oculto");
      atualizar();
    };
    if (estreita.addEventListener) estreita.addEventListener("change", aoMudar);
    else if (estreita.addListener) estreita.addListener(aoMudar);
  }

  // UX-07: campo marcado com erro no servidor (.com-erro) também recebe aria-invalid.
  function marcarCamposInvalidos() {
    document.querySelectorAll(".campo.com-erro input, .campo.com-erro select, .campo.com-erro textarea").forEach(function (campo) {
      if (!campo.hasAttribute("aria-invalid")) campo.setAttribute("aria-invalid", "true");
    });
  }

  // Botão "x" fecha o aviso; avisos de sucesso somem sozinhos depois de alguns segundos.
  function ligarAvisos() {
    document.querySelectorAll("[data-fechar-aviso]").forEach(function (botao) {
      botao.addEventListener("click", function () {
        botao.closest(".alerta").remove();
      });
    });
    document.querySelectorAll(".alerta.sucesso[data-temporario]").forEach(function (aviso) {
      window.setTimeout(function () {
        aviso.remove();
      }, 8000);
    });
  }

  // Spec 002: mostra o campo Curso Coordenado só com a caixa "Coordenador de Curso" marcada. Só
  // apresentação: sem JavaScript o campo fica visível e o servidor o ignora sem a caixa (C6).
  function ligarCursoCoordenado() {
    document.querySelectorAll("[data-mostra-se-marcado]").forEach(function (bloco) {
      var caixa = document.getElementById(bloco.getAttribute("data-mostra-se-marcado"));
      if (!caixa) return;
      var atualizar = function () {
        bloco.hidden = !caixa.checked;
      };
      caixa.addEventListener("change", atualizar);
      atualizar();
    });
  }

  // Spec 002: desabilita o botão depois do primeiro envio (ex.: Prorrogar), contra clique duplo.
  function ligarEnvioUnico() {
    document.querySelectorAll("form[data-envio-unico]").forEach(function (formulario) {
      formulario.addEventListener("submit", function () {
        formulario.querySelectorAll("button[type=submit]").forEach(function (botao) {
          botao.disabled = true;
        });
      });
    });
  }

  // Spec 002: o filtro de Curso aplica ao escolher (sem JavaScript, há o botão "Filtrar").
  function ligarEnvioAoMudar() {
    document.querySelectorAll("select[data-envia-ao-mudar]").forEach(function (lista) {
      lista.addEventListener("change", function () {
        lista.form.submit();
      });
    });
  }

  // DF-11-01: botão próprio de mostrar/ocultar a senha (widget CampoSenha), igual em todos os
  // navegadores. Só apresentação: sem JavaScript o botão fica escondido e o campo, mascarado.
  // [US-10][US-11][US-12][FR-024]
  function ligarMostrarSenha() {
    document.querySelectorAll("[data-mostrar-senha]").forEach(function (botao) {
      var campo = document.getElementById(botao.getAttribute("aria-controls"));
      if (!campo) return;
      var icone = botao.querySelector(".ms");
      botao.hidden = false;
      botao.addEventListener("click", function () {
        var mostrar = campo.type === "password";
        campo.type = mostrar ? "text" : "password";
        botao.setAttribute("aria-pressed", String(mostrar));
        botao.setAttribute("aria-label", mostrar ? "Ocultar senha" : "Mostrar senha");
        if (icone) icone.textContent = mostrar ? "visibility_off" : "visibility";
      });
      // Ao enviar, volta a mascarar (o navegador não guarda a senha como texto comum).
      if (campo.form) {
        campo.form.addEventListener("submit", function () {
          campo.type = "password";
        });
      }
    });
  }

  // UX-15: filtro rápido dos blocos de alunos da turma (nome, matrícula e Status do TCC). Só
  // apresentação: o servidor já enviou todos os alunos.
  function ligarFiltroAlunos() {
    var barra = document.querySelector("[data-filtro-alunos]");
    if (!barra) return;
    var blocos = Array.prototype.slice.call(document.querySelectorAll("[data-aluno]"));
    var busca = barra.querySelector("[data-busca-aluno]");
    var status = barra.querySelector("[data-status-aluno]");
    var contador = barra.querySelector("[data-contador-alunos]");
    barra.hidden = false;
    function aplicar() {
      var termo = busca.value.trim().toLowerCase();
      var mostrados = 0;
      blocos.forEach(function (bloco) {
        var ok =
          (!termo || bloco.getAttribute("data-busca").indexOf(termo) !== -1) &&
          (!status.value || bloco.getAttribute("data-status") === status.value);
        bloco.hidden = !ok;
        if (ok) mostrados += 1;
      });
      contador.textContent = "Mostrando " + mostrados + " de " + blocos.length + " alunos";
    }
    busca.addEventListener("input", aplicar);
    status.addEventListener("change", aplicar);
    aplicar();
  }

  document.addEventListener("DOMContentLoaded", function () {
    ativarIcones();
    ligarMenuLateral();
    ligarFiltroAlunos();
    marcarCamposInvalidos();
    ligarAvisos();
    ligarCursoCoordenado();
    ligarEnvioUnico();
    ligarEnvioAoMudar();
    ligarMostrarSenha();
  });
})();
