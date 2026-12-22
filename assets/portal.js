(function () {
  "use strict";

  /* Fachada click-to-play: o iframe do jogo (Godot, ~10 MB de wasm) só é
     injetado depois do clique. Isso evita baixar o jogo antes da hora e
     faz o áudio nascer de um gesto do usuário, como os navegadores pedem. */
  var fachada = document.querySelector(".fachada[data-jogo-src]");
  if (fachada) {
    fachada.addEventListener("click", function () {
      var iframe = document.createElement("iframe");
      iframe.src = fachada.getAttribute("data-jogo-src");
      iframe.title = fachada.getAttribute("data-jogo-titulo") || "Jogo";
      iframe.setAttribute("allow", "fullscreen; autoplay");
      iframe.setAttribute("allowfullscreen", "");
      iframe.setAttribute("loading", "eager");
      fachada.replaceWith(iframe);
      iframe.focus();
    });
  }

  /* Botão de tela cheia da moldura do jogo. */
  var botaoTelaCheia = document.querySelector("[data-tela-cheia]");
  if (botaoTelaCheia) {
    botaoTelaCheia.addEventListener("click", function () {
      var moldura = document.querySelector(".moldura");
      if (!moldura) return;
      if (document.fullscreenElement) {
        document.exitFullscreen();
      } else if (moldura.requestFullscreen) {
        moldura.requestFullscreen();
      }
    });
  }

  /* Busca por nome + filtro por categoria na vitrine completa (home). */
  var busca = document.getElementById("busca-jogo");
  var grade = document.getElementById("grade-jogos");
  if (busca && grade) {
    var cards = Array.prototype.slice.call(grade.querySelectorAll(".card"));
    var filtros = Array.prototype.slice.call(document.querySelectorAll(".filtro[data-categoria]"));
    var vazio = document.getElementById("sem-resultado");
    var categoriaAtual = "todos";

    function normalizar(texto) {
      return texto.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    }

    function aplicar() {
      var termo = normalizar(busca.value.trim());
      var visiveis = 0;
      cards.forEach(function (card) {
        var nome = normalizar(card.getAttribute("data-nome") || "");
        var categoria = card.getAttribute("data-categoria") || "";
        var mostra =
          (categoriaAtual === "todos" || categoria === categoriaAtual) &&
          (termo === "" || nome.indexOf(termo) !== -1);
        card.hidden = !mostra;
        if (mostra) visiveis += 1;
      });
      if (vazio) vazio.hidden = visiveis !== 0;
    }

    busca.addEventListener("input", aplicar);
    filtros.forEach(function (botao) {
      botao.addEventListener("click", function () {
        categoriaAtual = botao.getAttribute("data-categoria");
        filtros.forEach(function (b) {
          b.setAttribute("aria-pressed", b === botao ? "true" : "false");
        });
        aplicar();
      });
    });
  }
})();
