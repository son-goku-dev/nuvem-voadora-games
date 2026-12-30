#!/usr/bin/env python3
"""Gera o portal Nuvem Voadora Games (home + páginas internas + SEO/GEO).

Uso: python3 tools/gerar.py
Ao entrar jogo novo: adicione uma entrada em JOGOS e rode de novo.
Os arquivos gerados são HTML/XML/TXT puros, sem build step no deploy.
"""
import html
import json
import os
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conteudo import CATEGORIA_INFO, CREDITOS, GUIAS, POSTS, REDIRECTS_POSTS  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMINIO = "https://nuvemvoadoragames.com.br"
JOGOS_BASE = "https://son-goku-dev.github.io"
THUMB_BASE = "https://son-goku-dev.github.io/nuvem-voadora-studios/assets"
PORTFOLIO = "https://son-goku-dev.github.io/nuvem-voadora-studios/"
GITHUB = "https://github.com/son-goku-dev"
LASTMOD = "2026-12-22"
GTM_ID = "GTM-NF4V6H4D"

# GTM com consentimento LGPD: o container só é baixado depois do aceite
# no banner (escolha salva em localStorage). Antes disso, só o dataLayer
# existe e os eventos ficam enfileirados; se recusar, nada é enviado.
# O noscript padrão só dispara em navegador sem JavaScript, onde o
# banner não tem como rodar.
GTM_HEAD = """
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('consent', 'default', {
  'ad_storage': 'denied',
  'ad_user_data': 'denied',
  'ad_personalization': 'denied',
  'analytics_storage': 'denied'
});
window.nuvemEvento = function (nome, dados) {
  var evento = {event: nome};
  if (dados) { for (var k in dados) { evento[k] = dados[k]; } }
  window.dataLayer.push(evento);
};
(function () {
  var CHAVE = 'nv-consentimento-analytics';
  var carregado = false;
  function escolha() {
    try { return window.localStorage.getItem(CHAVE); } catch (e) { return null; }
  }
  function carregarGTM() {
    if (carregado) return;
    carregado = true;
    window.dataLayer.push({'gtm.start': new Date().getTime(), event: 'gtm.js'});
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtm.js?id=__GTM_ID__';
    document.head.appendChild(s);
  }
  function fecharBanner() {
    var b = document.getElementById('nv-consentimento');
    if (b) b.remove();
  }
  function decidir(aceito) {
    try { window.localStorage.setItem(CHAVE, aceito ? 'aceito' : 'recusado'); } catch (e) {}
    gtag('consent', 'update', {
      'analytics_storage': aceito ? 'granted' : 'denied'
    });
    if (aceito) carregarGTM();
    fecharBanner();
  }
  function mostrarBanner() {
    if (document.getElementById('nv-consentimento')) return;
    var banner = document.createElement('div');
    banner.id = 'nv-consentimento';
    banner.className = 'nv-consentimento';
    banner.setAttribute('role', 'region');
    banner.setAttribute('aria-label', 'Consentimento de cookies de medição');
    banner.innerHTML =
      '<p>A gente usa cookies de medição para saber quais jogos o pessoal joga ' +
      'e melhorar o portal. Nada de anúncio, nada vendido.</p>' +
      '<div class="nv-consentimento-acoes">' +
      '<button type="button" class="botao" data-consentimento="aceitar">Aceitar</button>' +
      '<button type="button" class="botao claro" data-consentimento="recusar">Agora não</button>' +
      '</div>';
    document.body.appendChild(banner);
    banner.querySelector('[data-consentimento="aceitar"]')
      .addEventListener('click', function () { decidir(true); });
    banner.querySelector('[data-consentimento="recusar"]')
      .addEventListener('click', function () { decidir(false); });
  }
  window.nuvemReverConsentimento = mostrarBanner;
  if (escolha() === 'aceito') {
    gtag('consent', 'update', {'analytics_storage': 'granted'});
    carregarGTM();
  }
  document.addEventListener('DOMContentLoaded', function () {
    if (!escolha()) mostrarBanner();
    var rever = document.querySelectorAll('[data-rever-consentimento]');
    for (var i = 0; i < rever.length; i++) {
      rever[i].addEventListener('click', mostrarBanner);
    }
  });
})();
</script>
""".replace("__GTM_ID__", GTM_ID)

GTM_NOSCRIPT = (
    '<noscript><iframe src="https://www.googletagmanager.com/ns.html?id='
    + GTM_ID
    + '" height="0" width="0" style="display:none;visibility:hidden" '
    'title="Google Tag Manager"></iframe></noscript>\n'
)

