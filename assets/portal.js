(function () {
  "use strict";

  /* Eventos para o GTM (dataLayer definido no head pelo gerador).
     Sem consentimento, o container não carrega e nada sai daqui. */
  function evento(nome, dados) {
    if (window.nuvemEvento) window.nuvemEvento(nome, dados);
  }

  function jogarClique(slug, nome, origem) {
    evento("jogar_clique", {
      jogo_slug: slug || "",
      jogo_nome: nome || "",
      origem: origem || ""
    });
  }

  /* Botões Jogar dos cards e "Abrir em nova aba" da página do jogo. */
  var botoesJogar = document.querySelectorAll("[data-jogar-clique]");
  Array.prototype.forEach.call(botoesJogar, function (botao) {
    botao.addEventListener("click", function () {
      jogarClique(
        botao.getAttribute("data-jogo-slug"),
        botao.getAttribute("data-jogo-nome"),
        botao.getAttribute("data-origem")
      );
    });
  });

  /* Listagem de categoria aberta. */
  var mainCategoria = document.querySelector("[data-categoria-vista]");
  if (mainCategoria) {
    evento("categoria_vista", {
      categoria: mainCategoria.getAttribute("data-categoria-vista"),
      categoria_nome: mainCategoria.getAttribute("data-categoria-nome"),
      origem: "listagem"
    });
  }

  /* Fachada click-to-play: o iframe do jogo (Godot, ~10 MB de wasm) só é
     injetado depois do clique. Isso evita baixar o jogo antes da hora e
     faz o áudio nascer de um gesto do usuário, como os navegadores pedem.
     Dois caminhos de primeira classe: "Jogar agora" carrega na página e
     "Jogar em tela cheia" carrega e já pede fullscreen na moldura. */
  var fachada = document.querySelector(".fachada[data-jogo-src]");
  var moldura = document.querySelector(".moldura");
  var aviso = document.querySelector("[data-aviso-tela-cheia]");

  function carregarJogo() {
    if (!fachada || !fachada.parentNode) return null;
    var iframe = document.createElement("iframe");
    iframe.src = fachada.getAttribute("data-jogo-src");
    iframe.title = fachada.getAttribute("data-jogo-titulo") || "Jogo";
    iframe.setAttribute("allow", "fullscreen; autoplay");
    iframe.setAttribute("allowfullscreen", "");
    iframe.setAttribute("loading", "eager");
    fachada.replaceWith(iframe);
    fachada = null;
    iframe.focus();
    return iframe;
  }

  function elementoEmTelaCheia() {
    return document.fullscreenElement || document.webkitFullscreenElement || null;
  }

  /* Fullscreen mira o contêiner da moldura (não só o iframe) para manter
     a proporção de celular centralizada com fundo escuro. No iOS Safari,
     que não tem fullscreen de elemento, a alternativa é abrir o jogo em
     nova aba, com aviso discreto na página. */
  function pedirTelaCheia() {
    if (!moldura) return;
    if (elementoEmTelaCheia()) {
      if (document.exitFullscreen) document.exitFullscreen();
      else if (document.webkitExitFullscreen) document.webkitExitFullscreen();
      return;
    }
    var pedir = moldura.requestFullscreen || moldura.webkitRequestFullscreen;
    if (!pedir) {
      abrirEmNovaAba();
      return;
    }
    try {
      var resultado = pedir.call(moldura);
      if (resultado && resultado.catch) {
        resultado.catch(function () { abrirEmNovaAba(); });
      }
    } catch (erro) {
      abrirEmNovaAba();
    }
  }

  function abrirEmNovaAba() {
    var link = document.querySelector(".palco-acoes a[target='_blank']");
    if (aviso) aviso.hidden = false;
    if (link) window.open(link.href, "_blank", "noopener");
  }

  if (fachada) {
    var botaoJogar = fachada.querySelector("[data-jogar]");
    var botaoJogarTelaCheia = fachada.querySelector("[data-jogar-tela-cheia]");
    if (botaoJogar) {
      botaoJogar.addEventListener("click", function () {
        jogarClique(fachada.getAttribute("data-jogo-slug"),
                    fachada.getAttribute("data-jogo-nome"), "fachada");
        carregarJogo();
      });
    }
    if (botaoJogarTelaCheia) {
      botaoJogarTelaCheia.addEventListener("click", function () {
        jogarClique(fachada.getAttribute("data-jogo-slug"),
                    fachada.getAttribute("data-jogo-nome"), "fachada-tela-cheia");
        carregarJogo();
        pedirTelaCheia();
      });
    }
  }

  /* Botão de tela cheia abaixo da moldura, sempre visível. Se o jogo
     ainda não carregou, carrega primeiro e depois pede fullscreen. */
  var botaoTelaCheia = document.querySelector("[data-tela-cheia]");
  if (botaoTelaCheia) {
    botaoTelaCheia.addEventListener("click", function () {
      if (fachada) carregarJogo();
      pedirTelaCheia();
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
        if (categoriaAtual !== "todos") {
          evento("categoria_vista", {
            categoria_nome: categoriaAtual,
            origem: "filtro"
          });
        }
        filtros.forEach(function (b) {
          b.setAttribute("aria-pressed", b === botao ? "true" : "false");
        });
        aplicar();
      });
    });
  }
})();