# slug, nome, gênero (rótulo), categoria (filtro), descrição curta (card),
# descrição expandida (página interna), como joga, alt da thumb, destaque?
JOGOS = [
    ("torre-infinita", "Torre Infinita", "Empilhar · Um toque", "Habilidade",
     "Empilhe blocos com um toque e suba até a noite estrelada.",
     "Um bloco desliza de um lado para o outro e você decide a hora de soltar. O pedaço que sobra cai, a torre vai afinando e o céu muda do dia para o pôr do sol e para a noite estrelada conforme você sobe. Acertos perfeitos em sequência devolvem largura ao bloco, então a partida é uma negociação constante entre pressa e precisão.",
     "Toque, clique ou aperte Espaço para soltar o bloco. Quanto mais alinhado com o de baixo, melhor: acerto perfeito rende combo e recupera largura.",
     "Torre Infinita: blocos coloridos empilhados contra o céu", False),

    ("merge-de-frutas", "Merge de Frutas", "Fusão · Física", "Puzzle",
     "Funda frutas iguais até formar a melancia gigante.",
     "Você solta frutas dentro de uma caixa e duas iguais se fundem na próxima da evolução: cereja vira morango, morango vira uva, e assim por diante até a melancia. A física faz a pilha rolar e se acomodar de jeitos imprevisíveis, e se a caixa transbordar por tempo demais, a partida acaba.",
     "Arraste para mirar e solte para deixar a fruta cair. Junte duas frutas iguais para fundir e tente não passar da linha de perigo.",
     "Merge de Frutas: frutas fofas empilhadas dentro de uma caixa", False),

    ("blocos-de-encaixe", "Blocos de Encaixe", "Puzzle · Grade 8x8", "Puzzle",
     "Complete linhas e colunas na grade 8x8.",
     "Três peças por vez, uma grade de 8 por 8 e nenhuma peça gira: o desafio é achar lugar para tudo antes de travar. Completar linhas e colunas limpa espaço e rende pontos, com bônus para quem limpa várias de uma vez ou volta a pontuar depois de uma sequência seca.",
     "Arraste cada peça da bandeja para a grade. Complete linhas ou colunas inteiras para limpá-las e abrir espaço.",
     "Blocos de Encaixe: grade 8 por 8 com peças coloridas", False),

    ("sobrevivente-de-ondas", "Sobrevivente de Ondas", "Sobrevivência · Ondas", "Ação",
     "A Rá lança aviões de papel contra formigas de papelão e tesouras. Sobreviva às páginas e monte sua build.",
     "Na folha pautada da Floresta de Papel, formigas de papelão, tesouras enferrujadas, gotas de tinta e caixas FRÁGIL vêm de todos os lados em páginas de 30 segundos, e a Rá, a raposa de papel kraft, lança aviões de papel sozinha no alvo mais próximo: seu trabalho é se posicionar, coletar as estrelas de papel e escolher os upgrades a cada nível. A cada cinco páginas aparece a Tesoura-Mestra, e a build que você monta decide até onde a partida vai.",
     "Arraste o dedo para mover com o joystick virtual. Os aviões de papel voam sozinhos; ao subir de nível, escolha um de três upgrades.",
     "Sobrevivente de Ondas: Rá, a raposa de papel kraft, cercada por formigas de papelão numa folha pautada", True),

    ("defesa-merge", "Defesa Merge", "Defesa · Fusão de torres", "Estratégia",
     "Funda torres iguais e proteja o castelo.",
     "Inimigos seguem o caminho até o castelo e você compra torres de flecha, canhão e gelo para barrar o avanço. Duas torres iguais se fundem numa mais forte, e você escolhe onde cada torre nova entra, inclusive fundindo direto na compra. As ondas apertam, os chefões chegam a cada cinco, e o castelo tem dez pontos de vida.",
     "Toque em comprar, escolha a base livre no tabuleiro e confirme. Arraste torres iguais uma sobre a outra para fundir e subir de nível.",
     "Defesa Merge: torres defendendo um castelo de ondas de inimigos", False),

    ("corredor-de-faixas", "Corredor de Faixas", "Corrida · Desvio", "Corrida",
     "Desvie, colete moedas e raspe nos obstáculos.",
     "Uma corrida infinita em três faixas sobre uma pista flutuante nas nuvens. Cones, barreiras e caixas sempre deixam uma faixa livre, as moedas marcam o caminho seguro e passar raspando num obstáculo rende bônus de combo. Ímã, escudo e turbo aparecem pelo caminho para salvar ou acelerar a corrida.",
     "Deslize o dedo para os lados ou toque nas laterais da tela para trocar de faixa. Um deslize muda uma faixa só.",
     "Corredor de Faixas: pista em perspectiva com três faixas e obstáculos", False),

    ("cliqueiro-idle", "Cliqueiro Idle", "Idle · Negócio", "Idle",
     "Da barraquinha ao império gastronômico, um toque por vez.",
     "Você começa com uma barraquinha de lanches e cada toque vende um pedido. Com as moedas, compra carrinhos, food trucks, restaurantes e franquias que vendem sozinhos, desbloqueia melhorias e metas, e pode reiniciar com estrelas de prestígio que aceleram tudo para sempre. O negócio continua rendendo mesmo com o jogo fechado.",
     "Toque na loja para vender e gaste as moedas em geradores e melhorias. Volte depois para coletar o que rendeu offline.",
     "Cliqueiro Idle: lojinha de comida com geradores e moedas", False),

    ("ritmo-de-toque", "Ritmo de Toque", "Ritmo", "Ritmo",
     "A melodia que você ouve é o chart: toque na faixa quando a nota pousar.",
     "Três músicas sintetizadas pelo próprio jogo, da brisa da manhã à tempestade de verão, com notas caindo em quatro faixas no tempo da melodia. Cada nota que você ouve é uma nota para tocar: acertos perfeitos mantêm o combo e a energia, e no fim vem a nota da performance, de D a S.",
     "Toque na faixa quando a nota chegar na zona de acerto. No teclado, use as teclas D, F, J e K.",
     "Ritmo de Toque: notas caindo em quatro faixas no tempo da música", False),

    ("cobra-arena", "Cobra Arena", "Arena", "Ação",
     "Coma orbes, cresça e corte as rivais. Se bater a cabeça, vira comida.",
     "Você é uma cobra-nuvem numa ilha flutuante disputando orbes com catorze rivais controladas pelo jogo. Crescer é comer, mas também é virar alvo: cortar o caminho de uma rival faz ela bater em você e virar orbes, e bater a cabeça em qualquer corpo ou na borda encerra sua partida. O turbo acelera gastando o próprio tamanho.",
     "Arraste para guiar a cobra com o joystick virtual e segure o botão de turbo para acelerar gastando tamanho.",
     "Cobra Arena: cobras disputando orbes numa ilha flutuante", False),

    ("pesca-de-colecao", "Pesca de Coleção", "Coleção", "Coleção",
     "16 espécies num lago no céu. Alguns só aparecem à noite ou na chuva.",
     "Um lago no céu com dezesseis espécies para colecionar, do peixe comum ao lendário que só aparece na chuva. O céu muda de manhã para noite, algumas espécies só mordem em condições específicas, e cada captura entra no álbum com peso e recorde. As moedas da venda melhoram a vara e a isca.",
     "Toque para lançar a isca, espere a fisgada e pare o marcador na zona verde da barra para fisgar. Acerto no centro rende bônus.",
     "Pesca de Coleção: lago no céu com a mascote pescando", False),

    ("deriva-de-um-botao", "Deriva de Um Botão", "Deriva", "Corrida",
     "Segurar vira pra direita, soltar vira pra esquerda. Não existe ir reto.",
     "Uma pista sinuosa flutuando no céu e um carro que nunca anda em linha reta: segurar vira para a direita, soltar vira para a esquerda, e a derrapagem faz o resto. A pista estreita e acelera com a distância, estrelas rendem pontos e sair da pista por tempo demais é queda livre.",
     "Segure o dedo na tela para virar à direita e solte para virar à esquerda. Também funciona com mouse e Espaço.",
     "Deriva de Um Botão: pista sinuosa flutuando no céu", False),

    ("xeque-na-nuvem", "Gambito de Bolso", "Xadrez roguelike", "Estratégia",
     "Xadrez em tabuleiro pequeno, com loja, reservas e truques que quebram as regras.",
     "Partidas de xadrez em tabuleiros que crescem de 4 por 4 até 8 por 8, contra uma inteligência que fica mais esperta a cada rodada. Entre as rodadas, uma loja vende peças de reserva, casas especiais e truques que mudam as regras, como peão que anda para trás ou cavalo que captura em área. A cada cinco rodadas, um rei tempestade com escudo espera por você.",
     "Toque numa peça para ver os movimentos e toque na casa de destino. Capture todas as peças inimigas para vencer a rodada e gaste as moedas na loja.",
     "Gambito de Bolso: tabuleiro de xadrez pequeno com peças e truques", True),

    ("corte-relampago", "Corte Relâmpago", "Corte", "Reflexo",
     "Deslize e corte as frutas. Combo vale mais, bomba tira vida.",
     "Frutas são lançadas de baixo para cima em arcos e você corta com o deslize do dedo, vendo as metades voarem com polpa e suco. Cortar várias em sequência fecha combo com bônus, a fruta dourada vale muito mais, e a bomba de pavio aceso custa uma das três vidas se for cortada. Fruta que cai sem corte também custa vida.",
     "Deslize o dedo ou o mouse sobre as frutas para cortar. Evite as bombas e não deixe fruta cair.",
     "Corte Relâmpago: frutas voando no céu", False),

    ("escavacao-idle", "Escavação Idle", "Idle", "Idle",
     "Cave cada vez mais fundo atrás de minérios raros, mesmo offline.",
     "Um poço de mina que desce metro a metro: cada fileira de blocos quebrada leva mais fundo, atravessando camadas de terra, pedra, cristal e magma. Minérios raros aparecem conforme a profundidade, a equipe de nuvenzinhas cava sozinha e rende offline, e a partir de certa profundidade dá para abrir uma mina nova com cristais permanentes.",
     "Toque nos blocos da fileira da frente para quebrar. Gaste as moedas em picareta, equipe, sorte e dinamite na loja da mina.",
     "Escavação Idle: poço de mina com minérios", False),

    ("bichinho-evolutivo", "Bichinho Evolutivo", "Bichinho", "Coleção",
     "Cuide da nuvenzinha e veja ela evoluir pelo seu jeito de cuidar.",
     "Uma nuvenzinha mora numa ilha no céu e pede comida, brincadeira, banho e sono. Cada cuidado rende experiência e empurra a evolução por cinco estágios, e a forma final depende do cuidado dominante: quem alimenta mais ganha uma gulosa, quem brinca mais, uma esportista. Tem álbum de evoluções, acessórios desbloqueáveis e um minijogo de estourar bolhas.",
     "Use os botões de alimentar, brincar, limpar e dormir conforme as barrinhas pedirem. Toque nela para fazer carinho.",
     "Bichinho Evolutivo: nuvenzinha na ilha no céu", False),

    ("memoria-em-sequencia", "Memória em Sequência", "Memória", "Puzzle",
     "Observe, ouça e repita. A sequência cresce a cada rodada.",
     "Quatro nuvens coloridas, cada uma com seu ícone e sua nota musical, acendem numa sequência que cresce a cada rodada e acelera com o tempo. A cada cinco rodadas vem a rodada relâmpago, mais rápida e valendo bônus, e você tem uma segunda chance por partida antes de a sequência te vencer.",
     "Assista à sequência e repita tocando nas nuvens na mesma ordem. No teclado, use Q, W, A e S.",
     "Memória em Sequência: nuvens coloridas acendendo", False),

    ("penalti-de-timing", "Pênalti de Timing", "Timing", "Reflexo",
     "Dois toques no tempo certo. O goleiro aprende a ler você.",
     "A mira varre o gol na horizontal e depois na vertical: dois toques travam canto e altura do chute. Canto vale mais, ângulo vale muito mais, e perto demais da trave é madeira ou bola para fora. O goleiro lê o chute com probabilidade crescente a cada rodada, então repetir o mesmo canto vira convite para a defesa.",
     "Toque uma vez para travar o canto e outra para travar a altura e chutar. Toque de novo para pular a espera do próximo chute.",
     "Pênalti de Timing: goleiro nuvem no gol", False),

    ("estacionamento-puzzle", "Estacionamento Puzzle", "Puzzle", "Puzzle",
     "60 fases deslizando carros pra liberar a saída da nuvem.",
     "Um pátio de 6 por 6 lotado de carros e caminhões que só deslizam no próprio eixo. São sessenta fases geradas e validadas por um resolvedor, com estrelas pela economia de movimentos, desfazer ilimitado e uma dica que mostra o próximo movimento da solução ótima quando você travar.",
     "Arraste cada veículo no sentido dele para abrir caminho. Tire o carro laranja pela saída indicada pela seta verde.",
     "Estacionamento Puzzle: carros coloridos no pátio", False),

    ("cozinha-em-correria", "Cozinha em Correria", "Cozinha", "Reflexo",
     "Monte os pedidos na ordem certa antes de a paciência acabar.",
     "Clientes chegam com pedidos de sanduíche e uma barra de paciência que não espera. Você monta cada pedido tocando nos ingredientes na ordem certa, com o prato crescendo em camadas na tela, e entrega rápido para ganhar gorjeta e combo. Ingrediente errado quebra o combo e cliente sem paciência custa um coração.",
     "Toque num cliente para selecionar o pedido e toque nos ingredientes na ordem mostrada. O próximo ingrediente fica destacado.",
     "Cozinha em Correria: clientes e pedidos", False),

    ("salto-de-gravidade", "Salto de Gravidade", "Corrida", "Corrida",
     "Toque inverte a gravidade. Espinhos no chão e no teto.",
     "Um corredor infinito entre o chão e o teto de nuvens, com espinhos e blocos de olhos vermelhos dos dois lados. Cada toque inverte a gravidade e a mascote passa a correr de cabeça para baixo, inclusive virando no meio do voo quando os obstáculos vêm desencontrados. Estrelas em arco premiam quem arrisca o lado oposto.",
     "Toque em qualquer lugar para inverter a gravidade. Dá para virar de novo no meio do voo.",
     "Salto de Gravidade: nuvem correndo no teto", False),

    ("mira-e-reflexo", "Mira e Reflexo", "Reflexo", "Reflexo",
     "Alvos surgem e somem. Acerte o centro, fuja da tempestade.",
     "Alvos surgem com um anel de tempo fechando e somem rápido: deixar um escapar custa um coração. O alvo dourado é menor, mais rápido e vale mais, e a nuvem de tempestade é a armadilha que você deve deixar expirar. Acerto no centro e acerto rápido rendem bônus, e o combo sobe o tom de cada toque.",
     "Toque nos alvos antes de o anel fechar, mirando no centro. Não toque na nuvem de tempestade.",
     "Mira e Reflexo: alvos e nuvem de tempestade", False),

    ("cordas-da-sucata", "Cordas da Sucata", "Pêndulo", "Habilidade",
     "A Torra balança em correntes pelo ferro-velho. Solte na hora certa.",
     "A Torra, a torradeira rápida da Oficina de Sucata, quer atravessar o ferro-velho balançando em correntes entre guindastes e pilhas de pneus. Segurar prende no gancho mais próximo e o balanço ganha altura; soltar no instante certo lança a Torra para a próxima corrente. Parafusos e engrenagens no arco valem pontos, e cair nas pilhas encerra a partida com curto-circuito.",
     "Segure para prender na corrente e ganhar altura no balanço. Solte na hora certa para voar até a próxima.",
     "Cordas da Sucata: torradeira balançando no ferro-velho", False),

    ("trem-de-um-desvio", "Trem de Um Desvio", "Desvio", "Reflexo",
     "Um toque vira o desvio. Leve o vagão à estação certa do cerrado.",
     "O trenzinho dos Guardiões do Cerrado avança sozinho e os trilhos se bifurcam: de um lado o Ipê Amarelo, do outro o Rio Seco ou a Trilha do Pequi. Cada vagão leva o Guará, o Tamá ou a Ara para a estação dele, e um toque em qualquer lugar vira a alavanca do próximo desvio. O ramo certo acende na cor do destino, a velocidade sobe a cada entrega e um desvio errado encerra a sequência na estação errada.",
     "Toque em qualquer lugar para virar o desvio da próxima bifurcação. Confira o letreiro do vagão e deixe o ramo da estação dele aceso.",
     "Trem de Um Desvio: trenzinho do cerrado numa bifurcação", False),

    ("ponte-de-papel", "Ponte de Papel", "Desenho", "Puzzle",
     "Desenhe a ponte entre as barracas. Arco aguenta, reta racha.",
     "Na feira do Reino da Feira, o carrinho do Léo, cheio de laranjas, precisa atravessar o vão entre duas barracas para chegar à Dona Marta. Quem constrói a travessia é você: desenhe a ponte de papel com o dedo, com papel limitado, e ao soltar o carrinho testa o traço na hora. Ponte reta em vão grande entorta e racha; arco bem desenhado aguenta. São 12 ruas da feira, com vãos cada vez maiores, ladeiras e vento balançando o papel, e estrelas para quem economiza no desenho.",
     "Desenhe do anel da barraca da esquerda até a da direita e solte o dedo: o carrinho atravessa testando a ponte. Arco aguenta, reta comprida racha.",
     "Ponte de Papel: ponte desenhada em arco entre barracas de feira", True),

    ("farol-no-breu", "Farol no Breu", "Farol", "Reflexo",
     "Gire o feixe do Lume. Barco iluminado desvia, no escuro encalha.",
     "À noite, os barquinhos do Porto Submerso entram na baía sem enxergar as pedras, e quem acende o caminho é o Lume, o peixe-lanterna faroleiro. Arraste o dedo para girar o feixe do farol de coral: barco iluminado enxerga e desvia das pedras, mas no escuro ele segue reto e encalha. São 8 baías por profundidade, com correnteza empurrando os barcos de lado, neblina encurtando o feixe e a Teca, a tartaruga carteirinha, esperando todo mundo no cais. O recorde é o total de barcos salvos numa noite só.",
     "Arraste o dedo para mirar o feixe do farol. Mantenha os barcos na luz perto das pedras: iluminado desvia, no escuro segue reto.",
     "Farol no Breu: feixe de luz guiando barquinhos entre pedras", False),

    ("rota-do-carteiro", "Rota do Carteiro", "Desenho", "Puzzle",
     "Desenhe a rota num traço só. A Rá executa, a tinta é curta.",
     "Na Floresta de Papel, quem entrega as cartas é a Rá, raposa de papel kraft de bicicleta. Você desenha a rota dela com um traço só, sem levantar o dedo, e ao soltar a bicicleta executa o desenho casa a casa, na ordem que você escolher. O problema é que a tinta é curta e os guardas da rua moram bem nas linhas retas: tesoura enferrujada, gota de tinta nanquim e formiga de papelão encerram a entrega se o traço cruzar. São 8 ruas de origami, de 3 a 7 casas, com até 3 selos por rua (entrega, economia de tinta e a estrela de papel dourada, que fica fora da rota segura).",
     "Comece o traço na Rá, no correio de papel, e desenhe sem levantar o dedo passando por todas as casas. Soltou, a bicicleta executa. Desvie dos guardas e fique de olho no medidor de tinta.",
     "Rota do Carteiro: raposa de papel de bicicleta seguindo a rota desenhada entre casas de origami", False),

    ("forno-de-ceramica", "Forno de Cerâmica", "Forno", "Habilidade",
     "Segure o fole, fique na faixa verde e encha a prateleira da feira.",
     "Na barraca de cerâmica do Reino da Feira, o Léo sopra o fole do forno de tijolo enquanto a Dona Marta espera a encomenda. Segurar esquenta, soltar esfria, e a peça só ganha forma dentro da faixa verde do termômetro: quente demais racha, frio demais desmancha. A faixa passeia e estreita a cada peça, o forno tem inércia própria e a feira atrapalha com vento, lenha seca e até pombo na chaminé. São 8 peças para a prateleira, da caneca do Seu Zé ao vaso da promoção, e a partir de certo ponto você escolhe: tirar do forno com esmalte simples ou arriscar até o fim pelo esmalte raro.",
     "Segure o dedo para soprar o fole e esquentar; solte para esfriar. Mantenha a agulha na faixa verde do termômetro até a peça ficar pronta, ou tire do forno antes pelo esmalte simples.",
     "Forno de Cerâmica: jarra no torno em frente ao forno de tijolo da barraca da feira", False),

    ("elevador-lotado", "Elevador Lotado", "Elevador", "Habilidade",
     "A cabine sobe e desce sozinha. Abra no andar certo e não deixe lotar.",
     "No prédio de coral do Porto Submerso, quem opera o elevador é o Lume, o peixe-lanterna, numa cabine de concha que sobe e desce sozinha entre os andares. Você só decide onde ela para: um toque abre a porta no andar, outro fecha e segue. Quem vai na direção da cabine entra primeiro, mas quem vai ao contrário também entra se a porta ficar aberta, e aí a cabine lota, a paciência de todo mundo cai rápido e a reputação do prédio afunda. A Teca, tartaruga carteirinha, ocupa dois lugares mas espera sem reclamar; o Caco, caranguejo entregador, tem pressa e vale mais. São 8 prédios do porto, de 5 a 9 andares, com meta de entregas por turno e estrelas pela reputação que sobrar.",
     "Toque quando a cabine passar no andar de quem espera para abrir a porta, e toque de novo para fechar e seguir. Feche antes de quem vai ao contrário entrar e lotar a cabine.",
     "Elevador Lotado: cabine de concha do Lume no prédio de coral, com peixes esperando nos andares", True),

    ("labirinto-que-gira", "Labirinto que Gira", "Labirinto", "Puzzle",
     "Incline o tabuleiro de caixotes e leve a laranja ao caixote da Marta.",
     "Uma laranja escapou do caixote na feira e agora rola pelo labirinto de caixotes da barraca. Deslizar o dedo inclina o tabuleiro inteiro e a gravidade faz o resto: leve a laranja ao caixote verde da Dona Marta sem cair nos bueiros e antes de o tempo acabar. São 8 labirintos da feira, do Beco do Pastel à Última Laranja, com moedas de feira fora do caminho seguro. Inclinar tudo de uma vez é rápido e descontrolado; inclinar pouco é seguro e lento demais para o relógio. Pegar todas as moedas vale estrela, mas o desvio arrisca a queda.",
     "Deslize o dedo na direção que quer inclinar o tabuleiro: a laranja rola para onde a gravidade apontar. Solte para nivelar e frear. Desvie dos bueiros pretos e chegue ao caixote verde com estrela.",
     "Labirinto que Gira: laranja rolando entre caixotes da feira, desviando dos bueiros", False),

    ("abelha-da-manha", "Abelha da Manhã", "Coleta", "Habilidade",
     "Colete néctar no cerrado e volte ao ipê antes de escurecer.",
     "A Jata, abelha jataí dos Guardiões do Cerrado, sai da colmeia no tronco do ipê amarelo com o dia inteiro pela frente e uma bolsa pequena. Arraste para voar pelo cerrado de terra vermelha e capim dourado, paire sobre as flores para coletar néctar e volte para depositar antes de escurecer. Flor perto vale pouco; flor longe e rara vale muito, mas a bolsa cheia pesa, deixa a Jata lenta e consome o fôlego, e as vespas patrulham justamente as flores mais ricas. O Guará guarda a colmeia, a Ara avisa quando a luz está acabando, e a partir de certo jardim o vento empurra e a fumaça cansa. São 8 jardins, da Trilha do Pequi à Última Flor, com álbum de flores raras e colmeia que cresce com o néctar acumulado.",
     "Arraste o dedo em qualquer lugar da tela para voar com o joystick virtual. Paire sobre a flor para coletar e volte à colmeia no ipê para depositar e recuperar o fôlego antes de escurecer.",
     "Abelha da Manhã: a Jata voando entre flores do cerrado, fugindo da vespa", True),

    ("sino-da-vila", "Sino da Vila", "Ritmo", "Ritmo",
     "Empurre o sino no ritmo. Cada aparelho pede badalada leve ou forte.",
     "No ferro-velho da Oficina de Sucata, o dia começa com a badalada do sino de sucata pendurado na torre de andaime. A Torra, a torradeira rápida, segura a corda, e você empurra tocando no ritmo do balanço: toque no fundo do arco para ganhar força, toque no extremo para segurar a corda e frear. Cada badalada acorda o próximo eletrodoméstico nas casinhas do pátio, mas cada um pede uma intensidade: os leves se assustam com badalada forte e um vizinho volta a dormir, os pesados, como o Gelão, só acordam com badalada forte. São 6 setores do ferro-velho, do Setor dos Pneus ao Amanhecer com quinze aparelhos, com vento que empurra o sino sem pedir licença e o gato do ferro-velho dormindo na corda e amortecendo tudo. Empurrar sempre enrola a corda; nunca empurrar deixa a vila dormindo.",
     "Toque quando o sino passar pelo fundo do balanço para empurrar a favor do movimento. Toque no extremo, quando ele quase para, para segurar a corda e frear. Acorde todos os aparelhos do setor antes de o tempo acabar, respeitando a etiqueta LEVE ou FORTE de cada um.",
     "Sino da Vila: sino de sucata balançando na torre do ferro-velho ao amanhecer, com aparelhos acordando nas casinhas", False),

    ("chuva-na-horta", "Chuva na Horta", "Habilidade", "Habilidade",
     "Arraste a nuvem de chuva sobre os canteiros da Dona Marta e colha no ponto certo, sem encharcar nem deixar secar.",
     "Atrás das barracas da feira fica a horta da Dona Marta, de lenço vermelho e escumadeira na mão, com o Seu Zé do caldo de cana de olho e pombos ladrões sobrevoando. Você segura e arrasta a nuvem de chuva de verão sobre os 6 canteiros de caixotes, e a água escorre da fileira de cima para a de baixo. Cada planta, da alface delicada à abóbora sedenta, só cresce com a umidade dentro da faixa verde do medidor da plaquinha: secou demais, murcha; encharcou, murcha também, com aviso e um tempo de perdão antes de perder o canteiro. São 7 hortas, da Rua das Flores ao Amanhecer na Feira, com vento lateral empurrando a nuvem e evaporação cada vez mais rápida. Colha os 6 canteiros antes de o tempo acabar; até 2 murchas são toleradas, na terceira a feira fecha.",
     "Segure e arraste para mover a nuvem chovendo sobre os canteiros. Solte para parar a chuva e viajar até a coluna que precisa de água. Mantenha a umidade de cada canteiro dentro da faixa verde do medidor até a planta ficar pronta para colher.",
     "Chuva na Horta: nuvem de chuva sobre os canteiros da Dona Marta, com hortaliças crescendo atrás das barracas da feira", False),

    ("catapulta-de-quintal", "Catapulta de Quintal", "Habilidade", "Habilidade",
     "Arraste para mirar a catapulta de colher e derrube as latinhas do muro com bolinhas de papel.",
     "No quintal da Floresta de Papel, a Rá, raposa de papel kraft, montou uma catapulta de colher para acertar as latinhas empilhadas no muro de papelão, com o Sapo Dobrado assistindo e a Garça de Papel pousada no galho. Arraste para trás para definir ângulo e força: a trajetória pontilhada mostra só o começo do voo, o resto é leitura sua. Derrube todas as latinhas com até 3 bolinhas de papel por página e ganhe estrelas conforme economizar. São 10 páginas, com vento a favor e contra sinalizado na bandeirinha, galho e tesoura enferrujada no caminho e lata de tinta pesada que só cai com impacto forte. Força máxima voa por cima do muro; tiro fraco só balança a lata.",
     "Arraste para trás para mirar: o arrasto define o ângulo e a força, com medidor em arco e trajetória pontilhada do começo do voo. Solte para lançar a bolinha de papel e derrubar todas as latinhas do muro com até 3 bolinhas por página.",
     "Catapulta de Quintal: a Rá mirando a catapulta de colher para as latinhas no muro de papelão", False),

    ("constelacao-perdida", "Constelação Perdida", "Memória", "Puzzle",
     "Memorize a constelação de pérolas e ligue as certas, na ordem, antes que a luz da superfície desça.",
     "No fundo do mar do Porto Submerso, Lume, o peixe-lanterna, acende constelações de pérolas de luz para guiar quem volta ao porto, e a Teca guarda cada desenho pronto no álbum de conchas. A constelação brilha por um instante, com Lume nadando pelo caminho, e depois apaga: memorize a figura e ligue as pérolas certas arrastando o dedo de uma a outra, na mesma ordem, antes que a luz da superfície desça e clareie a água. Ligar a pérola errada apaga o traço inteiro, e espiar de novo custa 3 segundos de luz e baixa a avaliação, então confiar na memória ou pagar pela espiada é a decisão de cada fase. São 12 constelações, de 4 a 10 pérolas, com pérolas falsas cada vez mais numerosas e menos tempo de luz.",
     "Observe a constelação enquanto ela brilha e memorize o desenho. Depois arraste o dedo ligando as pérolas certas na mesma ordem, ou toque uma por uma. Se esquecer, espiar de novo custa 3 segundos e baixa a avaliação.",
     "Constelação Perdida: Lume, o peixe-lanterna, ligando pérolas de luz no fundo do mar do Porto Submerso", False),

    ("mare-de-conchas", "Maré de Conchas", "Coleção", "Coleção",
     "Colete conchas de origami entre as ondas: na espuma vale o dobro, dentro da água o triplo, mas o balde não aguenta respingo demais.",
     "Na praia de papel dobrado da Floresta de Papel, a onda é uma folha azul com vincos que sobe e desce em ciclos, deixando conchas de origami na areia molhada quando recua. Toque para coletar antes que a próxima onda leve tudo: concha na areia seca vale o preço cheio, na espuma vale o dobro e dentro da água o triplo, mas cada coleta molhada respinga no baldinho da Rá, e com 5 respingos numa onda o balde vira e a rodada acaba. A concha rara nasce perto da água e some primeiro, então a decisão de cada ciclo é até onde arriscar. São 8 praias em páginas de álbum, com ciclos cada vez mais curtos, onda dupla nas páginas finais e um álbum de 20 conchas para completar.",
     "Toque nas conchas para coletar enquanto a maré recua. Coletar na espuma vale x2 e dentro da água x3, mas respinga no balde: 5 respingos numa onda viram o balde e encerram a rodada. Complete a meta de cada praia e encha o álbum de 20 conchas.",
     "Maré de Conchas: praia de papel dobrado com conchas de origami, onda-folha azul e a Rá com baldinho", False),

    ("cartas-da-feira", "Cartas da Feira", "Cartas · Atendimento", "Estratégia",
     "Atenda os fregueses da banca com as cartas de fruta da mão: sem descarte livre, quem você atende primeiro decide o dia.",
     "Na banca de frutos do cerrado sob o ipê amarelo, Guará, Tamá, Ara, tatu, ema e capivara pedem pequi, caju, mangaba, buriti, cajá e araticum, cada um com sua paciência correndo. Você tem uma mão de 5 cartas de fruta e não há descarte livre: toque num freguês e depois nas cartas do pedido dele. Carta que ninguém quer fica ocupando a mão e trava os próximos pedidos, então a decisão é a ordem de atendimento, quem está sem paciência, quem paga dobrado no pedido duplo e quem usa as cartas travadas. Carta errada quebra o combo e custa paciência; freguês que desiste leva as frutas já entregues, e três desistências fecham a banca. São 6 bancas na trilha, de 4 a 6 frutas, com álbum de fregueses atendidos.",
     "Toque num freguês para atender e depois nas cartas de fruta do pedido dele. Complete o pedido antes da paciência acabar para ganhar moedas e manter o combo. Não há descarte: carta travada só sai atendendo quem pede aquela fruta.",
     "Cartas da Feira: banca de frutos do cerrado sob o ipê amarelo, fregueses bichos e mão de cartas de fruta", False),

    ("leilao-da-xepa", "Leilão da Xepa", "Leilão · Leitura de pistas", "Estratégia",
     "O preço do caixote sobe sozinho no fim da feira: leia cheiro, brilho e pombo e arremate antes do rival.",
     "Fim de feira no Reino da Feira: Dona Marta arremata caixotes da xepa para a barraca de pastel, disputando com Seu Zé do caldo de cana e o fiscal de prancheta. O preço de cada lote sobe sozinho, rápido, e as pistas se revelam com o tempo: o cheiro aparece no começo, o brilho aos 0,9s e o pombo aos 1,8s. Um toque arremata pelo preço atual. Arrematar cedo é barato, mas é no escuro, e lote podre custa a taxa de descarte e quebra a sequência de lucros; esperar lê melhor, mas o rival arremata quando o preço bate na avaliação dele, levantando a plaquinha uns 0,65s antes como aviso. Seu Zé fareja cheiro bom, o fiscal se impressiona com brilho, e nenhum dos dois lê pombo: essa pista é vantagem sua. São 6 ruas, de 11 a 15 lotes, com meta de lucro, estrelas e caderno de lotes raros da Marta.",
     "Espere as pistas do caixote aparecerem (cheiro, brilho e pombo) e toque para arrematar antes que o preço suba demais ou o rival levante a plaquinha. Bata a meta de lucro da rua e colecione os lotes raros no caderno.",
     "Leilão da Xepa: Dona Marta arrematando caixotes no fim da feira, com Seu Zé, o fiscal e pombos sobre os lotes bons", True),

    ("quebra-fogo-do-ipe", "Quebra-Fogo do Ipê", "Defesa · Desenhar aceiros", "Habilidade",
     "Desenhe aceiros com o dedo para segurar a queimada até a chuva chegar, sem deixar o fogo tocar o ipê amarelo.",
     "Na estação seca do cerrado, a queimada avança pelo capim seco empurrada pelo vento, e o ipê amarelo florido no centro do campo não pode queimar. Guará corre com o balde atrás do seu dedo, Tamá fareja focos novos e Ara avisa do alto quando o vento vai virar. Desenhe aceiros, faixas de terra limpa que o fogo não atravessa, gastando o medidor de fôlego que volta quando o dedo descansa. O fogo contorna ponta mal fechada, murcha a copa pelo calor se o anel ficar colado no tronco e, nas trilhas seguintes, fagulhas pulam o aceiro e pousam fumegando para você cercar a tempo. Sobreviva até a chuva em 6 trilhas, salvando mudas pelo caminho que viram um bosque no mapa de progresso.",
     "Arraste o dedo para desenhar aceiros de terra limpa ao redor do ipê, com respiro para o calor não murchar a copa. Feche o anel sem brechas, remende fagulhas que pularem e segure até a chuva chegar.",
     "Quebra-Fogo do Ipê: queimada avançando pelo capim seco do cerrado rumo ao ipê amarelo, com Guará de balde", False),

    ("ima-do-ferro-velho", "Ímã do Ferro-Velho", "Triagem · Ímã de guindaste", "Habilidade",
     "Arraste o ímã sobre a esteira de sucata, junte o cacho de metal e despeje na caçamba certa sem contaminar.",
     "No ferro-velho da Oficina de Sucata, Gelão segura o ímã gigante de guindaste e Torra separa as peças na bancada, enquanto o gato dorme em cima da caixa errada. A esteira traz metal e plástico misturados: parafuso, engrenagem e porca voam de longe para o ímã, mas tampinha e garrafinha só grudam se o ímã encostar. Passar alto recolhe metal sem tocar no plástico; descer só no plástico isolado recolhe plástico sem atrair o metal vizinho. Solte sobre a caçamba certa para despejar, com teto de 9 peças no cacho: peça certa vale pontos, peça errada contamina e peça que escapa pelo fim da esteira é erro. Cacho limpo de 3 ou mais rende bônus de sequência, mas depois de despejar o ímã recarrega por 1,5 segundo, então despejar de uma em uma sai caro e encher até o teto encostando em tudo contamina. São 6 setores do galpão, rodadas de 1 minuto, com estrelas e recorde de caçambas limpas seguidas.",
     "Arraste o ímã para recolher as peças da esteira: metal gruda de longe, plástico só no encosto. Solte sobre a caçamba certa para despejar o cacho. Junte cachos limpos para bônus e não deixe peça escapar pelo fim da esteira.",
     "Ímã do Ferro-Velho: Gelão com o ímã de guindaste recolhendo cacho de metal da esteira de sucata", False),

    ("correntes-do-porto", "Correntes do Porto", "Travessia · Correnteza", "Habilidade",
     "Troque a Teca de camada de correnteza e deixe a água levar a carta até a caixa de correio do outro lado do porto.",
     "No Porto Submerso, Teca, a tartaruga carteirinha de bolsa de conchas, entrega cartas atravessando o porto, e ela não nada: quem move é a correnteza. A água é dividida em 5 camadas, cada uma fluindo numa direção e velocidade, e deslizar para cima ou para baixo troca a Teca de camada. Em cada trecho, 2 camadas empurram para a caixa de correio, 1 é lenta e 2 empurram de volta para o cais, e dá para ler a direção e a força nas bolhas, nas setinhas e nas algas inclinadas antes de mergulhar. A bolsa tem 3 pérolas: ficar na camada do meio na frente do polvo cobrador de pedágio custa uma, e rede de pesca abandonada enrosca, derruba outra e empurra a Teca um trecho para trás. O relógio é a maré, que nas profundidades maiores inverte as correntes por 6 segundos com aviso do sino da boia. São 8 travessias, de 10 a 72 metros, com estrelas e cartas raras fora da rota boa para o álbum da Teca.",
     "Deslize para cima ou para baixo para trocar a Teca de camada de correnteza. Leia bolhas, setinhas e algas para achar as correntes a favor, fuja da rede e do pedágio do polvo e chegue à caixa de correio antes de a maré fechar.",
     "Correntes do Porto: Teca, a tartaruga carteirinha, atravessando as camadas de correnteza do porto com a bolsa de conchas", False),

    ("dobra-certa", "Dobra Certa", "Origami · Reflexo", "Habilidade",
     "Deslize na direção de cada vinco e dobre o bicho de origami antes que o vento desdobre tudo.",
     "Na Floresta de Papel, Rá, a raposa de papel kraft, ensina os filhotes a se dobrar enquanto a tesoura enferrujada ronda a clareira. Cada bicho de origami aparece desdobrado com a sequência de dobras indicada por setas nos vincos e um carimbo vermelho na dobra da vez: deslize nas quatro direções, um swipe por dobra, na ordem certa. Dobra errada amassa o papel e rouba tempo do relógio do vento; bicho pronto voa para a prateleira da Rá e devolve segundos. Rajadas avisadas drenam o relógio mais rápido e, nas páginas finais, vincos azuis espelhados pedem o deslize ao contrário da seta. São 8 páginas, da Clareira Kraft à Prateleira da Rá, com quotas de 3 a 5 bichos, sequências de 4 a 13 dobras, estrelas e coleção de origamis.",
     "Deslize na direção da seta de cada vinco, na ordem do carimbo vermelho. Complete a quota de bichos da página antes de o vento acabar e fique de olho nos vincos azuis, que pedem o deslize ao contrário.",
     "Dobra Certa: Rá, a raposa de papel kraft, dobrando bichos de origami na clareira da Floresta de Papel", False),

    ("carrinho-ladeira-abaixo", "Carrinho Ladeira Abaixo", "Descida · Freio", "Corrida",
     "Desça a ladeira da feira de cargueira: desvie dos caixotes, freie antes da curva e não derrube as laranjas.",
     "No Reino da Feira, Léo desce a ladeira de bicicleta cargueira com o caixote cheio de laranjas, e Dona Marta grita da barraca para ele não derrubar nenhuma. A bicicleta desce sozinha e ganha velocidade com a ladeira: arrastar para os lados desvia de caixotes, pombos que levantam voo cruzando a rua e carrinhos de feira descendo devagar, e segurar o dedo parado freia, com o mesmo dedo. As curvas fechadas são marcadas no asfalto com chevrons e placa de CURVA, e a rua entorta de verdade: entrar rápido demais derruba laranja do caixote e, passando bem do limite, a cargueira derrapa para a barraca. Frear sempre também não funciona, porque o freio esquenta, perde a força e o relógio da feira fecha antes da chegada de quem desce devagar demais. São 8 ladeiras, da Rua das Flores à Descida da Dona Marta, com meta de laranjas, estrelas e recorde de pontos.",
     "Arraste para os lados para desviar e segure o dedo parado para frear. Leia a placa de CURVA e freie antes da curva fechada, sem segurar o freio o tempo todo: ele esquenta e o relógio da feira não espera.",
     "Carrinho Ladeira Abaixo: Léo descendo a ladeira da feira de bicicleta cargueira com o caixote de laranjas entre as barracas", True),

    ("bolha-de-resgate", "Bolha de Resgate", "Flutuação · Resgate", "Habilidade",
     "Infle a bolha em volta da peça afundada e suba até a balsa sem estourar nas vigas do cais e nos ouriços.",
     "No Porto Submerso, peças pesadas afundaram no fundo do porto e Caco, o caranguejo ferreiro, espera na balsa, enquanto Lume, o peixe-lanterna, ilumina o caminho. Segurar o dedo infla uma bolha em volta da peça e ela sobe; soltar murcha e ela desce. Bolha grande demais estoura nas vigas do cais e nos ouriços das paredes, e inflar até o limite também estoura, então subir segurando sem parar dura menos de dois segundos. A borda da bolha fica coral e avisa quando o vão não aceita o tamanho atual: vão largo pede subir devagar cabendo, vão apertado pede ganhar embalo longe, murchar perto e atravessar no embalo. A maré empurra a bolha para os lados, e quanto maior a bolha, mais ela pega a correnteza, com setinhas na água mostrando a direção. São 8 poços, do Cais Velho de 10 metros ao Fundo do Porto de 45, com peças mais pesadas, vãos mais apertados e maré mais forte, pérolas em conchas pelo caminho e estrelas por chegar rápido e coletando.",
     "Segure para inflar a bolha e subir, solte para murchar e descer. Fique de olho na borda coral que avisa que a bolha não cabe no vão, murche para pegar menos maré e chegue à balsa antes de a maré virar.",
     "Bolha de Resgate: Lume, o peixe-lanterna, iluminando a peça pesada subindo dentro da bolha entre as vigas do cais do Porto Submerso", False),

    ("torra-nas-prateleiras", "Torra nas Prateleiras", "Pulo · Força", "Habilidade",
     "Carregue o pulo da Torra e solte na força certa para subir as prateleiras do galpão sem cair no chão de zinco.",
     "Na Oficina de Sucata, Torra, a torradeira rápida, quer alcançar a prateleira de cima do galpão, e a Vó Aspira desliza pelo chão de zinco recolhendo os parafusos das prateleiras estreitas. A mira oscila sozinha: apertar trava a mira e carrega a força, com a Torra achatando e tremendo enquanto o medidor enche e os pontinhos do arco aparecem; soltar lança, a torrada estoura e ela pula. Segurar até o fim estoura sozinho na força máxima, que quase sempre passa do ponto e bate nas paredes. Prateleira perto pede força pouca, longe pede força muita, e dos setores altos em diante algumas prateleiras balançam nas correntes, então o pouso tem que ser previsto, não só mirado. Pousar numa das 3 prateleiras mais estreitas do setor rende parafuso para a Vó Aspira, torradas douradas flutuam perto do arco de três pulos e errar por pouco ainda salva: a Torra agarra a borda da prateleira. Cair no chão de zinco encerra. São 8 setores, do Setor dos Pneus à Prateleira de Cima, com mais prateleiras, vãos maiores, prateleiras mais estreitas, balanço mais forte, mira mais rápida e carga mais curta, com estrelas e recorde de pontos.",
     "Aperte para travar a mira e carregar a força, solte para a Torra pular. Leia a distância até a próxima prateleira: perto pede toque curto, longe pede carga longa, e nunca segure até estourar sozinho. Nas prateleiras que balançam, mire onde ela vai estar no pouso.",
     "Torra nas Prateleiras: Torra, a torradeira rápida, pulando entre prateleiras do galpão de zinco da Oficina de Sucata, com a Vó Aspira recolhendo parafusos no chão", False),

    ("rio-de-papel", "Rio de Papel", "Descida · Desvio", "Habilidade",
     "Desça o rio de papel azul no barquinho dobrado da Garça: desvie das gotas de tinta, remende o casco nas folhas e chegue à foz.",
     "Na Floresta de Papel, a Garça de Papel navega um barquinho dobrado rio abaixo, enquanto formigas de papelão carregam pedaços da margem. O barco desce sozinho e acelera: arrastar para os lados conduz. As gotas de tinta nanquim descem em fileiras com uma brecha que anda de um lado para o outro; encostar mancha o casco, deixa o barco mais pesado e lento, e três manchas desdobram o barco. As folhas coloridas flutuam quase sempre fora da brecha, perto da margem: passar sobre uma remenda uma mancha, ou guarda pontos com o casco limpo. Estrelas de papel valem pontos e estrela de página. Da Página 3 em diante, redemoinhos de papel puxam o barco para o centro deles e pedem compensação no arrastar. Chegar à foz, marcada por bandeirinhas de papel atravessando o rio, fecha a página. São 8 páginas, da Margem Kraft à Foz de Papel, com rio mais longo, descida mais rápida, fileiras mais juntas, brecha mais estreita e redemoinho mais forte, com estrelas e recorde de pontos.",
     "Arraste para os lados para conduzir o barquinho. Leia as fileiras de tinta e escolha a brecha cedo; só desvie para a folha colorida quando o casco estiver manchado, e compense o puxão do redemoinho arrastando para o lado contrário.",
     "Rio de Papel: a Garça de Papel no barquinho dobrado descendo o rio azul entre margens de origami da Floresta de Papel", False),

    ("faro-do-tama", "Faro do Tamá", "Faro · Quente e frio", "Habilidade",
     "Fareje o pequi maduro escondido no capim dourado e cave no ponto certo antes de o sol se pôr.",
     "Nos Guardiões do Cerrado, Tamá, o tamanduá-bandeira, fareja o pequi maduro escondido no capim dourado, Ara, a arara-canindé, sobrevoa dando pista da região e Guará, o lobo-guará, guarda a cesta da estação. Arrastar move o focinho e o cheiro aparece em ondinhas saindo dele: ondinhas douradas, maiores e mais rápidas, são o pequi; ondinhas marrons e lentas são o cheiro terroso do cupinzeiro, que também cheira forte e engana quem cava no primeiro cheiro. Do Campo 2 em diante o vento desloca o pico do cheiro para sotavento, então cavar um pouco contra o vento a partir do ponto mais forte acerta. A Ara circula uma região geral deslocada do fruto, boa para escolher o canto do campo, mas cavar embaixo dela erra, e os vaga-lumes juntam na região do pequi conforme escurece. Toque rápido cava no ponto: cavar errado espanta os vaga-lumes, deixa o Tamá ocupado cavando e custa 5 segundos do relógio do pôr do sol. São 8 campos, da Trilha do Pequi ao Último Ipê, com campo maior, mais cupinzeiros, vento mais forte, menos tempo de sol e 2 pequis nos dois últimos, pequi dourado de vez em quando, estrelas e cesta da estação.",
     "Arraste para mover o focinho e toque rápido para cavar. Siga só as ondinhas douradas, ignore o cheiro terroso marrom do cupinzeiro, compense o vento cavando um pouco contra ele e use a Ara só para escolher a região, nunca para cavar embaixo dela.",
     "Faro do Tamá: Tamá, o tamanduá-bandeira, farejando o capim dourado do cerrado ao pôr do sol, com Ara sobrevoando", False),

    ("relojoeiro-da-torre", "Relojoeiro da Torre", "Engrenagens · Hora exata", "Puzzle",
     "Inverta engrenagens de latão para os ponteiros da torre pousarem exatamente na hora do bilhete antes de o sino tocar.",
     "Na oficina da torre de uma cidade pequena, Seu Amaro, relojoeiro de lupa na testa, e a neta Bia, segurando a lamparina, precisam acertar o relógio para a hora marcada no bilhete do cliente, a marca vermelha no mostrador. Tocar numa engrenagem inverte o sentido dela e de todas as ligadas a ela pelas correias. Cada engrenagem tem um peso, o número no cubo: a soma dos pesos com sinal, verde girando a favor do relógio e vermelho contra, é a velocidade dos ponteiros em minutos por batida, mostrada na placa de leitura junto com quantos minutos faltam. A cada batida os ponteiros andam essa velocidade em passos discretos de dente e só travam se pousarem exatamente na hora do bilhete: passar por cima sem pousar não conta, então é preciso escolher a velocidade que divide a distância. O sino é o limite de batidas. Da Torre 3 em diante, algumas torres têm uma engrenagem com dente faltando, que não empurra na batida do pulo, com aviso de quantas batidas faltam para ele. São 8 torres, da Torre da Praça à Torre da Meia-Noite, com 5 a 7 engrenagens, pesos maiores, grafo mais ligado, distância maior e sino mais curto, estrelas por acertar com poucos toques e caderno de horas acertadas.",
     "Toque nas engrenagens para inverter o giro delas e das ligadas. Some os pesos com sinal na placa de leitura e escolha a velocidade que divide os minutos que faltam: pousar exatamente na hora do bilhete trava, passar por cima não conta.",
     "Relojoeiro da Torre: Seu Amaro e a neta Bia na oficina de engrenagens de latão da torre, com o mostrador grande e o bilhete do cliente", False),

    ("correio-de-balao", "Correio de Balão", "Balão · Entrega raspando", "Habilidade",
     "Segure para acender o queimador e subir, solte para descer: passe baixo sobre a casa marcada e a encomenda cai sozinha.",
     "Nas vilas de montanha ao amanhecer, a pilota Nina e o cachorro Fumaça, que fareja o vento, entregam encomendas de balão de ar quente. O balão avança sozinho com o vento: segurar a tela acende o queimador e ele sobe, soltar e ele desce devagar, sempre com inércia, então quem joga antecipa em vez de reagir. A casa que espera encomenda tem bandeirinha vermelha, morador acenando do telhado e uma faixa dourada acima dele: passar baixo dentro da faixa solta a encomenda automaticamente, sem mirar nem apertar outro botão. Bater em telhados, torres de igreja, bandos de pássaros, no chão da encosta ou na nuvem gelada do teto encerra o voo, e se as casas marcadas restantes não fecham mais a quota, o voo também acaba. As faixas de altitude têm ventos que aceleram ou freiam o avanço, desenhados como risquinhos correndo no céu e anunciados pelo Fumaça: voar alto pode ser rápido, mas tem pássaro e nuvem gelada; voar baixo entrega, mas raspa nos telhados. Selos colecionáveis ficam fora da rota segura, alto perto do teto ou baixo entre telhados, e colam no álbum da Nina. São 8 vilas, da Vila do Amanhecer à Cidade do Sol Alto, com quota de 3 a 7 entregas, rotas mais longas e rápidas, mais torres e bandos e ventos mais fortes, com estrelas e recorde de pontos.",
     "Segure para subir e solte para descer, antecipando a inércia do balão. Mire a faixa dourada sobre a casa de bandeirinha vermelha, leia o vento da altitude nos risquinhos e nos avisos do Fumaça, e só desvie para o selo quando a quota estiver folgada.",
     "Correio de Balão: Nina e o cachorro Fumaça no cesto do balão de ar quente sobre as vilas de montanha ao amanhecer", False),

    ("balde-no-poco", "Balde no Poço", "Pêndulo · Descida", "Habilidade",
     "Desça o balde balançando na corda do poço de pedra: freie o pêndulo na medida, desvie das pedras e chegue à água sem entornar.",
     "No poço de pedra do sítio antigo, Dona Cida desce o balde na corda da roldana para buscar a aliança que caiu, e os sapos moradores do poço comentam da parede enquanto ele balança. O balde desce sozinho pendurado, balançando como pêndulo: deslizar para os lados empurra o balanço. O truque é que o pêndulo se alimenta sem querer, empurrar no ritmo do balanço aumenta a amplitude até bater na parede, então o certo é empurrar contra o movimento para frear, só o tanto que precisa para desviar das pedras salientes que saem das paredes. A corda cresce com a profundidade e o balanço fica mais lento e amplo lá embaixo, e a corda torcendo com o rangido da roldana nunca deixa o balanço morrer sozinho: quem não toca, bate. Batida leve arranha e entorna um pouco, três arranhões e o balde entorna de vez; batida forte entorna na hora. As moedas antigas ficam grudadas na parede logo acima das pedras, então moeda boa pede raspar na pedra e recuar a tempo. Do terceiro poço em diante, faixas de musgo deixam tudo escorregadio: o balanço quase não perde força e o empurrão rende mais. Chegar à água no fundo rende o objeto achado daquele poço, para a coleção. São 8 poços, do Poço da Cida, de 20 metros, ao Poço Fundo da Vó, de 40, com pedras mais salientes e próximas, estrelas e recorde de pontos.",
     "Deslize para os lados para empurrar o balanço, sempre contra o movimento para frear o pêndulo. Desvie das pedras salientes, só raspe na parede pela moeda quando der para recuar, e no musgo empurre metade do que empurraria na pedra seca.",
     "Balde no Poço: o balde balançando na corda dentro do poço de pedra do sítio, entre pedras salientes e moedas antigas grudadas na parede", False),

    ("biblioteca-da-meia-noite", "Biblioteca da Meia-Noite", "Triagem · Regra que muda", "Habilidade",
     "Deslize cada livro devolvido para a estante certa antes que a pilha tombe, e ouça o sino: a cada badalada a regra de arquivamento muda.",
     "Depois do fechamento, a bibliotecária Dona Iolanda arquiva os devolvidos com o carrinho entre estantes até o teto e luminárias verdes, enquanto o gato Arquivo dorme sobre a pilha. Os livros chegam um a um, cada um com cor de lombada, altura e, mais adiante, faixa dourada. Deslizar para a esquerda ou para a direita manda o livro do topo para a estante daquele lado, e a placa mostra a regra da vez: por cor, por altura ou pela faixa. O truque é o sino da meia-noite: a cada tantos livros arquivados ele toca e troca a regra, então quem desliza no automático, seguindo a regra anterior, erra logo depois do sino. Livro na estante errada volta para o fim da pilha, custa tempo e acelera a chegada dos próximos. Se a pilha passar de 7 livros, ela tomba, acorda o Arquivo e a rodada acaba. Arquivar a quota da sala antes de tombar rende o carimbo da sala para a caderneta. São 8 salas, da Sala de Leitura, com 18 livros, à Biblioteca Inteira, com 34, com chegada cada vez mais rápida, sino mais frequente e a regra da faixa entrando da quarta sala em diante, estrelas por sala e recorde de pontos.",
     "Deslize para a esquerda ou para a direita para arquivar o livro do topo na estante certa, lendo a placa da regra antes de cada sino. Depois que o sino tocar, confira a regra nova antes de deslizar: o erro clássico é continuar na regra antiga. Não deixe a pilha passar de 7 livros.",
     "Biblioteca da Meia-Noite: Dona Iolanda arquivando livros devolvidos entre estantes altas e luminárias verdes, o gato Arquivo dormindo na pilha", True),

    ("nascente-do-ipe", "Nascente do Ipê", "Canaletas · Água", "Puzzle",
     "Gire os trechos de canaleta de argila e leve a água da nascente até a raiz do ipê antes que o sol seque tudo.",
     "No cerrado, a nascente brota entre pedras e o ipê espera água na raiz. Guará, Tamá e Ara acompanham da margem enquanto você gira, com um toque, cada trecho de canaleta de argila. A água avança em azul pelos trechos ligados à nascente, então o caminho se lê na tela: onde o azul para, é onde a canaleta está virada para o lado errado. Fechou o caminho, segure a ligação por um instante e a água chega à raiz e o ipê floresce. Os desvios em T regam mudinhas pelo caminho e rendem estrela, mas cada desvio pede giros a mais, e o sol é o relógio: trilhas de 50 a 62 segundos, com caminho novo gerado a cada rodada. São 8 trilhas, estrelas de 1 a 3, coleção de sementes, recorde de pontos e revanche em um toque.",
     "Toque num trecho de canaleta para girá-lo 90 graus. Siga o azul da água para achar onde o caminho quebra, feche a ligação da nascente até a raiz e mantenha por um instante. Desvios em T regam mudinhas e valem estrela, se o sol deixar.",
     "Nascente do Ipê: canaletas de argila no cerrado levando a água azul da nascente até a raiz do ipê florido, com Guará, Tamá e Ara na margem", True),

    ("mancha-de-tinta", "Mancha de Tinta", "Carimbos · Cores", "Puzzle",
     "Carimbe cores e faça a mancha de tinta engolir a página inteira antes de acabarem as carimbadas.",
     "Uma gota de tinta caiu no canto da página da Rá, a raposa de papel kraft da floresta de papel. A mancha é a parte com contorno branco: toque num pote de tinta e ela troca de cor, engolindo todos os quadradinhos vizinhos que já eram da cor nova, em cadeia. O objetivo é tingir a página inteira antes de acabarem as carimbadas, lendo a fronteira da mancha a cada toque: a cor certa é a que mais encosta nela, não a mais comum da página. Cada cor tem um símbolo próprio desenhado na casa, para ler a página sem depender só da cor. Folhas douradas valem pontos quando a mancha as alcança, e os furos da tesoura enferrujada cortam casas da folha e mudam o caminho da tinta. São 8 páginas, de 6x6 com 4 cores a 10x10 com 6, com página nova gerada a cada rodada, par de carimbadas mostrado na tela, estrelas de 1 a 3, coleção de carimbos e revanche em um toque.",
     "Toque num pote de tinta (ou numa casa da página) para carimbar aquela cor. A mancha troca de cor e engole os vizinhos da cor nova. Tinja a página inteira antes de acabarem as carimbadas.",
     "Mancha de Tinta: a página colorida da floresta de papel sendo tingida pela mancha, com os potes de tinta embaixo", False),

("semaforo-do-cruzamento", "Semáforo do Cruzamento", "Trânsito · Um toque", "Habilidade",
     "Um toque troca quem tem verde no cruzamento do bairro. Escoe o pico sem batida e sem travar o quarteirão.",
     "Você é o guarda da esquina em horário de pico. Carros, ônibus, caminhões e motos chegam dos quatro lados em ondas de demanda, alguns virando à direita, e um toque seu troca quem tem verde: norte-sul ou leste-oeste. Fila parada buzina e enche a barra de impaciência; se ela lotar, o quarteirão trava. Trocar com veículo ainda no meio do cruzamento chama o outro fluxo para cima dele e o quase-acidente vira batida, mas quase-acidente também vale ponto para quem tem coragem. Ônibus e caminhão demoram para sair do lugar, moto é rápida e impaciente, e ambulância esperando enche a barra depressa. São 8 cruzamentos, da Esquina da Padaria ao Réveillon na Esquina, com meta de veículos escoados, estrelas pelo pico de impaciência e recorde de pontos. Os veículos são desenhados em sprite stacking, fatias empilhadas que giram como fake-3D nas curvas.",
     "Toque em qualquer lugar para trocar quem tem verde. Espere o cruzamento esvaziar antes de chamar o outro fluxo, mas não deixe a fila buzinar demais: impaciência cheia trava o quarteirão.",
     "Semáforo do Cruzamento: guarda da esquina comandando o pico, ônibus e carros esperando o verde nos quatro lados",
     False),

    ("troco-da-barraca", "Troco da Barraca", "Conta de cabeça · Feira", "Puzzle",
     "Monte o troco exato da Dona Marta com as cédulas e moedas da caixa, antes que a fila desista.",
     "Na barraca de pastel da Dona Marta, cada freguês paga com nota grande e espera o troco. A placa de papel pardo mostra a conta e quanto ele pagou: nas duas primeiras ruas ela também mostra o troco, depois é conta de cabeça. Toque nas cédulas e moedas da grade para montar o valor exato e entregue. A caixa tem estoque limitado por denominação, então gastar as moedas pequenas à toa deixa o próximo troco difícil, e a nota do freguês só entra na caixa quando o troco sai certo. Montar com o menor número de peças rende bônus de troco enxuto, errar custa paciência e quebra o combo, e três desistências fecham a barraca. São 8 ruas de feira, da Rua das Flores à Feira de Natal, com meta de 6 a 10 fregueses, estrelas e recorde de pontos. O pombo ladrão de pastel vigia tudo do toldo.",
     "Leia a conta e a nota na placa, ache o troco de cabeça e toque nas cédulas e moedas para montar o valor exato. Guarde as moedas pequenas: a caixa tem estoque e o próximo freguês pode precisar delas.",
     "Troco da Barraca: Dona Marta de lenço vermelho na barraca de pastel, freguês estendendo a nota e a placa com a conta",
     False),

    ("sintoniza-a-sucata", "Sintoniza a Sucata", "Afinação · Oficina", "Puzzle",
     "Gire os botões da bancada até a onda de cada eletrodoméstico casar com a onda fantasma. Sem queimar os fusíveis.",
     "Na oficina de sucata, a Torra, torradeira mecânica de bandana, recebe eletrodomésticos velhos que chegam tremendo, tossindo poeira ou girando torto. Cada paciente tem uma onda saudável, a fantasma tracejada no osciloscópio, e a onda atual dele está desafinada. Gire ALTURA e LARGURA (e o DESLOCAMENTO, que abre no terceiro setor) até a onda verde casar com a fantasma e toque TESTAR. Cada teste queima um fusível: sem fusível ou sem paciência, o paciente vai embora, e três desistências fecham a oficina. Casar exato é afinação perfeita e vale bônus, e o clique metálico dos botões sobe de tom conforme a afinação chega perto, então dá para afinar de ouvido também. São 8 setores da oficina, do Setor dos Pneus ao Mutirão da Oficina, com meta de 4 a 8 consertos, estrelas e recorde de pontos.",
     "Gire os botões de ALTURA e LARGURA com os botões de menos e mais até a onda verde casar com a fantasma tracejada, e toque TESTAR. Do terceiro setor entra o DESLOCAMENTO, que desliza a onda de lado.",
     "Sintoniza a Sucata: osciloscópio da oficina com a onda verde do paciente quase casando com a onda fantasma saudável",
     False),

    ("desdobra-ra", "Desdobra, Rá!", "Dedução · Floresta de Papel", "Puzzle",
     "Desdobre o mapa da Rá lendo os números de tinta e carimbe onde as tesouras se escondem. Sem chute: sempre dá pra deduzir.",
     "O mapa da Floresta de Papel está dobrado em quadradinhos, e tesouras enferrujadas se escondem debaixo de algumas dobras. Toque para desdobrar: dobra limpa mostra um número de tinta dizendo quantas tesouras estão nas oito dobras vizinhas, e dobra sem tesoura vizinha abre as vizinhas em cascata. No modo CARIMBAR, marque com o carimbo vermelho onde a tesoura se esconde; tocando num número já aberto com os carimbos certos ao redor, o resto das vizinhas desdobra de uma vez. A Garça de Papel dá três dicas por página, cair numa tesoura rasga um dos três remendos e o vento, o tempo da página, só começa a soprar depois da primeira dobra. São 8 páginas, da Clareira ao Mapa Inteiro, de 5x6 com 4 tesouras a 7x9 com 12, com estrelas e recorde. E o mapa é honesto: cada página só entra no jogo se der para abrir inteira só deduzindo dos números, sem nunca precisar chutar.",
     "Toque numa dobra para desdobrar e leia o número de tinta: ele conta as tesouras nas oito dobras vizinhas. Use o modo CARIMBAR para marcar onde a tesoura se esconde e toque num número com os carimbos certos ao redor para abrir o resto de uma vez.",
     "Desdobra, Rá!: mapa de papel da raposa Rá com números de tinta e carimbos vermelhos marcando as tesouras escondidas",
     False),

    ("pastel-no-ponto", "Pastel no Ponto", "Timing · Reino da Feira", "Reflexo",
     "Frite o pastel da Dona Marta e sirva na janela dourada: cru não conta, queimado atrasa, no ponto rende gorjeta e combo.",
     "Na barraca da Dona Marta, o óleo já está quente e a fila não espera. Cada freguês pede um recheio, queijo, carne ou palmito: toque no recheio para mergulhar o pastel numa das três frigideiras e fique de olho no medidor de fritura. Servir na janela dourada é o ponto certo, com gorjeta e combo crescendo; tirar cedo demais entrega pastel cru, que não conta para a meta, e deixar passar queima o pastel e pede limpeza da frigideira antes do próximo. Pastel pronto sem pedido na hora espera na vitrine e sai no próximo freguês daquele recheio. São 8 ruas de feira com meta de fregueses satisfeitos, estrelas e recorde, mais o Turno Infinito para ver quantos pastéis no ponto você emenda antes de a fila desistir.",
     "Toque no recheio pedido para fritar e toque de novo na frigideira para servir quando o medidor estiver na janela dourada. Cru não conta para a meta e queimado trava a frigideira até limpar, então o segredo é o ponto, não a pressa.",
     "Pastel no Ponto: Dona Marta fritando pastéis nas três frigideiras da barraca, medidor na janela dourada",
     False),

    ("primeva", "PRIMEVA — Caçador de Essências", "Action RPG · Captura e transformação", "Ação",
     "Cace as Primevas de três regiões, sele a essência com a orbe e vista a forma da fera em combate.",
     "Você é Naiá, caçadora de essências em Auré. Entre em hunts na Floresta Ancestral de Virel, nas Cavernas de Oco Fundo e nas Ruínas Corrompidas de Sarrath, lure grupos de Primevas, enfraqueça cada criatura até a exaustão e sele a essência dela com a orbe de captura, sem parar o combate. Capturar desbloqueia a forma da fera: ataque próprio, três habilidades e um jeito diferente de lutar, com até três formas equipadas para alternar na hunt. São 22 Primevas colecionáveis em cinco raridades, elites, um chefe corrompido pela Cinza por região, bestiário com habitat e habilidades, e progresso salvo entre sessões. Jogue deitado, com joystick e botões de habilidade, ou no computador com WASD e teclas 1, 2 e 3.",
     "Mova com o joystick virtual ou WASD; o ataque é automático no inimigo próximo. Use as três habilidades nos botões à direita ou nas teclas 1, 2 e 3, troque de forma nos retratos ou com Q, e deixe a captura automática selar as Primevas exaustas, ou capture na mão com E.",
     "PRIMEVA: Naiá caçando Primevas na Floresta Ancestral de Virel, orbe de captura no ar", True),

]

# Vitrine da home: só os mais interessantes, nesta ordem (PRIMEVA primeiro).
# O booleano de destaque em JOGOS acompanha esta lista; a ordem manda aqui.
DESTAQUES_SLUGS = [
    "primeva",
    "xeque-na-nuvem",
    "ponte-de-papel",
    "sobrevivente-de-ondas",
    "elevador-lotado",
    "abelha-da-manha",
    "nascente-do-ipe",
    "biblioteca-da-meia-noite",
    "leilao-da-xepa",
    "carrinho-ladeira-abaixo",
]

CATEGORIAS = []
for _j in JOGOS:
    if _j[3] not in CATEGORIAS:
        CATEGORIAS.append(_j[3])

NUVEM_SVG = """<svg viewBox="0 0 220 150" role="img" aria-label="Nuvem fofa, marca da Nuvem Voadora">
      <ellipse cx="110" cy="108" rx="88" ry="36" fill="#ffffff"/>
      <circle cx="72" cy="84" r="38" fill="#ffffff"/>
      <circle cx="126" cy="66" r="46" fill="#ffffff"/>
      <circle cx="162" cy="92" r="30" fill="#ffffff"/>
      <circle cx="96" cy="98" r="6" fill="#12314a"/>
      <circle cx="132" cy="98" r="6" fill="#12314a"/>
      <path d="M102 114 Q114 124 126 114" stroke="#12314a" stroke-width="5" fill="none" stroke-linecap="round"/>
      <ellipse cx="76" cy="112" rx="10" ry="6" fill="#ffb3c2"/>
      <ellipse cx="152" cy="112" rx="10" ry="6" fill="#ffb3c2"/>
    </svg>"""

NUVEM_MINI = """<svg viewBox="0 0 220 150" aria-hidden="true"><ellipse cx="110" cy="108" rx="88" ry="36" fill="#ffffff"/><circle cx="72" cy="84" r="38" fill="#ffffff"/><circle cx="126" cy="66" r="46" fill="#ffffff"/><circle cx="162" cy="92" r="30" fill="#ffffff"/><circle cx="96" cy="98" r="6" fill="#12314a"/><circle cx="132" cy="98" r="6" fill="#12314a"/><path d="M102 114 Q114 124 126 114" stroke="#12314a" stroke-width="5" fill="none" stroke-linecap="round"/></svg>"""

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 70'%3E"
           "%3Cellipse cx='50' cy='48' rx='38' ry='18' fill='%23ffffff'/%3E"
           "%3Ccircle cx='38' cy='36' r='17' fill='%23ffffff'/%3E"
           "%3Ccircle cx='60' cy='30' r='20' fill='%23ffffff'/%3E%3C/svg%3E")


def esc(texto):
    return html.escape(texto, quote=True)


def thumb(slug):
    return f"{THUMB_BASE}/{slug}.jpg"


def slugify(texto):
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return sem_acento.lower().replace(" ", "-")


def url_jogo(slug):
    return f"{DOMINIO}/jogo/{slug}/"


def url_listagem():
    return f"{DOMINIO}/jogos/"


def url_categoria(categoria):
    return f"{DOMINIO}/jogos/{CATEGORIA_INFO[categoria][0]}/"


def jogos_da_categoria(categoria):
    return [j for j in JOGOS if j[3] == categoria]


def cabecalho(titulo, descricao, canonica, imagem, prefixo, jsonld, tipo_og="website"):
    blocos = "\n".join(
        '<script type="application/ld+json">\n'
        + json.dumps(d, ensure_ascii=False, indent=2)
        + "\n</script>"
        for d in jsonld
    )
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">{GTM_HEAD}
<title>{esc(titulo)}</title>
<meta name="description" content="{esc(descricao)}">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#2f9be8">
<link rel="canonical" href="{canonica}">
<link rel="icon" href="{FAVICON}">
<meta property="og:type" content="{tipo_og}">
<meta property="og:site_name" content="Nuvem Voadora Games">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{esc(titulo)}">
<meta property="og:description" content="{esc(descricao)}">
<meta property="og:url" content="{canonica}">
<meta property="og:image" content="{imagem}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(titulo)}">
<meta name="twitter:description" content="{esc(descricao)}">
<meta name="twitter:image" content="{imagem}">
<link rel="stylesheet" href="{prefixo}assets/portal.css">
{blocos}
</head>
<body>
{GTM_NOSCRIPT}"""


def topo(prefixo):
    return f"""<header class="topo">
  <div class="wrap">
    <a class="marca" href="{prefixo}index.html">{NUVEM_MINI}<span>Nuvem Voadora <span class="amarelo">Games</span></span></a>
    <nav aria-label="Navegação principal">
      <a href="{prefixo}jogos/">Jogos</a>
      <a href="{prefixo}diario/">Diário</a>
      <a href="{prefixo}index.html#sobre">O estúdio</a>
    </nav>
  </div>
</header>
"""


def rodape(prefixo):
    categorias_rodape = "\n      ".join(
        f'<a href="{prefixo}jogos/{CATEGORIA_INFO[c][0]}/">{esc(CATEGORIA_INFO[c][1])}</a>'
        for c in CATEGORIAS
    )
    return f"""<footer>
  <div class="wrap">
    <p class="marca">Nuvem Voadora Games</p>
    <p>Jogos mobile grátis da Nuvem Voadora Studios, jogáveis direto no navegador, sem instalar nada. Um experimento de criar jogos com IA e direção humana, sem virar slop.</p>
    <nav aria-label="Links do rodapé">
      <a href="{prefixo}jogos/">Todos os jogos</a>
      <a href="{prefixo}diario/">Diário do estúdio</a>
      <a href="{PORTFOLIO}">Portfólio e manifesto do estúdio</a>
      <a href="{GITHUB}">github.com/son-goku-dev</a>
    </nav>
    <nav class="rodape-categorias" aria-label="Jogos por categoria">
      {categorias_rodape}
    </nav>
    <p>Feito em Godot, jogável no navegador e exportável para Android.</p>
    <p><button class="link-privacidade" type="button" data-rever-consentimento>Privacidade e cookies</button></p>
  </div>
</footer>
<script src="{prefixo}assets/portal.js" defer></script>
</body>
</html>
"""


def card(jogo, prefixo):
    slug, nome, genero, categoria, curta, _longa, _como, alt, _dest = jogo
    return f"""      <article class="card" data-nome="{esc(nome)}" data-categoria="{esc(categoria)}">
        <img class="foto" src="{thumb(slug)}" alt="{esc(alt)}" loading="lazy" width="540" height="337">
        <span class="genero">{esc(genero)}</span>
        <div class="corpo">
          <h3><a href="{prefixo}jogo/{slug}/">{esc(nome)}</a></h3>
          <p>{esc(curta)}</p>
          <a class="botao" href="{prefixo}jogo/{slug}/" aria-label="Jogar {esc(nome)}" data-jogar-clique data-jogo-slug="{esc(slug)}" data-jogo-nome="{esc(nome)}" data-origem="card">Jogar</a>
        </div>
      </article>"""


def organizacao():
    return {
        "@type": "Organization",
        "name": "Nuvem Voadora Studios",
        "url": PORTFOLIO,
        "sameAs": [PORTFOLIO, GITHUB],
    }


def gerar_home():
    titulo = "Nuvem Voadora Games — jogos mobile grátis no navegador"
    descricao = (f"Portal da Nuvem Voadora Studios com {len(JOGOS)} jogos mobile grátis: "
                 "puzzle, corrida, idle, ritmo e mais, jogáveis direto no "
                 "navegador do celular, sem instalar nada.")
    jsonld = [
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "Nuvem Voadora Games",
            "url": DOMINIO + "/",
            "inLanguage": "pt-BR",
            "description": descricao,
            "publisher": organizacao(),
        },
        {
            "@context": "https://schema.org",
            **organizacao(),
        },
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": "Jogos da Nuvem Voadora Games",
            "numberOfItems": len(JOGOS),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "name": j[1],
                    "url": url_jogo(j[0]),
                }
                for i, j in enumerate(JOGOS)
            ],
        },
    ]
    por_slug = {j[0]: j for j in JOGOS}
    destaques = [por_slug[slug] for slug in DESTAQUES_SLUGS]
    filtros = "\n".join(
        [f'        <button class="filtro" type="button" data-categoria="todos" aria-pressed="true">Todos</button>']
        + [
            f'        <button class="filtro" type="button" data-categoria="{esc(c)}" aria-pressed="false">{esc(c)}</button>'
            for c in CATEGORIAS
        ]
    )
    pagina = cabecalho(titulo, descricao, DOMINIO + "/", thumb("torre-infinita"), "", jsonld)
    pagina += topo("")
    pagina += f"""<main>
<header class="hero">
  <svg class="nuvem-bg" style="top:12%;left:0;width:150px" viewBox="0 0 100 70" aria-hidden="true"><ellipse cx="50" cy="48" rx="38" ry="17" fill="#fff"/><circle cx="38" cy="36" r="16" fill="#fff"/><circle cx="60" cy="30" r="19" fill="#fff"/></svg>
  <svg class="nuvem-bg" style="top:55%;left:0;width:100px;animation-duration:85s;animation-delay:-30s" viewBox="0 0 100 70" aria-hidden="true"><ellipse cx="50" cy="48" rx="38" ry="17" fill="#fff"/><circle cx="38" cy="36" r="16" fill="#fff"/><circle cx="60" cy="30" r="19" fill="#fff"/></svg>
  <svg class="nuvem-bg" style="top:30%;left:0;width:80px;animation-duration:70s;animation-delay:-50s" viewBox="0 0 100 70" aria-hidden="true"><ellipse cx="50" cy="48" rx="38" ry="17" fill="#fff"/><circle cx="38" cy="36" r="16" fill="#fff"/><circle cx="60" cy="30" r="19" fill="#fff"/></svg>
  <div class="wrap">
    <div class="nuvem-logo">{NUVEM_SVG}</div>
    <h1>Nuvem Voadora <span class="amarelo">Games</span></h1>
    <p class="frase">Jogos mobile grátis, direto no navegador do celular. Sem instalar, sem cadastro: abriu, jogou.</p>
    <div class="acoes">
      <a class="botao" href="jogos/">Ver todos os jogos</a>
      <a class="botao claro" href="#sobre">Conhecer o estúdio</a>
    </div>
  </div>
  <svg class="onda" viewBox="0 0 1440 70" preserveAspectRatio="none" aria-hidden="true"><path d="M0 45 Q 180 5 360 35 T 720 35 T 1080 35 T 1440 35 L1440 70 L0 70 Z" fill="#eaf6fe"/></svg>
</header>

<section id="destaques" aria-labelledby="titulo-destaques">
  <div class="wrap">
    <h2 class="secao-titulo" id="titulo-destaques">Destaques</h2>
    <p class="secao-sub">Dez para começar: o PRIMEVA na frente, xadrez com truques, ponte desenhada à mão, ondas de papel, elevador lotado e os mais refinados do catálogo. O resto está logo abaixo.</p>
    <div class="grade destaques">
"""
    pagina += "\n".join(card(j, "") for j in destaques)
    pagina += f"""
    </div>
  </div>
</section>

<section id="jogos" aria-labelledby="titulo-jogos">
  <div class="wrap">
    <h2 class="secao-titulo" id="titulo-jogos">Todos os jogos</h2>
    <p class="secao-sub">São {len(JOGOS)} joguinhos feitos um por vez, testados no celular antes de publicar. Busque pelo nome ou filtre pela categoria.</p>
    <div class="ferramentas">
      <div class="busca">
        <label for="busca-jogo">Buscar jogo pelo nome</label>
        <input id="busca-jogo" type="search" placeholder="Buscar jogo pelo nome" autocomplete="off">
      </div>
      <div class="filtros" role="group" aria-label="Filtrar por categoria">
{filtros}
      </div>
    </div>
    <div class="grade" id="grade-jogos">
"""
    pagina += "\n".join(card(j, "") for j in JOGOS)
    pagina += f"""
    </div>
    <p class="sem-resultado" id="sem-resultado" hidden>Nenhum jogo com esse nome nessa categoria. Tente outra busca.</p>
    <p class="ver-listagem"><a class="botao claro" href="jogos/">Abrir a página com todos os jogos</a></p>
  </div>
</section>

<section class="sobre" id="sobre" aria-labelledby="titulo-sobre">
  <div class="wrap">
    <h2 class="secao-titulo" id="titulo-sobre">O estúdio por trás</h2>
    <p class="secao-sub">Quem faz esses jogos e por quê.</p>
    <div class="texto">
      <p class="destaque">Isso aqui é um experimento: dá pra fazer jogo com IA sem o resultado ficar com cara de slop?</p>
      <p>A Nuvem Voadora Studios é um desenvolvedor, uma IA e uma nuvem. O humano dá a direção, a IA constrói, o humano joga no celular e manda corrigir o que irrita: texto cortado, dificuldade impossível, botão apagado. É esse vai e volta que separa o experimento do descuido em escala.</p>
      <p>Sem pretensão de fazer jogo melhor que gente que faz jogo. A proposta é menor e honesta: joguinho pequeno, bem acabado no que se propõe, que você entende em cinco segundos e joga por dois minutos sem raiva do tempo perdido.</p>
      <div class="acoes">
        <a class="botao" href="{PORTFOLIO}">Ler o manifesto completo</a>
      </div>
    </div>
  </div>
</section>
</main>
"""
    pagina += rodape("")
    return pagina


def relacionados(jogo):
    slug, _nome, _genero, categoria = jogo[0], jogo[1], jogo[2], jogo[3]
    mesmos = [j for j in JOGOS if j[0] != slug and j[3] == categoria]
    outros = [j for j in JOGOS if j[0] != slug and j[3] != categoria]
    return (mesmos + outros)[:4]


def gerar_jogo(jogo):
    slug, nome, genero, categoria, curta, longa, como, alt, _dest = jogo
    prefixo = "../../"
    titulo = f"{nome} — jogar grátis online | Nuvem Voadora Games"
    descricao = f"Jogue {nome} grátis no navegador, sem instalar. {curta}"
    canonica = url_jogo(slug)
    jsonld = [
        {
            "@context": "https://schema.org",
            "@type": "VideoGame",
            "name": nome,
            "description": longa,
            "genre": genero,
            "gamePlatform": ["Web", "Android"],
            "applicationCategory": "Game",
            "operatingSystem": "Web",
            "inLanguage": "pt-BR",
            "url": canonica,
            "image": thumb(slug),
            "author": organizacao(),
            "publisher": organizacao(),
            "offers": {
                "@type": "Offer",
                "price": "0",
                "priceCurrency": "BRL",
                "availability": "https://schema.org/InStock",
                "url": canonica,
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"},
                {"@type": "ListItem", "position": 2, "name": "Jogos", "item": url_listagem()},
                {"@type": "ListItem", "position": 3, "name": CATEGORIA_INFO[categoria][1], "item": url_categoria(categoria)},
                {"@type": "ListItem", "position": 4, "name": nome, "item": canonica},
            ],
        },
    ]
    dicas, faq = GUIAS[slug]
    jsonld.append({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": pergunta,
                "acceptedAnswer": {"@type": "Answer", "text": resposta},
            }
            for pergunta, resposta in faq
        ],
    })
    rel = relacionados(jogo)
    creditos_html = ""
    if slug in CREDITOS:
        itens = "\n".join(
            f'      <li><a href="{esc(link)}" target="_blank" rel="noopener">{esc(autor)}</a> — {esc(asset)} ({esc(licenca)})</li>'
            for autor, asset, licenca, link in CREDITOS[slug]
        )
        creditos_html = f"""    <h2 id="creditos">Créditos dos assets</h2>
    <p>Arte de terceiros com licença livre, recortada e recolorida para o jogo. Os mesmos créditos estão na tela de Créditos dentro do jogo, com link para a página de cada autor. Som e design são próprios do estúdio.</p>
    <ul class="dicas">
{itens}
    </ul>
"""
    dicas_html = "\n".join(f"      <li>{esc(d)}</li>" for d in dicas)
    faq_html = "\n".join(
        f"      <details><summary>{esc(pergunta)}</summary><p>{esc(resposta)}</p></details>"
        for pergunta, resposta in faq
    )
    pagina = cabecalho(titulo, descricao, canonica, thumb(slug), prefixo, jsonld, tipo_og="article")
    pagina += topo(prefixo)
    pagina += f"""<main>
<div class="wrap">
  <nav class="breadcrumb" aria-label="Você está aqui">
    <ol>
      <li><a href="../../index.html">Início</a></li>
      <li><a href="../../jogos/">Jogos</a></li>
      <li><a href="../../jogos/{CATEGORIA_INFO[categoria][0]}/">{esc(CATEGORIA_INFO[categoria][1])}</a></li>
      <li aria-current="page">{esc(nome)}</li>
    </ol>
  </nav>

  <header class="jogo-cabeca">
    <span class="genero">{esc(genero)}</span>
    <h1>{esc(nome)}</h1>
    <p class="resumo">{esc(curta)}</p>
  </header>

  <section class="palco" aria-label="Jogar {esc(nome)}">
    <div class="moldura">
      <div class="fachada" data-jogo-src="{JOGOS_BASE}/{slug}/" data-jogo-titulo="{esc(nome)} — jogo jogável" data-jogo-slug="{esc(slug)}" data-jogo-nome="{esc(nome)}">
        <img src="{thumb(slug)}" alt="{esc(alt)}" width="540" height="337">
        <span class="veu" aria-hidden="true"></span>
        <div class="chamada">
          <span class="play" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M6 3.5v17l14-8.5Z" fill="#ffffff"/></svg></span>
          <button class="botao fachada-botao" type="button" data-jogar aria-label="Jogar {esc(nome)} agora nesta página, grátis e sem instalar">Jogar agora</button>
          <button class="botao claro fachada-botao" type="button" data-jogar-tela-cheia aria-label="Jogar {esc(nome)} em tela cheia, grátis e sem instalar"><svg class="icone-expandir" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>Jogar em tela cheia</button>
          <span class="gratis">Grátis, direto no navegador, sem instalar</span>
        </div>
      </div>
    </div>
    <div class="palco-acoes">
      <button class="botao claro" type="button" data-tela-cheia><svg class="icone-expandir" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>Tela cheia</button>
      <a class="botao claro" href="{JOGOS_BASE}/{slug}/" target="_blank" rel="noopener" data-jogar-clique data-jogo-slug="{esc(slug)}" data-jogo-nome="{esc(nome)}" data-origem="nova-aba">Abrir em nova aba</a>
    </div>
    <p class="palco-aviso" data-aviso-tela-cheia hidden>Este navegador não permite tela cheia aqui dentro, então abrimos o jogo em uma nova aba para você jogar ocupando a tela toda.</p>
    <p class="palco-nota">O jogo só carrega depois do clique, para não gastar seus dados à toa. Funciona com toque no celular e com mouse e teclado no computador.</p>
  </section>

  <article class="jogo-texto">
    <h2>Sobre {esc(nome)}</h2>
    <p>{esc(longa)}</p>
    <div class="como-joga">
      <h2>Como joga</h2>
      <p>{esc(como)}</p>
    </div>
    <h2>Dicas para ir mais longe</h2>
    <ul class="dicas">
{dicas_html}
    </ul>
    <h2>Perguntas frequentes</h2>
    <div class="faq">
{faq_html}
    </div>
{creditos_html}    <h2>Grátis e sem instalar</h2>
    <p>{esc(nome)} é um jogo mobile da Nuvem Voadora Studios, feito em Godot e jogável direto no navegador, no celular ou no computador. Não precisa baixar, instalar nem criar conta: toque em Jogar agora aqui em cima e a partida começa. Seu recorde fica salvo no próprio navegador.</p>
  </article>
</div>

<section aria-labelledby="titulo-relacionados">
  <div class="wrap">
    <h2 class="secao-titulo" id="titulo-relacionados">Você também pode gostar</h2>
    <p class="secao-sub">Outros jogos de {esc(categoria.lower())} e afins do portal, todos grátis no navegador.</p>
    <div class="grade">
"""
    pagina += "\n".join(card(j, prefixo) for j in rel)
    pagina += """
    </div>
  </div>
</section>
</main>
"""
    pagina += rodape(prefixo)
    return pagina


def ferramentas(prefixo):
    filtros = "\n".join(
        ['        <button class="filtro" type="button" data-categoria="todos" aria-pressed="true">Todos</button>']
        + [
            f'        <button class="filtro" type="button" data-categoria="{esc(c)}" aria-pressed="false">{esc(c)}</button>'
            for c in CATEGORIAS
        ]
    )
    return f"""    <div class="ferramentas">
      <div class="busca">
        <label for="busca-jogo">Buscar jogo pelo nome</label>
        <input id="busca-jogo" type="search" placeholder="Buscar jogo pelo nome" autocomplete="off">
      </div>
      <div class="filtros" role="group" aria-label="Filtrar por categoria">
{filtros}
      </div>
    </div>"""


def links_categorias(prefixo, atual=None):
    itens = [f'<a href="{prefixo}jogos/">Todos os jogos</a>']
    for c in CATEGORIAS:
        if c == atual:
            itens.append(f'<span aria-current="page">{esc(CATEGORIA_INFO[c][1])}</span>')
        else:
            itens.append(f'<a href="{prefixo}jogos/{CATEGORIA_INFO[c][0]}/">{esc(CATEGORIA_INFO[c][1])}</a>')
    return "\n      ".join(itens)


def gerar_listagem(categoria=None):
    if categoria is None:
        prefixo = "../"
        jogos = JOGOS
        titulo = f"Todos os jogos grátis online ({len(JOGOS)}) | Nuvem Voadora Games"
        descricao = (f"Lista completa com os {len(JOGOS)} jogos mobile grátis da Nuvem Voadora Studios: "
                     "puzzle, corrida, idle, ação, ritmo e mais, jogáveis no navegador sem instalar.")
        canonica = url_listagem()
        cabeca = "Todos os jogos"
        intro = ("O catálogo completo do portal, num lugar só. Cada jogo é pequeno de propósito: "
                 "loop simples, partida curta, revanche imediata e acabamento testado no celular antes de publicar. "
                 "Busque pelo nome, filtre pela categoria ou navegue pelas listagens temáticas.")
        breadcrumb_itens = [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"},
            {"@type": "ListItem", "position": 2, "name": "Jogos", "item": canonica},
        ]
        breadcrumb_html = """      <li><a href="../index.html">Início</a></li>
      <li aria-current="page">Jogos</li>"""
    else:
        prefixo = "../../"
        slug_cat, titulo_cat, intro = CATEGORIA_INFO[categoria]
        jogos = jogos_da_categoria(categoria)
        titulo = f"{titulo_cat} grátis online | Nuvem Voadora Games"
        descricao = (f"{titulo_cat} grátis para jogar no navegador, sem instalar: "
                     + ", ".join(j[1] for j in jogos) + ".")
        canonica = url_categoria(categoria)
        cabeca = titulo_cat
        breadcrumb_itens = [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"},
            {"@type": "ListItem", "position": 2, "name": "Jogos", "item": url_listagem()},
            {"@type": "ListItem", "position": 3, "name": titulo_cat, "item": canonica},
        ]
        breadcrumb_html = f"""      <li><a href="../../index.html">Início</a></li>
      <li><a href="../../jogos/">Jogos</a></li>
      <li aria-current="page">{esc(titulo_cat)}</li>"""
    jsonld = [
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": cabeca + " da Nuvem Voadora Games",
            "numberOfItems": len(jogos),
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": j[1], "url": url_jogo(j[0])}
                for i, j in enumerate(jogos)
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": breadcrumb_itens,
        },
    ]
    pagina = cabecalho(titulo, descricao, canonica, thumb(jogos[0][0]), prefixo, jsonld)
    pagina += topo(prefixo)
    atributo_categoria = (
        f' data-categoria-vista="{esc(CATEGORIA_INFO[categoria][0])}"'
        f' data-categoria-nome="{esc(categoria)}"'
        if categoria is not None else ""
    )
    pagina += f"""<main{atributo_categoria}>
<div class="wrap">
  <nav class="breadcrumb" aria-label="Você está aqui">
    <ol>
{breadcrumb_html}
    </ol>
  </nav>
  <header class="listagem-cabeca">
    <h1>{esc(cabeca)}</h1>
    <p class="resumo">{esc(intro)}</p>
  </header>
  <nav class="categorias-links" aria-label="Jogos por categoria">
      {links_categorias(prefixo, categoria)}
  </nav>
"""
    if categoria is None:
        pagina += ferramentas(prefixo) + "\n"
    pagina += '    <div class="grade" id="grade-jogos">\n'
    pagina += "\n".join(card(j, prefixo) for j in jogos)
    pagina += """
    </div>
    <p class="sem-resultado" id="sem-resultado" hidden>Nenhum jogo com esse nome nessa categoria. Tente outra busca.</p>
</div>
</main>
"""
    pagina += rodape(prefixo)
    return pagina


def gerar_redirect(jogo):
    slug, nome = jogo[0], jogo[1]
    destino = f"../../jogo/{slug}/"
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{esc(nome)} mudou de endereço | Nuvem Voadora Games</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{url_jogo(slug)}">
<meta http-equiv="refresh" content="0; url={destino}">
</head>
<body>
<p>{esc(nome)} agora mora em <a href="{destino}">{url_jogo(slug)}</a>. Redirecionando...</p>
</body>
</html>
"""


def url_post(post):
    return f"{DOMINIO}/diario/{post['slug']}/"


def gerar_redirect_post(slug_antigo, ancora, titulo_antigo):
    destino = f"../dia-1-nasceu-um-estudio/#{ancora}"
    canonica = f"{DOMINIO}/diario/dia-1-nasceu-um-estudio/"
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{esc(titulo_antigo)} virou parte do Dia 1 | Nuvem Voadora Games</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{canonica}">
<meta http-equiv="refresh" content="0; url={destino}">
</head>
<body>
<p>Este texto agora é um capítulo de <a href="{destino}">Dia 1: nasceu um estúdio</a>. Redirecionando...</p>
</body>
</html>
"""


def gerar_diario():
    prefixo = "../"
    titulo = "Diário do estúdio | Nuvem Voadora Games"
    descricao = ("Bastidores da Nuvem Voadora Studios em série: o Dia 1 do estúdio, as skills de gamedev "
                 "no template e o diagnóstico de por que todo jogo era uma nuvenzinha.")
    canonica = DOMINIO + "/diario/"
    jsonld = [
        {
            "@context": "https://schema.org",
            "@type": "Blog",
            "name": "Diário do estúdio",
            "url": canonica,
            "inLanguage": "pt-BR",
            "description": descricao,
            "publisher": organizacao(),
            "blogPost": [
                {"@type": "BlogPosting", "headline": post["titulo"], "url": url_post(post),
                 "datePublished": LASTMOD}
                for post in POSTS
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"},
                {"@type": "ListItem", "position": 2, "name": "Diário", "item": canonica},
            ],
        },
    ]
    pagina = cabecalho(titulo, descricao, canonica, thumb(POSTS[0]["imagem"]), prefixo, jsonld)
    pagina += topo(prefixo)
    pagina += """<main>
<div class="wrap">
  <nav class="breadcrumb" aria-label="Você está aqui">
    <ol>
      <li><a href="../index.html">Início</a></li>
      <li aria-current="page">Diário</li>
    </ol>
  </nav>
  <header class="listagem-cabeca">
    <h1>Diário do estúdio</h1>
    <p class="resumo">Bastidores do experimento: como os jogos nascem, o que quebra no caminho e o que o playtest no celular manda corrigir. Sem texto de marketing, só o processo como ele é.</p>
  </header>
  <div class="diario-lista">
"""
    for post in POSTS:
        pagina += f"""    <article class="diario-item">
      <a class="diario-foto" href="{post['slug']}/"><img src="{thumb(post['imagem'])}" alt="Ilustração do post {esc(post['titulo'])}" loading="lazy" width="540" height="337"></a>
      <div class="diario-corpo">
        <p class="diario-data"><time datetime="{LASTMOD}">22 de dezembro de 2026</time></p>
        <h2><a href="{post['slug']}/">{esc(post['titulo'])}</a></h2>
        <p>{esc(post['descricao'])}</p>
        <a class="botao" href="{post['slug']}/">Ler o post</a>
      </div>
    </article>
"""
    pagina += """  </div>
</div>
</main>
"""
    pagina += rodape(prefixo)
    return pagina


def gerar_post(post):
    prefixo = "../../"
    titulo = f"{post['titulo']} | Diário da Nuvem Voadora"
    canonica = url_post(post)
    jsonld = [
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": post["titulo"],
            "description": post["descricao"],
            "image": thumb(post["imagem"]),
            "datePublished": LASTMOD,
            "dateModified": LASTMOD,
            "inLanguage": "pt-BR",
            "url": canonica,
            "mainEntityOfPage": canonica,
            "author": {"@type": "Person", "name": "Vinícius Casarin"},
            "publisher": organizacao(),
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"},
                {"@type": "ListItem", "position": 2, "name": "Diário", "item": DOMINIO + "/diario/"},
                {"@type": "ListItem", "position": 3, "name": post["titulo"], "item": canonica},
            ],
        },
    ]
    corpo = ""
    for bloco in post["corpo"]:
        if bloco[0] == "h2":
            ancora = f' id="{esc(bloco[2])}"' if len(bloco) > 2 else ""
            corpo += f"    <h2{ancora}>{esc(bloco[1])}</h2>\n"
        elif bloco[0] == "links":
            # ("links", "texto antes", [(rótulo, href relativo), ...])
            ancoras = " · ".join(
                f'<a href="{esc(href)}">{esc(rotulo)}</a>' for rotulo, href in bloco[2]
            )
            corpo += f"    <p>{esc(bloco[1])} {ancoras}</p>\n"
        else:
            corpo += f"    <p>{esc(bloco[1])}</p>\n"
    outros = [p for p in POSTS if p["slug"] != post["slug"]]
    outros_html = "\n".join(
        f'      <li><a href="../{p["slug"]}/">{esc(p["titulo"])}</a></li>' for p in outros
    )
    pagina = cabecalho(titulo, post["descricao"], canonica, thumb(post["imagem"]),
                       prefixo, jsonld, tipo_og="article")
    pagina += topo(prefixo)
    pagina += f"""<main>
<div class="wrap">
  <nav class="breadcrumb" aria-label="Você está aqui">
    <ol>
      <li><a href="../../index.html">Início</a></li>
      <li><a href="../../diario/">Diário</a></li>
      <li aria-current="page">{esc(post['titulo'])}</li>
    </ol>
  </nav>
  <article class="post">
    <header class="post-cabeca">
      <p class="diario-data"><time datetime="{LASTMOD}">22 de dezembro de 2026</time></p>
      <h1>{esc(post['titulo'])}</h1>
      <p class="resumo">{esc(post['subtitulo'])}</p>
      <img class="post-foto" src="{thumb(post['imagem'])}" alt="Ilustração do post {esc(post['titulo'])}" width="540" height="337">
    </header>
    <div class="post-texto">
{corpo}    </div>
    <div class="post-acoes">
      <a class="botao" href="../../jogos/">Ver todos os jogos</a>
      <a class="botao claro" href="../../diario/">Voltar ao diário</a>
    </div>
    <nav class="post-outros" aria-label="Outros posts do diário">
      <h2>Continue lendo</h2>
      <ul>
{outros_html}
      </ul>
    </nav>
  </article>
</div>
</main>
"""
    pagina += rodape(prefixo)
    return pagina


def gerar_feed():
    itens = ""
    for post in POSTS:
        itens += f"""    <item>
      <title>{esc(post['titulo'])}</title>
      <link>{url_post(post)}</link>
      <guid isPermaLink="true">{url_post(post)}</guid>
      <description>{esc(post['descricao'])}</description>
      <pubDate>Tue, 22 Dec 2026 12:00:00 -0300</pubDate>
    </item>
"""
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>Diário do estúdio — Nuvem Voadora Games</title>
    <link>{DOMINIO}/diario/</link>
    <description>Bastidores da Nuvem Voadora Studios: jogos com IA sem slop, Godot no navegador e playtest no celular.</description>
    <language>pt-BR</language>
{itens}  </channel>
</rss>
"""


def gerar_sitemap():
    urls = ([DOMINIO + "/", url_listagem()]
            + [url_categoria(c) for c in CATEGORIAS]
            + [url_jogo(j[0]) for j in JOGOS]
            + [DOMINIO + "/diario/"]
            + [url_post(p) for p in POSTS])
    itens = "\n".join(
        f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{LASTMOD}</lastmod>\n  </url>"
        for u in urls
    )
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f"{itens}\n</urlset>\n")


def gerar_robots():
    return ("User-agent: *\n"
            "Allow: /\n"
            "\n"
            f"Sitemap: {DOMINIO}/sitemap.xml\n")


def gerar_llms():
    linhas = [
        "# Nuvem Voadora Games",
        "",
        "> Portal de jogos mobile grátis da Nuvem Voadora Studios, jogáveis "
        "direto no navegador (celular ou computador), sem instalar e sem cadastro.",
        "",
        "A Nuvem Voadora Studios é um experimento de criar jogos com IA sem que "
        "virem slop: um desenvolvedor dá a direção, a IA constrói em Godot, o "
        "humano joga no celular e manda corrigir o que está ruim. Sem pretensão "
        "de superar jogos feitos por humanos; a proposta é usar IA com bom "
        "gosto e direção humana para fazer experiências pequenas e bem acabadas. "
        f"Portfólio e manifesto: {PORTFOLIO}",
        "",
        "## Jogos",
        "",
    ]
    for slug, nome, genero, _cat, curta, _longa, _como, _alt, _dest in JOGOS:
        linhas.append(f"- [{nome}]({url_jogo(slug)}): {genero}. {curta}")
    linhas += ["", "## Categorias", ""]
    for categoria in CATEGORIAS:
        nomes = ", ".join(j[1] for j in jogos_da_categoria(categoria))
        linhas.append(f"- [{CATEGORIA_INFO[categoria][1]}]({url_categoria(categoria)}): {nomes}.")
    linhas += ["", "## Diário do estúdio", ""]
    for post in POSTS:
        linhas.append(f"- [{post['titulo']}]({url_post(post)}): {post['descricao']}")
    linhas += [
        "",
        "## Informações",
        "",
        f"- Site: {DOMINIO}/",
        f"- Portfólio do estúdio: {PORTFOLIO}",
        f"- Código e jogos no GitHub: {GITHUB}",
        "- Preço: todos os jogos são gratuitos.",
        "- Plataformas: navegador web (celular e computador); projetos em Godot exportáveis para Android.",
        "- Idioma: português brasileiro.",
        "",
    ]
    return "\n".join(linhas)


def escrever(caminho, conteudo):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)


def main():
    escrever(os.path.join(RAIZ, "index.html"), gerar_home())
    escrever(os.path.join(RAIZ, "jogos", "index.html"), gerar_listagem())
    for categoria in CATEGORIAS:
        escrever(os.path.join(RAIZ, "jogos", CATEGORIA_INFO[categoria][0], "index.html"),
                 gerar_listagem(categoria))
    for jogo in JOGOS:
        escrever(os.path.join(RAIZ, "jogo", jogo[0], "index.html"), gerar_jogo(jogo))
        escrever(os.path.join(RAIZ, "jogos", jogo[0], "index.html"), gerar_redirect(jogo))
    escrever(os.path.join(RAIZ, "diario", "index.html"), gerar_diario())
    for post in POSTS:
        escrever(os.path.join(RAIZ, "diario", post["slug"], "index.html"), gerar_post(post))
    for slug_antigo, (ancora, titulo_antigo) in REDIRECTS_POSTS.items():
        escrever(os.path.join(RAIZ, "diario", slug_antigo, "index.html"),
                 gerar_redirect_post(slug_antigo, ancora, titulo_antigo))
    escrever(os.path.join(RAIZ, "diario", "feed.xml"), gerar_feed())
    escrever(os.path.join(RAIZ, "sitemap.xml"), gerar_sitemap())
    escrever(os.path.join(RAIZ, "robots.txt"), gerar_robots())
    escrever(os.path.join(RAIZ, "llms.txt"), gerar_llms())
    print(f"Gerado: home + listagem + {len(CATEGORIAS)} categorias + {len(JOGOS)} páginas "
          f"em /jogo/ + {len(JOGOS)} redirects + diário com {len(POSTS)} posts "
          f"+ {len(REDIRECTS_POSTS)} redirects de posts em {RAIZ}")


if __name__ == "__main__":
    main()
