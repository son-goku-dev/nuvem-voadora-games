"""Conteúdo editorial do portal: categorias, guias/FAQ dos jogos e Diário.

Separado de gerar.py para o gerador continuar legível. Ao entrar jogo novo,
adicione a entrada em JOGOS (gerar.py) e o guia dele aqui em GUIAS.
"""

# categoria -> (slug da URL, título da listagem, introdução)
CATEGORIA_INFO = {
    "Habilidade": (
        "habilidade",
        "Jogos de habilidade",
        "Aqui o dedo manda: precisão, timing e leitura do movimento decidem a partida. São jogos de um controle só, fáceis de entender em segundos e difíceis de dominar, daqueles em que o erro é sempre por um palmo e a revanche vem na hora.",
    ),
    "Puzzle": (
        "puzzle",
        "Jogos de puzzle",
        "Quebra-cabeças para jogar sem pressa ou contra a própria bagunça: fundir frutas, encaixar blocos, liberar a saída do estacionamento e repetir sequências de memória. Cada um tem sua lógica, todos cabem numa pausa curta.",
    ),
    "Ação": (
        "acao",
        "Jogos de ação",
        "Reflexo e posicionamento em tempo real: sobreviver a ondas de inimigos montando a própria build ou disputar orbes numa arena onde tamanho é poder e também é alvo. Partidas intensas, derrota rápida e vontade imediata de tentar de novo.",
    ),
    "Estratégia": (
        "estrategia",
        "Jogos de estratégia",
        "Decisões que pesam mais que a velocidade do dedo: onde plantar cada torre, quando fundir, o que comprar na loja entre rodadas de xadrez. Jogos para pensar um passo à frente e ver o plano funcionar, ou desmoronar.",
    ),
    "Corrida": (
        "corrida",
        "Jogos de corrida",
        "Velocidade crescente e desvio no reflexo: trocar de faixa, derrapar sem ir reto e inverter a gravidade entre chão e teto. Corridas infinitas em que a distância é o recorde e um erro encerra tudo.",
    ),
    "Idle": (
        "idle",
        "Jogos idle",
        "Jogos de clicar, melhorar e voltar depois para coletar: da barraquinha ao império gastronômico, da superfície ao fundo da mina. O progresso continua mesmo com o jogo fechado, e o prestígio recompensa quem recomeça mais forte.",
    ),
    "Ritmo": (
        "ritmo",
        "Jogos de ritmo",
        "Música e timing na mesma tela: as notas caem no tempo da melodia e o seu toque é parte da banda. Combo, precisão e aquela sensação boa de fechar uma música sem errar.",
    ),
    "Coleção": (
        "colecao",
        "Jogos de coleção",
        "Completar o álbum é o objetivo: espécies de peixe que só aparecem em certas condições e evoluções de um bichinho que mudam conforme o seu cuidado. Jogos calmos, de voltar todo dia um pouquinho.",
    ),
    "Reflexo": (
        "reflexo",
        "Jogos de reflexo",
        "Olho rápido e dedo mais rápido ainda: cortar frutas no ar, montar pedidos sob pressão, acertar alvos que somem e travar o chute no tempo certo. Partidas curtas em que um segundo de distração custa caro.",
    ),
}

# slug -> (dicas [3], faq [(pergunta, resposta), ...])
GUIAS = {
    "torre-infinita": (
        [
            "Mire no acerto perfeito em sequência: o combo devolve largura ao bloco, e torre larga é torre que dura.",
            "Quando o bloco já estiver estreito, jogue pelo centro e aceite perder um pedaço pequeno em vez de arriscar a borda.",
            "O bloco acelera com a altura; antecipe o toque um instante antes do alinhamento visual quando estiver alto.",
        ],
        [
            ("Como joga Torre Infinita?", "Um bloco desliza sobre a torre e você toca, clica ou aperta Espaço para soltá-lo. O pedaço que sobra para fora cai, e a partida termina quando não sobra bloco para empilhar."),
            ("O que o acerto perfeito faz?", "Acertar alinhado com o bloco de baixo rende combo e recupera largura, o que compensa os cortes anteriores e prolonga a subida."),
            ("Torre Infinita é grátis?", "Sim, é grátis e roda direto no navegador, no celular ou no computador, sem instalar nada."),
            ("Onde fica meu recorde?", "A maior altura alcançada fica salva no próprio navegador, então volta quando você abrir o jogo de novo no mesmo aparelho."),
        ],
    ),
    "merge-de-frutas": (
        [
            "Guarde as frutas grandes num canto e construa a evolução de um lado só, deixando o outro livre para manobrar.",
            "Não solte fruta igual longe da gêmea dela: a fusão rende mais quando a pilha está organizada por tamanho.",
            "Quando a linha de perigo aparecer, priorize fundir qualquer par para baixar a pilha, mesmo que não seja a fusão dos sonhos.",
        ],
        [
            ("Como joga Merge de Frutas?", "Arraste para mirar e solte para deixar a fruta cair na caixa. Duas frutas iguais se fundem na próxima da evolução, da cereja até a melancia."),
            ("Quando a partida acaba?", "Se as frutas passarem da linha de perigo por tempo demais, a caixa transborda e a partida termina."),
            ("Preciso instalar para jogar?", "Não. Merge de Frutas roda no navegador, grátis, sem baixar nem criar conta."),
            ("Qual é a maior fruta?", "A melancia é o topo da evolução. Formar uma é a grande meta de cada partida."),
        ],
    ),
    "blocos-de-encaixe": (
        [
            "Olhe as três peças da bandeja antes de colocar a primeira: a ordem de encaixe muda tudo.",
            "Evite criar buracos isolados de uma casa só; são eles que travam a grade no fim.",
            "Limpar linha e coluna ao mesmo tempo rende muito mais que limpar uma de cada vez, então prepare o cruzamento.",
        ],
        [
            ("Como joga Blocos de Encaixe?", "Arraste as peças da bandeja para a grade de 8 por 8. Completar uma linha ou coluna inteira limpa aquelas casas e rende pontos."),
            ("Dá para girar as peças?", "Não, as peças entram como vêm. O desafio é achar lugar para as três antes de a grade travar."),
            ("Blocos de Encaixe funciona no celular?", "Sim, foi feito para toque no celular e também funciona com mouse no computador, grátis no navegador."),
        ],
    ),
    "sobrevivente-de-ondas": (
        [
            "Não pare de andar: ficar cercado é o que mata, e as estrelas de papel ficam pelo caminho da fuga.",
            "Escolha upgrades pensando na build, não só no momento: cadência e projétil extra escalam muito bem juntos.",
            "Guarde vida para a Tesoura-Mestra a cada cinco páginas; derrotar a chefona devolve fôlego para continuar.",
        ],
        [
            ("Como joga Sobrevivente de Ondas?", "Arraste o dedo para mover com o joystick virtual. A Rá lança aviões de papel sozinha no inimigo mais próximo, e a cada nível você escolhe um de três upgrades."),
            ("O que acontece a cada cinco páginas?", "Aparece a Tesoura-Mestra, com barra de vida própria. Vencer a chefona rende recompensa e um respiro antes das páginas apertarem de novo."),
            ("É grátis e precisa instalar?", "É grátis, sem instalar e sem cadastro: abre no navegador e joga."),
            ("Meu recorde fica salvo?", "O melhor tempo e as eliminações da sua melhor partida ficam salvos no navegador."),
        ],
    ),
    "defesa-merge": (
        [
            "Funda torres iguais cedo: uma torre de nível alto segura mais que duas fracas ocupando bases.",
            "Gelo perto da entrada e canhão onde o caminho dobra aproveitam melhor o alcance de cada torre.",
            "Chamar a próxima onda antes da hora rende bônus de moedas; use quando o tabuleiro estiver folgado.",
        ],
        [
            ("Como joga Defesa Merge?", "Compre torres, escolha em qual base cada uma entra e arraste torres iguais uma sobre a outra para fundir em torres mais fortes. O objetivo é impedir que os inimigos cheguem ao castelo."),
            ("Posso escolher onde a torre nova entra?", "Sim. Ao comprar, você vê qual torre vem e escolhe a base livre, inclusive fundindo direto sobre uma torre igual."),
            ("Quantas vidas o castelo tem?", "O castelo aguenta dez pontos de dano. Cada inimigo que atravessa tira vida conforme a força dele."),
            ("Defesa Merge é grátis?", "Sim, grátis no navegador, no celular ou no computador, sem instalar."),
        ],
    ),
    "corredor-de-faixas": (
        [
            "Siga a linha de moedas: ela costuma marcar a faixa livre entre os obstáculos.",
            "Passar raspando num obstáculo rende bônus de combo, mas só arrisque quando a próxima faixa já estiver lida.",
            "Guarde o escudo para os trechos rápidos; ele salva a corrida de um erro que seria fatal.",
        ],
        [
            ("Como joga Corredor de Faixas?", "Deslize o dedo para os lados ou toque nas laterais da tela para trocar de faixa, desviando de cones, barreiras e caixas enquanto coleta moedas."),
            ("Um deslize muda quantas faixas?", "Um deslize muda uma faixa só, mesmo que seja um deslize longo. Para atravessar duas faixas, deslize duas vezes."),
            ("O que são ímã, escudo e turbo?", "São power-ups do caminho: o ímã puxa moedas, o escudo protege de uma batida e o turbo acelera rendendo mais distância."),
            ("Preciso baixar o jogo?", "Não, ele roda direto no navegador, grátis e sem cadastro."),
        ],
    ),
    "cliqueiro-idle": (
        [
            "No começo, toque muito e compre o primeiro gerador assim que der: renda automática muda o ritmo do jogo.",
            "Fique de olho nas metas de quantidade de cada gerador, que dobram a produção dele.",
            "Prestígio com estrelas parece perda, mas o bônus permanente acelera todas as partidas seguintes.",
        ],
        [
            ("Como joga Cliqueiro Idle?", "Toque na loja para vender pedidos e gaste as moedas em geradores que vendem sozinhos, da barraquinha ao império gastronômico."),
            ("O jogo rende com ele fechado?", "Sim. Os geradores continuam rendendo offline, e ao voltar você coleta o que acumulou."),
            ("O que é o prestígio?", "É reiniciar o negócio ganhando estrelas que aumentam a produção para sempre, trocando o progresso atual por velocidade nas próximas partidas."),
            ("Cliqueiro Idle é grátis?", "Sim, grátis no navegador, sem instalar e sem conta."),
        ],
    ),
    "ritmo-de-toque": (
        [
            "Ouça a melodia: cada nota que você ouve é uma nota para tocar, então o ouvido antecipa o dedo.",
            "Comece pela música mais lenta para pegar o tempo e só depois encare a tempestade.",
            "Errou uma nota? Volte para o ritmo na próxima em vez de tentar recuperar a perdida e perder duas.",
        ],
        [
            ("Como joga Ritmo de Toque?", "Notas caem em quatro faixas no tempo da música e você toca na faixa quando a nota chega na zona de acerto. No teclado, use D, F, J e K."),
            ("Quantas músicas tem?", "São três músicas sintetizadas pelo próprio jogo, com dificuldades e climas diferentes, da manhã calma à tempestade."),
            ("Preciso de fone de ouvido?", "Não é obrigatório, mas o som ajuda muito: a melodia que você ouve é exatamente o desenho das notas."),
            ("Ritmo de Toque é grátis?", "Sim, grátis direto no navegador, sem instalar nada."),
        ],
    ),
    "cobra-arena": (
        [
            "Coma orbes perto das bordas no começo, longe das cobras grandes, até ter tamanho para disputar o centro.",
            "Cortar o caminho de uma rival menor faz ela bater em você e virar orbes: é assim que se cresce rápido.",
            "Turbo gasta o próprio tamanho; use para fugir ou fechar um corte, não para passear.",
        ],
        [
            ("Como joga Cobra Arena?", "Arraste para guiar a cobra com o joystick virtual, coma orbes para crescer e segure o turbo para acelerar gastando tamanho."),
            ("Como uma cobra morre?", "Batendo a cabeça no corpo de outra cobra ou na borda da arena. Quem morre vira orbes para as outras comerem."),
            ("Quantas rivais tem na arena?", "São catorze rivais controladas pelo jogo, disputando os mesmos orbes que você."),
            ("É grátis e funciona no celular?", "Sim, grátis no navegador do celular ou do computador, sem instalar."),
        ],
    ),
    "pesca-de-colecao": (
        [
            "Espere a fisgada de verdade: tocar cedo demais espanta o peixe e perde a isca da vez.",
            "Na barra de fisgada, mire o centro da zona verde para o bônus, mas garanta o acerto nas espécies raras.",
            "Volte em horários e climas diferentes: tem espécie que só aparece à noite e lendário que só vem na chuva.",
        ],
        [
            ("Como joga Pesca de Coleção?", "Toque para lançar a isca, espere o peixe fisgar e pare o marcador na zona verde da barra para capturar. Cada espécie entra no álbum com peso e recorde."),
            ("Quantas espécies tem para colecionar?", "São dezesseis espécies em cinco raridades, algumas restritas a noite, entardecer ou chuva."),
            ("Para que servem as moedas?", "Os peixes são vendidos na hora e as moedas melhoram a vara e a isca, facilitando capturar espécies raras."),
            ("Preciso instalar para pescar?", "Não, roda grátis no navegador, sem baixar nem criar conta."),
        ],
    ),
    "deriva-de-um-botao": (
        [
            "Pense um trecho à frente: como não existe ir reto, cada curva pede segurar ou soltar no tempo certo.",
            "Soltar cedo demais numa curva fechada joga o carro para fora; segure um instante a mais e confie na derrapagem.",
            "Estrelas ficam no arco arriscado; pegue quando a pista estiver larga e ignore quando ela estreitar.",
        ],
        [
            ("Como joga Deriva de Um Botão?", "Segurar o dedo vira para a direita e soltar vira para a esquerda. Não existe ir em linha reta: o carro está sempre virando para algum lado."),
            ("Funciona com teclado?", "Sim, dá para jogar com mouse e com a tecla Espaço, além do toque no celular."),
            ("Quando a partida acaba?", "Ao bater num cone ou ficar fora da pista tempo demais. Sair um pouco tem uma graça curta para voltar."),
            ("Deriva de Um Botão é grátis?", "Sim, grátis no navegador, sem instalar."),
        ],
    ),
    "xeque-na-nuvem": (
        [
            "Guarde moedas quando puder: os juros da loja entre rodadas pagam o truque que muda a partida.",
            "Peça de reserva entra na última fileira quando abre espaço; perder uma peça nem sempre é o fim da rodada.",
            "Leia as casas especiais antes de mover: casa de armadilha destrói quem pisa, inclusive a sua peça.",
        ],
        [
            ("Como joga Gambito de Bolso?", "É xadrez em tabuleiros que crescem de 4 por 4 até 8 por 8. Capture todas as peças inimigas para vencer a rodada e compre peças, truques e casas especiais na loja entre rodadas."),
            ("Preciso saber xadrez para jogar?", "Ajuda, mas o tabuleiro pequeno e os movimentos mostrados ao tocar na peça deixam o jogo acessível para quem só conhece o básico."),
            ("O que é o rei tempestade?", "É o chefão que aparece a cada cinco rodadas, com escudo que absorve uma captura. Vencer ele é o grande teste da partida."),
            ("Gambito de Bolso é grátis?", "Sim, grátis no navegador, sem instalar e sem cadastro."),
        ],
    ),
    "corte-relampago": (
        [
            "Corte em arcos longos atravessando várias frutas: o combo de sequência paga bônus por fruta.",
            "Fruta dourada vale muito mais; quando ela aparecer, priorize o corte mesmo quebrando o ritmo.",
            "Bomba com pavio aceso é para deixar cair. Cortar bomba e deixar fruta cair custam vida do mesmo jeito.",
        ],
        [
            ("Como joga Corte Relâmpago?", "Deslize o dedo ou o mouse sobre as frutas lançadas para cortá-las no ar. Cortar várias em sequência fecha combo com bônus."),
            ("Quantas vidas eu tenho?", "Três. Cortar uma bomba tira uma vida, e deixar uma fruta cair sem corte também."),
            ("O que a fruta dourada faz?", "Ela vale muitos pontos a mais que uma fruta comum, então vale o desvio do corte para pegá-la."),
            ("Preciso instalar?", "Não, é grátis e roda direto no navegador do celular ou do computador."),
        ],
    ),
    "escavacao-idle": (
        [
            "Melhore a picareta e a equipe em equilíbrio: toque forte abre caminho, equipe rende enquanto você não está.",
            "Sorte na loja aumenta a chance de minério raro, que é onde o dinheiro de verdade aparece.",
            "Dinamite resolve a fileira inteira; guarde para as camadas duras em que cada bloco demora.",
        ],
        [
            ("Como joga Escavação Idle?", "Toque nos blocos da fileira da frente para quebrar e descer metro a metro, vendendo minérios e melhorando picareta, equipe e sorte na loja da mina."),
            ("A equipe cava com o jogo fechado?", "Sim, a equipe rende offline e você coleta o resultado ao voltar."),
            ("O que é abrir uma mina nova?", "É o prestígio do jogo: recomeçar a escavação ganhando cristais permanentes que aumentam dano e valor para sempre."),
            ("Escavação Idle é grátis?", "Sim, grátis no navegador, sem instalar."),
        ],
    ),
    "bichinho-evolutivo": (
        [
            "Atenda o pedido da barrinha mais baixa primeiro: bichinho bem cuidado rende experiência mais rápido.",
            "O minijogo de bolhas é a melhor fonte de humor; bolha dourada vale por três.",
            "A forma final depende do cuidado dominante, então varie ou especialize de propósito para colecionar o álbum.",
        ],
        [
            ("Como joga Bichinho Evolutivo?", "Cuide da nuvenzinha com os botões de alimentar, brincar, limpar e dormir, conforme as barrinhas pedirem. Toque nela para fazer carinho."),
            ("Como ela evolui?", "Cada cuidado rende experiência e avança cinco estágios de evolução. A forma final muda conforme o tipo de cuidado que você mais fez."),
            ("O que acontece se eu ficar dias sem abrir?", "Ela sente sua falta e as barrinhas caem um pouco, mas com limite: nunca fica abandonada de verdade."),
            ("É grátis?", "Sim, grátis no navegador, sem instalar e sem conta."),
        ],
    ),
    "memoria-em-sequencia": (
        [
            "Repita a sequência em voz alta ou mentalmente nomeando as nuvens: nomear fixa melhor que só olhar.",
            "Cada nuvem tem cor, ícone e nota próprios; use os três sinais, principalmente quando a sequência acelerar.",
            "Guarde a segunda chance para as rodadas longas: errar cedo custa menos que errar no fim.",
        ],
        [
            ("Como joga Memória em Sequência?", "Quatro nuvens acendem numa sequência com som, e você repete tocando na mesma ordem. A sequência cresce a cada rodada e acelera com o tempo."),
            ("O que é a rodada relâmpago?", "A cada cinco rodadas a sequência toca mais rápido e vale bônus. É o teste de memória sob pressão."),
            ("Errei uma vez, acabou?", "Você tem uma segunda chance por partida: a sequência repete e você tenta de novo. O segundo erro encerra."),
            ("Funciona no teclado?", "Sim, use as teclas Q, W, A e S, ou toque direto nas nuvens no celular."),
        ],
    ),
    "penalti-de-timing": (
        [
            "Varie o canto: o goleiro lê o chute cada vez melhor, e repetir o mesmo lugar vira defesa anunciada.",
            "Canto alto vale mais, mas perto demais da trave é madeira. Mire um palmo para dentro do ângulo.",
            "Toque para pular a espera entre chutes e manter o ritmo da série.",
        ],
        [
            ("Como joga Pênalti de Timing?", "A mira varre o gol na horizontal e depois na vertical: toque uma vez para travar o canto e outra para travar a altura e chutar."),
            ("Por que o goleiro defende mais com o tempo?", "Ele lê o chute com probabilidade crescente a cada rodada. Variar canto e altura é a forma de continuar marcando."),
            ("O que vale mais pontos?", "Gol no ângulo é o chute mais valioso, seguido do canto. Gol comum vale menos, e sequência de gols rende bônus."),
            ("Pênalti de Timing é grátis?", "Sim, grátis no navegador, sem instalar."),
        ],
    ),
    "estacionamento-puzzle": (
        [
            "Pense de trás para frente: veja o que bloqueia a saída do carro laranja e desfaça a fila a partir dali.",
            "Caminhão de três casas é a peça que mais trava; mova ele cedo, enquanto ainda há espaço.",
            "Use desfazer sem culpa para testar ideias, e a dica só quando travar de verdade, para não estragar as estrelas.",
        ],
        [
            ("Como joga Estacionamento Puzzle?", "Arraste os carros e caminhões no sentido de cada um para abrir caminho e tirar o carro laranja pela saída indicada."),
            ("Quantas fases tem?", "São sessenta fases progressivas, todas validadas como solucionáveis, com estrelas pela economia de movimentos."),
            ("Travei numa fase, e agora?", "Desfazer é ilimitado e a dica mostra o próximo movimento da solução. Reiniciar a fase também é sempre uma opção."),
            ("É grátis e funciona no celular?", "Sim, grátis no navegador do celular ou do computador, sem instalar."),
        ],
    ),
    "cozinha-em-correria": (
        [
            "Atenda primeiro quem tem a paciência mais curta, mesmo que o pedido seja maior.",
            "O próximo ingrediente fica destacado no pedido e no botão; seguir o destaque evita o erro que quebra o combo.",
            "Entregar rápido rende gorjeta e mantém o combo; vale mais que caprichar num pedido só.",
        ],
        [
            ("Como joga Cozinha em Correria?", "Toque num cliente para selecionar o pedido e toque nos ingredientes na ordem mostrada para montar o sanduíche antes de a paciência acabar."),
            ("O que acontece se eu errar o ingrediente?", "O combo zera e o cliente perde um pouco de paciência. O pedido continua do ponto em que estava."),
            ("Cliente sem paciência faz o quê?", "Ele vai embora e você perde um dos três corações. Perder os três encerra a partida."),
            ("Cozinha em Correria é grátis?", "Sim, grátis no navegador, sem instalar e sem cadastro."),
        ],
    ),
    "salto-de-gravidade": (
        [
            "Vire antes do obstáculo, não em cima dele: o voo entre chão e teto leva um instante.",
            "Nos pares desencontrados, virar de novo no meio do voo é a saída; treine o toque duplo.",
            "Estrelas ficam no lado oposto ao obstáculo; pegue quando houver folga e ignore quando o trecho apertar.",
        ],
        [
            ("Como joga Salto de Gravidade?", "Toque em qualquer lugar para inverter a gravidade e passar a correr no teto, desviando de espinhos e blocos dos dois lados."),
            ("Posso virar no meio do voo?", "Pode. Tocar de novo durante a queda inverte a gravidade outra vez, o que salva nos obstáculos desencontrados."),
            ("Quando a partida acaba?", "Ao bater num espinho ou bloco. A velocidade sobe com a distância, então o reflexo precisa acompanhar."),
            ("É grátis?", "Sim, grátis direto no navegador, sem instalar."),
        ],
    ),
    "mira-e-reflexo": (
        [
            "Mire no centro do alvo: acerto central e acerto rápido rendem bônus que o toque na borda não rende.",
            "Nuvem de tempestade é para deixar expirar. Tocar nela custa coração; ignorar mantém o combo.",
            "Alvo dourado some rápido e vale mais; se ele aparecer perto do seu dedo, ele é a prioridade.",
        ],
        [
            ("Como joga Mira e Reflexo?", "Alvos surgem com um anel de tempo fechando e você toca neles antes de sumirem. Deixar um alvo comum escapar custa um coração."),
            ("O que é a nuvem de tempestade?", "É a armadilha do jogo: tocar nela custa um coração. O certo é deixar ela expirar sozinha."),
            ("Como o combo funciona?", "Acertos seguidos somam bônus por toque, com extra para acerto no centro e acerto rápido. Tocar no vazio zera o combo."),
            ("Mira e Reflexo é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar."),
        ],
    ),
    "cordas-da-sucata": (
        [
            "Segure para ganhar altura no balanço antes de soltar: lançamento sem altura é queda anunciada.",
            "Solte na subida do arco, não no topo; é o ângulo da soltura que decide a distância do voo.",
            "Parafusos e engrenagens marcam o arco bom; seguir a linha deles costuma entregar você no próximo gancho.",
        ],
        [
            ("Como joga Cordas da Sucata?", "Segure para a Torra prender na corrente mais próxima e balançar ganhando altura; solte na hora certa para voar até a próxima corrente."),
            ("Quem é a Torra?", "É a torradeira rápida da Oficina de Sucata, um dos lore kits do estúdio: eletrodomésticos vivos num ferro-velho. Ela quer atravessar o ferro-velho balançando em correntes."),
            ("Quando a partida acaba?", "Ao cair nas pilhas de sucata. A distância e os coletáveis do caminho viram sua pontuação e recorde."),
            ("Cordas da Sucata é grátis?", "Sim, grátis no navegador, sem instalar e sem cadastro."),
        ],
    ),
    "trem-de-um-desvio": (
        [
            "Leia o letreiro do vagão antes da bifurcação: a placa no topo diz a estação e a cor do ramo que precisa ficar aceso.",
            "Vire o desvio cedo e confira a seta da alavanca; toque de última hora é onde nasce o erro por distração.",
            "A velocidade sobe a cada entrega, então crie o ritual: letreiro, ramo aceso, alavanca. Nessa ordem, sempre.",
        ],
        [
            ("Como joga Trem de Um Desvio?", "O trenzinho avança sozinho e um toque em qualquer lugar alterna o desvio da próxima bifurcação. Deixe aceso o ramo da estação do vagão: Ipê Amarelo, Rio Seco ou Trilha do Pequi."),
            ("Quem viaja no vagão?", "Os Guardiões do Cerrado, um de cada vez: o Guará, lobo-guará, vai para o Ipê Amarelo; o Tamá, tamanduá, para o Rio Seco; e a Ara, arara-canindé, para a Trilha do Pequi."),
            ("Quando a partida acaba?", "No primeiro desvio errado: o vagão chega à estação errada e a sequência de entregas termina. Dá para tentar de novo em menos de dois segundos."),
            ("Trem de Um Desvio é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "ponte-de-papel": (
        [
            "Desenhe um arco, como ponte de verdade: quanto maior o vão, mais o arco precisa subir para aguentar o carrinho sem rachar.",
            "Arco alto demais vira ladeira e o carrinho volta de ré. O ponto certo é arco firme e baixo, sem barriga para baixo.",
            "Para ganhar três estrelas, economize papel: traço direto e limpo, sem volta nem enfeite, gasta bem menos que rabisco.",
            "Nas ruas de vento, reforce o arco e evite pontas finas no meio do vão, que é onde a ponte racha primeiro.",
        ],
        [
            ("Como joga Ponte de Papel?", "Desenhe com o dedo do anel da barraca da esquerda até a barraca da direita, com papel limitado. Ao soltar, o carrinho de feira atravessa e testa a ponte: se o traço aguentar, ele entrega as laranjas para a Dona Marta."),
            ("Por que minha ponte rachou?", "Ponte reta ou com barriga para baixo não aguenta vão grande. Desenhe um arco subindo no meio, como ponte de verdade, e ela distribui o peso do carrinho."),
            ("Quantas ruas tem o jogo?", "São 12 ruas da feira, com vãos cada vez maiores, barracas em alturas diferentes e vento nas ruas mais avançadas. Cada rua dá até três estrelas por economia de papel."),
            ("Ponte de Papel é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "farol-no-breu": (
        [
            "Não persiga o barco: mire o feixe na pedra que ele vai encontrar. É perto da pedra que a luz precisa estar.",
            "O anel coral com exclamação é o barco no escuro chegando numa pedra. Ele é sempre a prioridade do feixe.",
            "Na correnteza, o barco anda de lado mesmo no escuro. Ilumine um pouco antes para ele corrigir a rota com folga.",
            "Na neblina o feixe encurta: barco longe do farol pode estar no breu mesmo com a luz apontada para ele. Espere ele descer.",
        ],
        [
            ("Como joga Farol no Breu?", "Arraste o dedo para girar o feixe do farol do Lume. Barco iluminado enxerga as pedras e desvia; no escuro, ele segue reto. Guie todos os barcos da baía até o cais sem nenhum encalhar."),
            ("Quem é o Lume?", "O peixe-lanterna faroleiro do Porto Submerso, o kit de lore sorteado para o jogo. A Teca, tartaruga carteirinha, espera os barcos no cais, e o Caco, caranguejo ferreiro, viaja num dos barquinhos."),
            ("Quantas baías tem o jogo?", "São 8 baías por profundidade, de 10 a 75 metros, com mais barcos, mais pedras, correnteza lateral e neblina que encurta o feixe. Salvar todos numa baía abre a próxima."),
            ("Farol no Breu é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "rota-do-carteiro": (
        [
            "A linha reta entre duas casas quase sempre tem um guarda no meio. Contorne com curva curta: desvio largo come a tinta do resto da rua.",
            "A ordem das casas é sua. Às vezes entregar a casa do fundo primeiro deixa a volta muito mais barata que ir na ordem da rua.",
            "A estrela de papel fica fora da rota segura de propósito. Pegar ela pode custar o selo de economia: escolha qual selo você quer.",
            "Falhou? A rota anterior fica de fantasma tracejado. Corrija só o trecho que deu errado em vez de redesenhar tudo.",
        ],
        [
            ("Como joga Rota do Carteiro?", "Desenhe a rota com um traço só, começando na Rá no correio de papel e passando por todas as casas marcadas, sem levantar o dedo. Ao soltar, a bicicleta executa o desenho. Cruzar a tesoura, a gota de tinta ou a formiga encerra a entrega, e a tinta do traço é limitada."),
            ("Quem é a Rá?", "A raposa de papel kraft carteirinha da Floresta de Papel, o kit de lore sorteado para o jogo. Ela entrega cartas para o Sapo, a Garça, o Tatu, a Coruja e os outros moradores das casas de origami."),
            ("Quantas ruas tem o jogo?", "São 8 ruas, do Rio de Papel à Última Dobra, com 3 a 7 casas por rua, mais obstáculos e tinta relativamente mais curta a cada rua. Cada rua rende até 3 selos: entrega, economia de tinta e estrela de papel."),
            ("Rota do Carteiro é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "forno-de-ceramica": (
        [
            "O forno tem inércia: solte o fole antes de a agulha chegar no topo da faixa, porque a temperatura continua subindo um pouco depois.",
            "A faixa verde passeia. Olhe para onde ela está indo, não só onde ela está: antecipar o passeio vale mais que corrigir no susto.",
            "Evento tem aviso: quando aparecer o vento ou a lenha seca, já deixe a temperatura do lado contrário para compensar.",
            "Tirar do forno cedo garante a peça com esmalte simples. Se a rachadura já está alta, garantir 2 estrelas é melhor que perder a peça pelo esmalte raro.",
        ],
        [
            ("Como joga Forno de Cerâmica?", "Segure o dedo para soprar o fole e esquentar o forno; solte para esfriar. A peça só ganha forma com a temperatura dentro da faixa verde do termômetro. Fora da faixa, a rachadura avança: quente demais racha, frio demais desmancha."),
            ("O que é tirar do forno antes?", "A partir de 62% da forma, aparece o botão de tirar a peça do forno com esmalte simples, valendo até 2 estrelas. Continuar até o fim rende o esmalte raro e até 3 estrelas, mas arrisca rachar a peça inteira."),
            ("Quantas peças tem o jogo?", "São 8 peças para encher a prateleira da barraca, da caneca do Seu Zé ao vaso da promoção. Cada uma muda a inércia do forno, estreita a faixa e traz eventos novos: vento da feira, lenha seca e pombo na chaminé."),
            ("Forno de Cerâmica é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "elevador-lotado": (
        [
            "Quem vai na direção da cabine entra primeiro. Se o próximo da fila vai ao contrário, feche a porta antes que ele entre e lote a cabine.",
            "Parar em todo andar parece prestativo, mas cada parada custa tempo de porta e enche a cabine. Às vezes pular um andar paciente salva quem está no limite em outro.",
            "Fechar a porta na cara de quem ia na mesma direção irrita e corta a paciência dele. Se abriu para a fila, deixe a fila entrar: quem vem atrás entra mais rápido.",
            "A Teca ocupa dois lugares, mas espera o dobro. O Caco tem pressa e vale mais: quando ele aparecer no balão, priorize a entrega dele.",
            "Cabine lotada aperta todo mundo e a paciência cai rápido lá dentro. Guardar um lugar livre vale mais que encher a cabine de gente paciente.",
        ],
        [
            ("Como joga Elevador Lotado?", "A cabine de concha sobe e desce sozinha pelo prédio de coral. Toque quando ela passar no andar de quem espera para abrir a porta, e toque de novo para fechar e seguir. O balão de cada passageiro mostra o andar de destino e a seta da direção. Entregue a meta do turno sem deixar a reputação do prédio zerar."),
            ("Por que a cabine lota?", "Quem vai na direção da cabine entra primeiro, mas se a porta ficar aberta, quem vai ao contrário entra também e ocupa lugar por uma viagem longa. Cabine cheia faz a paciência de quem está dentro cair rápido. Fechar a porta na hora certa é metade do jogo."),
            ("Quem são a Teca e o Caco?", "São os trabalhadores do Porto Submerso, o kit de lore sorteado para o jogo. A Teca, tartaruga carteirinha, ocupa dois lugares da cabine mas espera paciente. O Caco, caranguejo ferreiro entregador, tem pouca paciência e vale mais pontos. O ascensorista é o Lume, o peixe-lanterna."),
            ("Quantos prédios tem o jogo?", "São 8 prédios do porto, do Cais das Conchas, com 5 andares, à Cobertura da Pérola, com 9. Cada turno tem meta de entregas, chegada de passageiros mais rápida e até 3 estrelas pela reputação que sobrar no fim."),
            ("Elevador Lotado é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "labirinto-que-gira": (
        [
            "Incline pouco perto dos bueiros e muito nos corredores retos. O erro clássico é chegar rápido demais na curva e escapar da saída por um palmo.",
            "Soltar o dedo nivela o tabuleiro e freia a laranja. Use isso como freio antes de corredor estreito, em vez de inclinar para o lado contrário.",
            "As moedas de feira ficam fora do caminho seguro de propósito: pegar todas vale a terceira estrela, mas cada desvio cobra tempo e risco de bueiro.",
            "Encostar nos caixotes para frear é válido e às vezes necessário. Bater de leve numa parede reta mata a velocidade sem te jogar no buraco.",
            "Se o tempo está curto, ignore a moeda e vá direto ao caixote. Uma estrela garantida vale mais que três estrelas no bueiro.",
        ],
        [
            ("Como joga Labirinto que Gira?", "Deslize o dedo para inclinar o tabuleiro de caixotes da feira: a laranja rola para onde a gravidade apontar, e soltar o dedo nivela e freia. Leve a laranja ao caixote verde da Dona Marta sem cair nos bueiros pretos e antes de o tempo acabar. São 8 labirintos, com até 3 estrelas cada: chegar, chegar com tempo de sobra e pegar todas as moedas de feira."),
            ("Por que a laranja escapa do caixote no fim?", "Porque ela chega com velocidade demais. Perto da saída, incline pouco e solte o dedo para nivelar: a laranja perde força e cai no caixote em vez de passar direto para o bueiro do lado."),
            ("Vale a pena pegar as moedas?", "Vale a terceira estrela de cada labirinto, mas elas ficam fora do caminho seguro, perto de bueiro ou em beco. Com o relógio apertado, a moeda é a primeira coisa a abandonar."),
            ("Quantos labirintos tem o jogo?", "São 8 labirintos da feira, do Beco do Pastel, com tempo de sobra, à Última Laranja, com mais bueiros e relógio curto. O recorde de tempo de cada um fica salvo."),
            ("Labirinto que Gira é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "abelha-da-manha": (
        [
            "Bolsa cheia não é vitória: ela pesa, deixa a Jata lenta e consome fôlego. Voltar com a bolsa pela metade e respirar na colmeia rende mais que uma viagem heroica.",
            "A flor rara vale 16 de néctar, mas fica longe e quase sempre tem vespa por perto. Espere a patrulha afastar antes de pairar sobre ela.",
            "Os pontinhos dourados sobre a flor mostram o valor dela. Flor de 2 perto da colmeia só vale no fim do dia, para fechar a meta.",
            "Depositar recupera fôlego. Se o medidor está baixo, volte mesmo com pouca carga: sem fôlego a Jata dorme onde estiver e perde o dia.",
            "Quando a Ara avisa que está escurecendo, largue a flor tentadora. A seta dourada aponta a colmeia quando ela sai da tela.",
        ],
        [
            ("Como joga Abelha da Manhã?", "Arraste o dedo em qualquer lugar da tela para voar com o joystick virtual (WASD ou setas no teclado). Paire sobre as flores do cerrado para coletar néctar e volte à colmeia no tronco do ipê para depositar e recuperar o fôlego. Bata a meta de néctar do jardim antes de escurecer. São 8 jardins, com até 3 estrelas cada: bater a meta, pegar uma flor rara e voltar sem ferroada e com luz de sobra."),
            ("O que acontece se a vespa me ferroar?", "A ferroada derruba mais da metade do néctar da bolsa, custa fôlego e joga a Jata para trás. Não mata, mas uma ferroada com a bolsa cheia pode custar o jardim inteiro. As vespas patrulham as flores mais ricas, então chegue quando a patrulha estiver longe."),
            ("Vale a pena ir até a flor rara?", "Vale 16 de néctar, o suficiente para fechar muita meta numa viagem só, e entra para o álbum de flores raras. Mas ela fica longe, demora para coletar e costuma ter vespa guardando. Com o dia no fim, a flor rara é a tentação que faz a Jata dormir fora de casa."),
            ("Quem são a Jata, o Guará e a Ara?", "São os Guardiões do Cerrado, o kit de lore sorteado para o jogo. A Jata é a abelha jataí protagonista, o Guará é o lobo-guará que guarda a colmeia no pé do ipê, e a Ara é a arara azul e amarela que avisa quando a luz ou o fôlego estão acabando."),
            ("Abelha da Manhã é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "sino-da-vila": (
        [
            "Empurre no fundo do balanço, quando o sino passa mais rápido. Toque fora de ritmo não só não ajuda: ele amortece o sino e rouba a força que você já tinha.",
            "Para frear, toque no extremo do arco, quando o sino quase para. Segurar a corda é o jeito de sair de uma badalada forte para uma leve sem esperar o balanço morrer sozinho.",
            "Olhe a etiqueta do próximo aparelho antes de empurrar. Se vem um LEVE depois de um FORTE, comece a frear uma badalada antes, não na hora.",
            "O medidor FORÇA à direita mostra onde você está: verde é badalada leve, vermelho é forte, e o topo enrolado é a corda enrolando. Mirar no meio da faixa é mais seguro que mirar na borda.",
            "Assustar um aparelho leve faz um vizinho voltar a dormir. Um susto custa mais tempo que duas badaladas fracas, então na dúvida, freia.",
        ],
        [
            ("Como joga Sino da Vila?", "O sino de sucata balança como pêndulo na torre do ferro-velho. Toque no fundo do balanço para empurrar a favor do movimento e ganhar força; toque no extremo para segurar a corda e frear. Cada badalada no extremo do arco acorda o próximo eletrodoméstico, se a intensidade for a que ele pede: etiqueta LEVE quer badalada suave, etiqueta FORTE quer badalada forte. Acorde todos os aparelhos do setor antes de o tempo acabar. São 6 setores, com vento e gato na corda nos últimos."),
            ("O que acontece se a badalada for forte demais?", "Se o próximo aparelho é leve, ele se assusta: o combo zera e um aparelho já acordado volta a dormir. Se você empurrar além da conta, a corda enrola e o sino perde quase todo o balanço. Força demais é tão ruim quanto força de menos."),
            ("Como eu diminuo a força do sino?", "Toque no extremo do balanço, quando o sino quase para no alto do arco: a Torra segura a corda e freia. É o movimento essencial para passar de um aparelho forte para um leve sem perder tempo esperando o sino acalmar sozinho."),
            ("Quem são a Torra e o gato?", "São da Oficina de Sucata, o kit de lore sorteado para o jogo: eletrodomésticos velhos que ganharam vida no ferro-velho. A Torra é a torradeira rápida que segura a corda do sino, o Gelão é a geladeira pesada que só acorda com badalada forte, e o gato do ferro-velho dorme em cima da corda nos setores finais, amortecendo o balanço."),
            ("Sino da Vila é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "chuva-na-horta": (
        [
            "Viaje com a chuva desligada: solte o dedo para se deslocar entre colunas e só segure quando estiver sobre o canteiro que precisa. Chover no caminho encharca quem não pediu.",
            "Saia antes de encher: a umidade continua subindo um pouco depois que você sai, e a água escorre para o canteiro de baixo. Mire no meio da faixa verde, não no topo.",
            "A alface e o morango são os delicados: faixa estreita e pouca paciência. Regue os sedentos, milho e abóbora, com passadas mais longas e os delicados com toques curtos.",
            "Quando o aviso de murcha aparecer, aquele canteiro vira prioridade absoluta, mas um toque curto resolve: despejar água em cima de planta encharcada acelera a murcha em vez de salvar.",
            "Nas hortas com vento, antecipe a deriva: posicione a nuvem um pouco contra o vento do alvo, porque ela continua andando enquanto chove.",
        ],
        [
            ("Como joga Chuva na Horta?", "Segure e arraste para mover a nuvem de chuva sobre os 6 canteiros da Dona Marta; solte para parar a chuva. Cada planta só cresce com a umidade dentro da faixa verde do medidor da plaquinha. Colha os 6 canteiros antes de o tempo acabar, nas 7 hortas da feira, com vento e evaporação crescentes."),
            ("O que acontece se eu encharcar um canteiro?", "Planta encharcada murcha igual a planta seca. O canteiro avisa antes e dá um tempo de perdão para a umidade voltar à faixa. Até 2 murchas são toleradas por horta; na terceira, a partida acaba."),
            ("Por que o canteiro de baixo molha junto?", "Os canteiros são caixotes empilhados em 3 colunas e a água escorre de cima para baixo. Regar a fileira de cima molha também a de baixo, então o planejamento é por coluna, não por canteiro isolado."),
            ("Quem é a Dona Marta?", "É a feirante do Reino da Feira, o kit de lore sorteado para o jogo, que cuida da horta atrás das barracas com o Seu Zé do caldo de cana ao lado. A nuvem de chuva é a ferramenta e a vilã ao mesmo tempo, sem carinha de mascote."),
            ("Chuva na Horta é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "catapulta-de-quintal": (
        [
            "A trajetória pontilhada mostra só o começo do voo, de propósito: use-a para fixar o ângulo e julgue a força pelo medidor em arco, não tentando adivinhar o ponto de queda inteiro.",
            "Força máxima quase nunca é a resposta: ela voa por cima do muro. As páginas pedem tiro médio bem colocado, mirando na base da pilha para a lata tombar e levar as vizinhas.",
            "Leia a bandeirinha no muro antes de mirar: vento contra pede um pouco mais de força, vento a favor pede menos, e as folhas voando confirmam a direção.",
            "Lata de tinta pesada só cai com impacto forte ou perdendo o apoio: derrube primeiro o que sustenta ela, ou reserve a bolinha mais forte para ela.",
            "Lata que caiu de pé no muro continua de pé e pede outro golpe: mire nela direto com tiro curto, em vez de repetir o tiro que derrubou a pilha.",
        ],
        [
            ("Como joga Catapulta de Quintal?", "Arraste para trás para mirar a catapulta de colher da Rá: o arrasto define ângulo e força, com trajetória pontilhada mostrando o começo do voo. Solte para lançar a bolinha de papel e derrubar todas as latinhas do muro com até 3 bolinhas por página, nas 10 páginas do quintal."),
            ("Como ganho 3 estrelas?", "Derrubando todas as latinhas com 1 bolinha só. Com 2 bolinhas são 2 estrelas, com 3 é 1 estrela. Mirar na base da pilha faz a lata tombar e levar as vizinhas em corrente."),
            ("O que o vento faz?", "Empurra a bolinha de papel no voo, a favor ou contra. A bandeirinha no muro, a seta no topo da tela e as folhas voando mostram direção e intensidade antes do tiro."),
            ("Quem é a Rá?", "É a raposa de papel kraft da Floresta de Papel, o kit de lore sorteado para o jogo, com o Sapo Dobrado assistindo e a Garça de Papel no galho. A tesoura enferrujada, vilã clássica do papel, vira obstáculo no caminho do tiro."),
            ("Catapulta de Quintal é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "constelacao-perdida": (
        [
            "Guarde o desenho como forma, não como lista: nomeie a figura na cabeça (anzol, seta, caranguejo) e memorize os cantos, que o meio se reconstrói sozinho.",
            "Siga o Lume na apresentação: ele nada pelo caminho certo, então o movimento dele entrega a ordem melhor que as pérolas paradas.",
            "Pérola falsa costuma morar perto do caminho de propósito. Se duas pérolas disputam o mesmo ponto do desenho, a certa é a que mantém o ângulo da figura.",
            "Espiar custa 3 segundos e uma estrela, mas errar apaga o traço inteiro. Com o traço quase pronto e dúvida num ponto só, espiar sai mais barato que recomeçar.",
            "Nas constelações grandes, divida a figura em duas metades e memorize a pérola do meio como ponto de conferência: se chegou nela, a primeira metade está certa.",
        ],
        [
            ("Como joga Constelação Perdida?", "A constelação de pérolas brilha por um instante e apaga. Memorize o desenho e ligue as pérolas certas arrastando o dedo de uma a outra, na mesma ordem, antes que a luz da superfície desça. São 12 constelações, de 4 a 10 pérolas, com pérolas falsas misturadas."),
            ("O que acontece se eu ligar a pérola errada?", "O traço inteiro apaga e você recomeça a ligação do zero, com o relógio da luz correndo. Por isso vale parar um segundo e conferir a forma antes de arrastar."),
            ("Para que serve espiar de novo?", "Mostra a constelação outra vez, mas consome 3 segundos do tempo de luz e baixa a avaliação da fase: 3 estrelas só sem errar e sem espiar. É a troca entre confiar na memória e garantir o desenho."),
            ("Quem são o Lume e a Teca?", "São do Porto Submerso, o kit de lore sorteado para o jogo: Lume é o peixe-lanterna que acende as pérolas para guiar quem volta ao porto, e a Teca, a tartaruga carteirinha, guarda cada constelação pronta no álbum de conchas."),
            ("Constelação Perdida é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "mare-de-conchas": (
        [
            "Leia a onda antes de descer: o ciclo tem ritmo fixo em cada praia, então conte o tempo da maré e já esteja com o dedo perto de onde a rara vai nascer.",
            "Espuma é o ponto doce: x2 com 1 respingo rende mais por risco que o x3 dentro da água, que custa 2. Guarde o x3 para fechar a meta.",
            "Concha rara some primeiro e nasce perto da água. Se for pegar, pegue ela antes das comuns da areia, que esperam.",
            "Com 4 respingos no balde, pare de arriscar naquela onda: um respingo a mais vira o balde e encerra a rodada inteira, não só o ciclo.",
            "Nas praias de onda dupla, a segunda onda chega logo atrás da primeira. Colete na recuada longa e saia da água antes do repique.",
        ],
        [
            ("Como joga Maré de Conchas?", "A maré recua e deixa conchas de origami na areia molhada. Toque para coletar antes que a próxima onda leve tudo: na areia vale o preço cheio, na espuma o dobro e dentro da água o triplo. São 8 praias e um álbum de 20 conchas."),
            ("O que acontece se o balde virar?", "Cada coleta na espuma ou na água respinga no baldinho. Com 5 respingos numa mesma onda o balde vira e a rodada acaba na hora, então o risco tem limite por ciclo."),
            ("Vale a pena coletar dentro da água?", "Vale x3, mas custa 2 respingos. Compensa para fechar a meta ou pegar a concha rara; para encher o balde de pontos com segurança, a espuma rende mais por respingo."),
            ("Por que a praia é de papel?", "É o kit Floresta de Papel, sorteado para o jogo: a onda é uma folha azul dobrada, as conchas são origami e a Rá, raposa de papel kraft, coleta com o baldinho ao lado do Sapo Dobrado e da Garça de Papel."),
            ("Maré de Conchas é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "cartas-da-feira": (
        [
            "Olhe a mão inteira antes de atender: a carta que ninguém pede agora é o problema, então prefira o freguês que destrava a mão, não só o da frente da fila.",
            "Paciência manda mais que combo: pedido perfeito rende bônus, mas freguês que desiste leva as frutas entregues e conta para fechar a banca.",
            "Freguês especial de pedido duplo paga dobrado. Se a mão cobre os dois pedidos, ele passa na frente de todo mundo.",
            "Carta errada custa 1,5s de paciência e quebra o combo. Confira o pedido na plaquinha antes de tocar, principalmente com frutas parecidas.",
            "Nas bancas finais, com 6 frutas, segure uma carta de cada tipo quando der: mão variada atende qualquer pedido sem esperar reposição.",
        ],
        [
            ("Como joga Cartas da Feira?", "Três fregueses esperam na banca, cada um pedindo frutas do cerrado. Toque num freguês e depois nas cartas da sua mão de 5 que completam o pedido dele, antes da paciência acabar. São 6 bancas, de 4 a 6 frutas."),
            ("Por que não posso descartar carta?", "Porque a graça do jogo é a ordem: carta que ninguém quer ocupa a mão e trava os próximos pedidos. A saída é atender quem pede aquela fruta, então escolher quem atender primeiro é a estratégia."),
            ("O que acontece se eu tocar na carta errada?", "Nada é entregue, o combo quebra e o freguês perde 1,5s de paciência. Pedido completado sem erro é perfeito e mantém o combo rendendo bônus em moedas."),
            ("Quem são os fregueses?", "Bichos do cerrado do kit Guardiões do Cerrado, sorteado para o jogo: Guará, Tamá, Ara, tatu, ema e capivara pedindo pequi, caju, mangaba, buriti, cajá e araticum na banca sob o ipê amarelo."),
            ("Cartas da Feira é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro. E sem aposta: a mão é sempre visível, é jogo de ordem, não de sorte paga."),
        ],
    ),
    "leilao-da-xepa": (
        [
            "Pista boa atrás de pista boa vale esperar: cheiro bom, brilho e pombo juntos indicam lote que revende muito acima do preço de abertura.",
            "Mosca no cheiro é sinal de lote podre. Deixe o rival arrematar e fique com a banca intacta para o próximo caixote.",
            "O pombo é a sua vantagem: Seu Zé lê cheiro e o fiscal lê brilho, mas nenhum dos dois lê pombo. Dois pombos pousados, arremate.",
            "Plaquinha levantada é aviso de 0,65s: se o lote é bom, toque na hora; se é duvidoso, deixe o rival pagar caro por ele.",
            "Sequência de lucros rende bônus, então lote comum barato e seguro às vezes vale mais que esperar o raro e quebrar a sequência.",
        ],
        [
            ("Como joga Leilão da Xepa?", "Caixotes vão a leilão um a um e o preço sobe sozinho. As pistas se revelam com o tempo (cheiro, brilho aos 0,9s, pombo aos 1,8s) e um toque arremata pelo preço atual. São 6 ruas, de 11 a 15 lotes, com meta de lucro por rua."),
            ("O que acontece se eu arrematar lote podre?", "Você paga o preço mais a taxa de descarte e a sequência de lucros quebra. Por isso arrematar no escuro, logo no começo, sai caro no conjunto da rua."),
            ("Como funcionam os rivais?", "Seu Zé paga mais por lote de cheiro bom e o fiscal se impressiona com brilho. Quando o preço bate na avaliação deles, levantam a plaquinha uns 0,65s antes de arrematar: é o seu aviso para decidir."),
            ("O que são os lotes raros?", "Itens como mel de jataí e queijo da serra premiado, que revendem alto e vão para o caderno da Marta. São 6 para colecionar nas ruas da feira."),
            ("Leilão da Xepa é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro. É leilão de mentirinha, sem dinheiro real e sem aposta."),
        ],
    ),
    "quebra-fogo-do-ipe": (
        [
            "Feche o anel inteiro ao redor do ipê: aceiro reto sem fechar só faz o fogo contornar a ponta e chegar pelo outro lado.",
            "Deixe respiro entre o aceiro e o tronco. Fogo queimando colado murcha a copa pelo calor, mesmo sem tocar o ipê.",
            "Olhe a seta da Ara: ela mostra o vento atual e pisca a próxima direção. Reforce o lado para onde o fogo vai ser empurrado.",
            "Fagulha que pula o aceiro pousa fumegando com um anel encolhendo: cerque com um anelzinho antes de ela acender de vez.",
            "Fôlego é recurso: traço longo demais de uma vez esgota o medidor. Desenhe o essencial, descanse o dedo e remende depois.",
        ],
        [
            ("Como joga Quebra-Fogo do Ipê?", "A queimada avança pelo capim seco empurrada pelo vento. Arraste o dedo para desenhar aceiros de terra limpa que o fogo não atravessa e proteja o ipê amarelo até a chuva chegar. São 6 trilhas, de 45 a 90 segundos."),
            ("Por que meu aceiro não segurou o fogo?", "Provavelmente ficou uma brecha ou ponta aberta: o fogo contorna ponta mal fechada. E se o anel ficou colado no tronco, o calor murcha a copa mesmo sem chama encostar."),
            ("O que são as fagulhas?", "A partir da segunda trilha, fagulhas pulam o aceiro e pousam fumegando do outro lado, com um anel encolhendo que mostra o tempo para cercar. Se acenderem, viram foco novo dentro da sua defesa."),
            ("Para que servem as mudas?", "Cada trilha tem de 3 a 6 mudas para salvar pelo caminho. Elas contam para as estrelas e as salvas viram um bosque no mapa de progresso."),
            ("Quebra-Fogo do Ipê é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "ima-do-ferro-velho": (
        [
            "Passe alto sobre a esteira para recolher só metal: ele voa de longe para o ímã, e o plástico só gruda se você encostar nele.",
            "Plástico só pegue isolado, longe de metal vizinho. Descer no meio da mistura atrai o metal junto e contamina o cacho.",
            "Cacho limpo de 3 ou mais peças rende bônus e sequência. Despejar de uma em uma desperdiça a recarga de 1,5 segundo do ímã.",
            "Cacho misturado não é desastre: solte fora das caçambas e ele cai de volta na esteira. Custa tempo, mas salva a caçamba limpa.",
            "Olhe o fim da esteira: peça escapando é erro garantido. Às vezes vale despejar um cacho menor para voltar a tempo de salvar a peça da ponta.",
        ],
        [
            ("Como joga Ímã do Ferro-Velho?", "Peças de metal e plástico vêm misturadas pela esteira. Arraste o ímã para recolher, solte sobre a caçamba certa para despejar. São 6 setores do galpão, rodadas de 1 minuto, com meta de pontos e estrelas por setor."),
            ("Por que o plástico grudou no meu ímã?", "Plástico não é atraído de longe, mas gruda se o ímã encostar nele. Para cacho só de metal, passe alto; para cacho só de plástico, desça apenas em peça isolada, sem metal por perto."),
            ("O que acontece se eu despejar na caçamba errada?", "Cada peça errada contamina a caçamba, tira pontos e conta erro, e a sequência de caçambas limpas quebra. Se perceber o cacho misturado antes, solte fora das caçambas para derrubar tudo de volta na esteira."),
            ("Qual o tamanho ideal do cacho?", "O teto é 9 peças, mas encher encostando em tudo contamina. Cacho limpo de 4 a 6 peças costuma render o bônus sem perder peça no fim da esteira nem ficar parado na recarga do ímã."),
            ("Ímã do Ferro-Velho é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "correntes-do-porto": (
        [
            "Leia a água antes de trocar de camada: bolhas, setinhas turquesa a favor e coral contra, e algas inclinadas mostram direção e força de cada corrente.",
            "Em cada trecho só 2 das 5 camadas empurram para a caixa de correio. Se a Teca está derivando para trás, troque de camada em vez de esperar a corrente mudar sozinha.",
            "Atravessar a camada do meio é de graça; o pedágio só sai se você ficar nela na frente do polvo. Passe rápido ou desvie por cima e por baixo dele.",
            "Rede abandonada custa uma pérola e empurra a Teca um trecho para trás, mas rasga no enrosco: o mesmo lugar não pune duas vezes.",
            "Quando o sino da boia tocar, a maré vai inverter as correntes por 6 segundos. Se posicione numa camada contra, que vira a favor, e aproveite o empurrão.",
        ],
        [
            ("Como joga Correntes do Porto?", "A Teca só se move levada pela correnteza. Deslize para cima ou para baixo para trocar de camada entre as 5 correntes do porto e chegue à caixa de correio antes de a maré fechar. São 8 travessias, de 10 a 72 metros, com estrelas e cartas raras para o álbum."),
            ("Por que a Teca anda para trás?", "Porque 2 das 5 camadas de cada trecho empurram de volta para o cais. Olhe as setinhas: turquesa é corrente a favor, coral é contra. Troque de camada até achar uma que empurre para a caixa de correio."),
            ("Como funciona o pedágio do polvo?", "O polvo cobrador espera na camada do meio. Só atravessar a camada não custa nada; ficar nela na frente dele custa uma das 3 pérolas da bolsa. Pagar três vezes, ou misturar com rede, esvazia a bolsa e a entrega volta para o cais."),
            ("O que acontece quando a maré inverte?", "Nas travessias mais fundas, o sino da boia avisa e as correntes invertem por 6 segundos: camada a favor vira contra e vice-versa. Se posicione antes para usar a inversão como empurrão."),
            ("Correntes do Porto é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "dobra-certa": (
        [
            "Siga o carimbo vermelho: ele marca a dobra da vez. Ler a sequência inteira antes de deslizar evita amassar o papel no meio do bicho.",
            "Um swipe é uma dobra. Deslize curto e firme na direção da seta, sem arrastar o dedo pela tela inteira.",
            "Dobra errada amassa o papel e rouba 2 segundos do vento. Quando o relógio apertar, vale mais ir um pouco mais devagar e não errar.",
            "Bicho pronto devolve 3 segundos. Fechar o bicho atual antes da rajada chegar costuma salvar a página.",
            "Da Página 5 em diante, vinco azul é espelhado: deslize ao contrário da seta. É a dobra que mais amassa papel de quem joga no automático.",
        ],
        [
            ("Como joga Dobra Certa?", "Cada bicho de origami mostra a sequência de dobras com setas nos vincos e um carimbo vermelho na dobra da vez. Deslize nas quatro direções, na ordem certa, e complete a quota de bichos da página antes de o relógio do vento acabar. São 8 páginas, com sequências de 4 a 13 dobras."),
            ("O que acontece se eu dobrar errado?", "O papel amassa, você perde 2 segundos do vento e fica travado por um instante, mas os acertos anteriores não se desfazem. Dá para continuar a sequência de onde parou."),
            ("O que é o vinco azul?", "Nas páginas finais aparecem vincos azuis espelhados: a seta mostra um lado, mas o deslize certo é o contrário. É o teste de leitura do jogo, para ninguém fechar a página só no reflexo."),
            ("Como ganho mais tempo?", "Cada bicho pronto voa para a prateleira e devolve 3 segundos. Rajadas de vento avisadas drenam o relógio mais rápido por alguns segundos, então fechar um bicho antes da rajada ajuda bastante."),
            ("Dobra Certa é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "carrinho-ladeira-abaixo": (
        [
            "Freie antes da curva, não dentro dela. A placa amarela de CURVA e os chevrons no asfalto avisam com antecedência: solte a velocidade na reta e entre na curva já devagar.",
            "Não segure o freio o tempo todo. Ele esquenta, perde a força por um tempo e o relógio da feira fecha antes da chegada de quem desce devagar demais.",
            "O meio da rua não é refúgio: caixotes e carrinhos nascem também no centro, em pares que fecham a passagem. Leia a rua inteira e escolha o lado cedo.",
            "Pombo levantando voo cruza a rua na sua frente. Mire onde ele vai estar quando você passar, não onde ele está agora.",
            "Raspão em alta velocidade derruba laranja igual a batida leve. Perto de obstáculo, tirar um pouco o pé vale mais que passar raspando bonito.",
        ],
        [
            ("Como joga Carrinho Ladeira Abaixo?", "A bicicleta cargueira desce a ladeira sozinha e ganha velocidade. Arraste para os lados para desviar de caixotes, pombos e carrinhos de feira, e segure o dedo parado para frear. Chegue ao fim da ladeira com as laranjas no caixote antes de o relógio da feira fechar. São 8 ladeiras, com curvas e obstáculos crescentes."),
            ("Por que não posso frear o tempo todo?", "Porque o freio esquenta: o medidor embaixo da tela enche, o freio perde a força por um tempo e, descendo devagar demais, o relógio da feira fecha antes da chegada. O jogo pede freio curto e na hora certa, antes da curva."),
            ("O que acontece se eu entrar rápido na curva?", "A cargueira balança e derruba laranja do caixote, que é ponto e estrela perdidos. Passando bem do limite de velocidade da curva, ela derrapa para a barraca e a descida acaba ali."),
            ("Como ganho as estrelas de cada ladeira?", "Chegar ao fim rende a primeira. Chegar com a meta de laranjas no caixote rende a segunda, e chegar com quase todas as laranjas e tempo de sobra rende a terceira."),
            ("Carrinho Ladeira Abaixo é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "bolha-de-resgate": (
        [
            "Borda coral é aviso, não decoração: ela mostra que a bolha atual não cabe no vão acima. Murche um pouco antes de encostar na viga, não depois.",
            "Vão apertado se atravessa no embalo: suba com vontade longe da viga, solte para murchar e deixe a peça atravessar o vão ainda subindo, já pequena.",
            "Bolha grande pega mais maré. Quando as setinhas apontarem para a parede, murchar reduz o empurrão lateral e o Lume recentra a peça devagar.",
            "Segurar sem parar estoura a bolha inflada em menos de dois segundos. O controle é de pulsinhos: infla, solta, infla, sempre perto do tamanho neutro da peça.",
            "Pérola em concha vale estrela, mas fica fora da linha segura. Pegue na descida controlada, murchando até ela, em vez de desviar inflando.",
        ],
        [
            ("Como joga Bolha de Resgate?", "Segure o dedo para inflar a bolha em volta da peça afundada e ela sobe; solte para murchar e descer. Leve a peça até a balsa do Caco sem estourar nas vigas do cais e nos ouriços, antes de a maré virar. São 8 poços, de 10 a 45 metros."),
            ("Por que a bolha estourou?", "Ou ela encostou grande demais numa viga ou ouriço, ou você segurou até inflar no limite. A borda coral avisa quando o tamanho atual não cabe no vão: murche antes de chegar nele."),
            ("Como atravesso vão apertado?", "Ganhe embalo subindo longe do vão, solte para a bolha murchar e atravesse ainda subindo, já pequena. Tentar passar inflando devagar dentro do vão apertado costuma estourar na viga."),
            ("O que a maré faz?", "Empurra a bolha para os lados, e quanto maior a bolha, mais forte o empurrão. As setinhas na água mostram a direção; murchar pega menos correnteza e o Lume recentra a peça aos poucos."),
            ("Bolha de Resgate é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "torra-nas-prateleiras": (
        [
            "A mira oscila sozinha e o aperto trava o rumo: aperte quando a mira apontar para a prateleira, não antes. Travar a mira errada e compensar na força quase nunca funciona.",
            "Prateleira perto pede toque curto. Segurar até o fim estoura sozinho na força máxima, que passa das prateleiras estreitas e bate nas paredes do galpão.",
            "Os pontinhos do arco aparecem enquanto a força carrega: use o fim do arco para julgar se o pulo alcança a prateleira ou passa dela, e solte um tiquinho antes do que parece certo.",
            "Nas prateleiras que balançam nas correntes, mire onde ela vai estar quando a Torra pousar, não onde ela está na hora de soltar. Esperar um balanço inteiro para ler o ritmo vale mais que pular no susto.",
            "As 3 prateleiras mais estreitas do setor rendem parafuso para a Vó Aspira e as torradas douradas ficam perto do arco de três pulos: desvio curto para coletar vale, desvio que muda o ritmo da subida costuma custar a queda.",
        ],
        [
            ("Como joga Torra nas Prateleiras?", "A mira da Torra oscila sozinha. Aperte para travar a mira e carregar a força, solte para a torrada estourar e ela pular de prateleira em prateleira até o topo do galpão. Cair no chão de zinco encerra a subida. São 8 setores, do Setor dos Pneus à Prateleira de Cima."),
            ("O que acontece se eu segurar até o fim?", "A Torra estoura sozinha na força máxima, que quase sempre passa do ponto: ela voa além das prateleiras estreitas e bate nas paredes. Força máxima só serve para vão bem longo, e mesmo assim soltando um pouco antes rende mais controle."),
            ("Como ganho parafuso e torrada dourada?", "Pousar numa das 3 prateleiras mais estreitas do setor rende um parafuso, que a Vó Aspira recolhe no chão. As torradas douradas flutuam perto do arco dos pulos: passar por elas no voo coleta, e pegar 2 num setor rende estrela."),
            ("Errei a prateleira por pouco. Acabou?", "Nem sempre: errando por pouco, a Torra agarra a borda da prateleira e se salva. Só o chão de zinco encerra a subida, então vale mirar com coragem nos vãos longos em vez de pular curto demais."),
            ("Torra nas Prateleiras é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "rio-de-papel": (
        [
            "A brecha nas fileiras de tinta anda de um lado para o outro: escolha onde passar olhando duas fileiras à frente, não só a que está chegando. Corrigir no último instante costuma manchar.",
            "Folha colorida quase sempre flutua fora da brecha, perto da margem. Com o casco limpo, ignore: o desvio para pegar folha sem precisar é o que mais desdobra barco.",
            "Com uma ou duas manchas o barco fica pesado e lento, então antecipe o arrastar. Remendar cedo, na primeira folha segura, vale mais que esperar a folha perfeita com duas manchas.",
            "No redemoinho, arraste para o lado contrário do puxão antes de entrar nele. Quem tenta sair depois de capturado gira junto e sai direto na fileira de tinta.",
            "Estrela de papel vale ponto e estrela de página, mas só desvie para ela quando não houver tinta perto. Três estrelas com o casco manchado rendem menos que chegar limpo e rápido.",
        ],
        [
            ("Como joga Rio de Papel?", "O barquinho da Garça de Papel desce o rio azul sozinho e acelera; você arrasta para os lados para conduzir. Desvie das gotas de tinta nanquim, remende o casco passando sobre folhas coloridas e chegue à foz. São 8 páginas, da Margem Kraft à Foz de Papel."),
            ("O que acontece quando a tinta encosta?", "Mancha o casco e deixa o barco mais pesado e lento. Na terceira mancha o barco desdobra e a descida acaba. Passar sobre uma folha colorida remenda uma mancha."),
            ("Para que serve a folha colorida?", "Remenda uma mancha do casco. Com o casco limpo, ela guarda pontos. Como costuma flutuar fora da brecha, perto da margem, só vale o desvio quando você está manchado ou o caminho está livre."),
            ("Como passo pelo redemoinho?", "Da Página 3 em diante os redemoinhos puxam o barco para o centro. Compense arrastando para o lado contrário já na entrada, sem lutar contra o giro no meio dele."),
            ("Rio de Papel é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "faro-do-tama": (
        [
            "Cor do cheiro manda: ondinhas douradas, grandes e rápidas são o pequi; ondinhas marrons e lentas são o cheiro terroso do cupinzeiro. Cavar no primeiro cheiro forte, sem olhar a cor, é cavar no cupinzeiro.",
            "Do Campo 2 em diante o vento desloca o pico do cheiro para sotavento. Ache o ponto dourado mais forte e cave um pouco contra o vento a partir dele, lendo o capim inclinado e a seta do HUD.",
            "A Ara circula uma região geral deslocada do pequi: use o voo dela para escolher o canto do campo, mas nunca cave embaixo dela. A pista é honesta, só é imprecisa de propósito.",
            "Conforme escurece, os vaga-lumes juntam na região do fruto. Se o tempo apertar, fareje onde eles estão juntando, mas confirme no cheiro dourado antes de cavar.",
            "Cavar errado custa 5 segundos, espanta os vaga-lumes e deixa o Tamá ocupado cavando. Vale varrer mais um pouco subindo o cheiro dourado do que chutar a cavada cedo.",
        ],
        [
            ("Como joga Faro do Tamá?", "Arraste para mover o focinho do Tamá pelo campo e toque rápido para cavar no ponto. As ondinhas douradas mostram o cheiro do pequi escondido e ficam maiores e mais rápidas perto dele. Ache o pequi antes de o sol se pôr. São 8 campos, da Trilha do Pequi ao Último Ipê."),
            ("Como diferencio pequi de cupinzeiro?", "Pela cor do cheiro: pequi cheira dourado, com ondinhas grandes e rápidas e medidor dourado; cupinzeiro cheira terroso, com ondinhas marrons e lentas, medidor marrom e o topo do monte aparecendo no capim. Os dois cheiram forte, só um vale a cavada."),
            ("O vento muda onde cavar?", "Muda. Do Campo 2 em diante o vento desloca o pico do cheiro para sotavento, então o ponto mais forte fica um pouco depois do pequi. Cave um pouco contra o vento a partir do pico, guiado pelo capim inclinado, pelas ondinhas derivando e pela seta do HUD."),
            ("Posso confiar na Ara e nos vaga-lumes?", "Como região, sim; como ponto exato, não. A Ara circula uma área geral deslocada do pequi e os vaga-lumes juntam na região do fruto conforme escurece. Os dois ajudam a escolher onde farejar, mas quem confirma a cavada é o cheiro dourado no focinho."),
            ("Faro do Tamá é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "relojoeiro-da-torre": (
        [
            "Leia a placa antes de tocar: ela mostra a velocidade atual em minutos por batida e quantos minutos faltam para a hora do bilhete. A velocidade certa é a que divide a distância, para os ponteiros pousarem exatamente na marca vermelha.",
            "Passar por cima da hora sem pousar não trava nada. Se a velocidade não divide o que falta, troque o conjunto de engrenagens em vez de esperar os ponteiros darem a volta torcendo pelo pouso.",
            "Toque conta em grupo: inverter uma engrenagem inverte todas as ligadas a ela pelas correias. Siga as correias com o olho e some os pesos com sinal, verde a favor e vermelho contra, antes de gastar o toque.",
            "Estrela boa é toque perto do par, que fica entre 2 e 4 toques. Ache o subconjunto que resolve de uma vez em vez de corrigir batida a batida, e deixe o sino andar enquanto você soma.",
            "Da Torre 3 em diante, a engrenagem com dente faltando não empurra na batida do pulo e o aviso diz quantas batidas faltam para ele. Conte o pulo na conta: ele muda a velocidade por uma batida, o que pode ser o ajuste que faltava.",
        ],
        [
            ("Como joga Relojoeiro da Torre?", "Toque numa engrenagem para inverter o sentido dela e de todas as ligadas a ela pelas correias. A soma dos pesos com sinal é a velocidade dos ponteiros em minutos por batida. Faça os ponteiros pousarem exatamente na hora do bilhete, a marca vermelha no mostrador, antes de o sino acabar as batidas. São 8 torres, da Torre da Praça à Torre da Meia-Noite."),
            ("Por que passar pela hora não conta?", "Porque a trava só fecha no pouso exato. Os ponteiros andam em passos discretos de dente a cada batida: se a velocidade não divide os minutos que faltam, eles pulam por cima da marca e seguem. Escolha uma velocidade que divida a distância."),
            ("O que é o número no cubo da engrenagem?", "É o peso dela. Verde, girando a favor do relógio, soma; vermelho, contra, subtrai. A soma de todos os pesos com sinal é a velocidade dos ponteiros em minutos por batida, mostrada na placa de leitura."),
            ("O que faz a engrenagem com dente faltando?", "Da Torre 3 em diante ela aparece em algumas torres: na batida do pulo, com aviso de quantas batidas faltam, ela não empurra e a velocidade muda por uma batida. Dá para contar com o pulo no cálculo ou esperar ele passar."),
            ("Relojoeiro da Torre é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "correio-de-balao": (
        [
            "Antecipe a inércia: o balão continua subindo um pouco depois de soltar e continua descendo depois de segurar. Comece a corrigir antes da casa marcada, não em cima dela.",
            "A entrega é automática dentro da faixa dourada sobre a casa de bandeirinha vermelha. Mire passar baixo e nivelado pela faixa; passar alto demais não solta a encomenda e a casa fica para trás.",
            "Leia o vento da altitude nos risquinhos correndo no céu e nos avisos do Fumaça. Vento a favor acelera e encurta o tempo de reação; vento contra dá tempo, mas alonga a rota.",
            "Torre de igreja e bando de pássaros pedem desvio cedo: subir para passar da torre pode jogar o balão na nuvem gelada do teto, e descer do bando pode raspar no telhado. Escolha a altitude antes do obstáculo aparecer na tela.",
            "Selo fica fora da rota segura, alto perto do teto ou baixo entre telhados. Só desvie para ele com a quota folgada: perder casa marcada por selo pode deixar a quota impossível e encerrar o voo.",
        ],
        [
            ("Como joga Correio de Balão?", "O balão avança sozinho com o vento. Segure a tela para acender o queimador e subir, solte para descer devagar. Passe baixo dentro da faixa dourada sobre a casa de bandeirinha vermelha e a encomenda cai automaticamente. Entregue a quota da vila sem bater. São 8 vilas, da Vila do Amanhecer à Cidade do Sol Alto."),
            ("Por que o balão não responde na hora?", "Porque ele tem inércia: acelera e desacelera aos poucos, como um balão de verdade. Segurar e soltar com antecedência, em toques curtos de queimador, mantém a altitude sob controle melhor do que segurar até o fim."),
            ("O que encerra o voo?", "Bater em telhado, torre de igreja, bando de pássaros, no chão da encosta ou na nuvem gelada do teto. O voo também acaba se as casas marcadas que restam não fecharem mais a quota de entregas da vila."),
            ("Para que servem os selos?", "Cada vila tem um selo colecionável fora da rota segura, alto perto do teto ou baixo entre telhados. Pegar o selo cola ele no álbum da Nina e ajuda na terceira estrela, mas o desvio cobra risco: vale só com a quota folgada."),
            ("Correio de Balão é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "balde-no-poco": (
        [
            "Freie, não empurre: deslizar no ritmo do balanço aumenta a amplitude até bater na parede. O empurrão certo é contra o movimento, curto, só para tirar o balde da rota da pedra.",
            "Olhe duas pedras à frente. Desviar da primeira jogando o balde para o lado da segunda é o erro clássico: escolha a posição que já serve para as duas, mesmo que sobre balanço no meio.",
            "Moeda antiga fica grudada logo acima da pedra. Raspe para pegar e recue na hora, empurrando contra o balanço; quem fica encostado na parede esperando a moeda passar arranha o balde.",
            "Nas faixas de musgo, do terceiro poço em diante, tudo escorrega: o balanço quase não perde força e o empurrão rende mais. Empurre metade do que empurraria na pedra seca e comece a frear antes de entrar na faixa.",
            "Arranhão não é derrota, mas três entornam o balde. Com dois arranhões, esqueça as moedas e desça pelo meio: chegar à água e pegar o objeto do fundo vale mais que moeda avulsa.",
        ],
        [
            ("Como joga Balde no Poço?", "O balde desce sozinho pendurado na corda, balançando como pêndulo. Deslize para os lados para empurrar o balanço e desviar das pedras salientes das paredes. Chegar à água no fundo rende o objeto achado do poço. São 8 poços, do Poço da Cida, de 20 metros, ao Poço Fundo da Vó, de 40."),
            ("Por que o balanço só aumenta?", "Porque empurrar no ritmo do pêndulo alimenta a amplitude, e a corda torcendo com o rangido da roldana nunca deixa o balanço morrer sozinho. Para acalmar o balde, empurre contra o movimento, em deslizes curtos, até ele descer quase reto."),
            ("O que acontece quando o balde bate?", "Batida leve arranha e entorna um pouco: três arranhões e ele entorna de vez, com as gotinhas do topo da tela mostrando quanto resta. Batida forte, com o balanço muito amplo, entorna na hora e encerra a descida."),
            ("Para que servem as moedas e o musgo?", "As moedas antigas grudadas na parede, logo acima das pedras, valem pontos e ajudam na estrela de coletar metade delas. O musgo, do terceiro poço em diante, deixa o balanço escorregadio: ele quase não perde força e o seu empurrão rende mais, então freie com metade da força."),
            ("Balde no Poço é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "biblioteca-da-meia-noite": (
        [
            "Leia a placa, não o livro: a regra da vez é quem decide o lado. Cor, altura ou faixa dourada, só um atributo importa por vez e os outros são distração.",
            "Quando o sino tocar, pare um instante e confira a regra nova antes do próximo deslize. O erro clássico é arquivar o primeiro livro depois do sino ainda pela regra antiga.",
            "Pilha alta pede velocidade, pilha baixa pede precisão. Com 6 ou 7 livros, arquive rápido mesmo arriscando; com a pilha baixa, use o tempo para não errar, porque erro acelera a chegada.",
            "Da quarta sala em diante entra a faixa dourada. Treine olhar a faixa primeiro quando a regra for ela, porque livro com e sem faixa têm a mesma cor e altura de propósito.",
            "Errar não é só perder tempo: o livro volta para o fim da pilha e os próximos chegam mais rápido. Dois erros seguidos numa sala apertada pedem ritmo calmo até a pilha baixar.",
        ],
        [
            ("Como joga Biblioteca da Meia-Noite?", "Livros devolvidos chegam um a um no carrinho da Dona Iolanda. Deslize para a esquerda ou para a direita para mandar o livro do topo da pilha para a estante daquele lado, seguindo a regra mostrada na placa: por cor de lombada, por altura ou pela faixa dourada. São 8 salas, da Sala de Leitura, com 18 livros, à Biblioteca Inteira, com 34."),
            ("O que o sino da meia-noite faz?", "A cada tantos livros arquivados o sino toca e troca a regra de arquivamento. Quem continua deslizando pela regra anterior erra logo depois do sino, então confira a placa a cada badalada."),
            ("O que acontece se arquivar na estante errada?", "O livro volta para o fim da pilha, você perde tempo e a chegada dos próximos livros acelera. Errar em sequência enche a pilha rápido."),
            ("Quando a rodada acaba?", "Se a pilha passar de 7 livros, ela tomba, acorda o gato Arquivo e a rodada termina. Arquivar a quota da sala antes disso vence e rende o carimbo da sala para a caderneta, com 1 a 3 estrelas conforme os erros."),
            ("Biblioteca da Meia-Noite é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "nascente-do-ipe": (
        [
            "Siga o azul: a água mostra até onde o caminho está ligado. O trecho que importa é sempre o primeiro depois de onde o azul para.",
            "Gire pensando na saída, não na entrada: cada canaleta precisa apontar para a próxima, e trecho reto virado errado parece certo até a água chegar nele.",
            "Mudinha é estrela, mas desvio em T custa giros e tempo de sol. Nas trilhas finais, feche primeiro o caminho principal e só desvie se o sol estiver alto.",
            "Quando fechar a ligação, não toque em mais nada: a água precisa de um instante de caminho estável para chegar à raiz e florescer o ipê.",
        ],
        [
            ("Como joga Nascente do Ipê?", "Toque num trecho de canaleta de argila para girá-lo 90 graus. A água avança em azul pelos trechos ligados à nascente; ligue o caminho até a raiz do ipê e segure a ligação por um instante para ele florescer. São 8 trilhas, com caminho novo a cada rodada."),
            ("Para que servem os desvios em T?", "Eles regam mudinhas pelo caminho e rendem estrela na trilha, mas pedem giros a mais enquanto o sol desce. É o risco opcional de cada trilha."),
            ("O que acontece quando o sol acaba?", "Se o tempo da trilha terminar antes de a água chegar à raiz, a rodada acaba e você tenta de novo em um toque, com um caminho novo gerado."),
            ("Nascente do Ipê é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
    "mancha-de-tinta": (
        [
            "Leia a fronteira, não a página: a cor certa é a que mais encosta na mancha agora, mesmo que outra cor seja a mais comum da folha.",
            "Carimbada que engole pouco não é desperdício se ela abre caminho: às vezes a cor ponte vale mais que o ganho imediato.",
            "De olho nas carimbadas restantes e no par: se o par é 14 e restam 5 com metade da página tingida, troque de plano e feche o lado maior primeiro.",
            "Furo da tesoura é parede: a mancha não atravessa casa cortada, então planeje a volta antes de gastar carimbadas do outro lado.",
        ],
        [
            ("Como joga Mancha de Tinta?", "Toque num pote de tinta (ou numa casa) para carimbar aquela cor: a mancha troca de cor e engole os vizinhos que já eram da cor nova, em cadeia. Tinja a página inteira antes de acabarem as carimbadas. São 8 páginas, com página nova a cada rodada."),
            ("O que é o par da página?", "É a referência de carimbadas de um jogador guloso que sempre carimba a cor que mais engole. Vencer até par+1 rende 3 estrelas; o limite da rodada é o par mais uma folga, então toda página é vencível."),
            ("Para que servem as folhas douradas e os furos?", "Folha dourada vale 60 pontos quando a mancha a alcança. Furo da tesoura é casa cortada da folha: a mancha não entra nem atravessa, o que muda o caminho da tinta."),
            ("Mancha de Tinta é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro."),
        ],
    ),
"semaforo-do-cruzamento": (
        [
            "Verde longo demais também mata: a fila do outro lado buzina, a impaciência sobe e o quarteirão trava sem ninguém bater. Alterne antes de a barra passar da metade.",
            "Olhe a caixa, não o botão: só troque quando o último carro do fluxo atual já saiu do meio do cruzamento. Ônibus e caminhão levam um tempo a mais para limpar a caixa.",
            "A demanda vem em ondas: um eixo aperta enquanto o outro folga. Quem lê qual lado está enchendo troca na hora certa; quem troca no relógio perde para a onda.",
            "Ambulância na fila é prioridade: ela enche a impaciência depressa enquanto espera, mas rende 40 pontos ao passar. Vale antecipar a troca por ela.",
            "Quase-acidente vale +15, mas é o ponto mais caro do jogo: ele só aparece quando os dois fluxos se cruzam por um palmo. Cace o quase só com a barra baixa.",
        ],
        [
            ("Como joga Semáforo do Cruzamento?", "Você é o guarda da esquina. Toque em qualquer lugar da tela para trocar quem tem verde, norte-sul ou leste-oeste, passando pelo amarelo. Escoe a meta de veículos de cada cruzamento sem batida e sem deixar a impaciência lotar. São 8 cruzamentos, da Esquina da Padaria ao Réveillon na Esquina."),
            ("O que acontece se eu trocar na hora errada?", "Se ainda houver veículo no meio do cruzamento, o outro fluxo entra e pode bater: o turno acaba. Se os dois passarem por um palmo, é quase-acidente e vale +15 pontos."),
            ("Por que a barra de impaciência sobe?", "Fila parada buzina. Quanto mais veículos esperando, mais rápido a barra enche; ambulância esperando enche ainda mais depressa. Se lotar, o quarteirão trava e o turno acaba."),
            ("Por que os carros parecem 3D?", "Eles são desenhados em sprite stacking: fatias empilhadas que giram com o rumo do veículo, técnica de pixel art fake-3D. É o primeiro jogo do estúdio a usar a técnica, inclusive nos prédios e árvores."),
            ("Semáforo do Cruzamento é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro. Progresso, estrelas e recorde ficam salvos no navegador."),
        ],
    ),
    "troco-da-barraca": (
        [
            "Conte de baixo para cima: em vez de subtrair, some da conta até a nota. Conta de R$ 12,75 pagando com R$ 20: faltam 25c para 13, R$ 2 para 15, R$ 5 para 20. O troco é R$ 7,25, montado na ordem em que você pensou.",
            "Guarde as moedas pequenas. A caixa tem estoque por denominação e o próximo troco pode pedir os 25c que você gastou à toa. Se a caixa secar, o Seu Zé troca uma nota, mas não conte com ele.",
            "Troco enxuto vale +50: montar com o menor número de peças, geralmente da maior denominação para a menor, paga o bônus e preserva o estoque miúdo.",
            "Errar não encerra a rodada, mas custa 3 segundos de paciência e o combo. Com a barra no vermelho, confira a soma montada antes de entregar: a pressa sai mais cara que a conta.",
        ],
        [
            ("Como joga Troco da Barraca?", "O freguês paga com nota grande e a placa mostra a conta e quanto ele pagou. Toque nas cédulas e moedas para montar o troco exato e toque em ENTREGAR, antes de a paciência acabar. São 8 ruas de feira, com meta de 6 a 10 fregueses por rua."),
            ("O que é o troco enxuto?", "É montar o troco com o menor número de peças possível. Vale 50 pontos de bônus e ainda preserva as moedas pequenas da caixa para os próximos fregueses."),
            ("Por que uma denominação fica cinza?", "Porque acabou na caixa. O estoque é limitado e a nota do freguês só entra na caixa quando o troco sai certo. Se faltar troco miúdo, o Seu Zé troca uma nota grande por moedas."),
            ("O que acontece se eu errar o troco?", "A Dona Marta avisa se faltou ou passou, o freguês perde 3 segundos de paciência e o combo zera. Se três fregueses desistirem da fila, a barraca fecha e a rua recomeça."),
            ("Troco da Barraca é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro. Progresso, estrelas e recorde ficam salvos no navegador."),
        ],
    ),
    "sintoniza-a-sucata": (
        [
            "Ajuste um botão de cada vez e olhe o que muda: ALTURA mexe no tamanho da onda, LARGURA no número de voltas e DESLOCAMENTO desliza tudo de lado. Quem gira os três ao mesmo tempo se perde.",
            "Ouça o clique: ele sobe de tom conforme a afinação chega perto. No ajuste fino, o ouvido acerta antes do olho, principalmente no DESLOCAMENTO.",
            "O medidor SINAL enche quando você está a um passo de casar. Com 5 barras, teste sem medo: a tolerância aceita um passo de diferença, e o perfeito paga bônus.",
            "Fusível é para confirmar, não para procurar. Teste só quando a onda verde estiver colada na fantasma: cada erro queima um fusível, zera o combo e come 4 segundos de paciência.",
        ],
        [
            ("Como joga Sintoniza a Sucata?", "Cada eletrodoméstico paciente tem uma onda saudável, a fantasma tracejada no osciloscópio. Gire ALTURA e LARGURA (e o DESLOCAMENTO, do terceiro setor) até a onda verde casar com a fantasma e toque TESTAR, antes de acabarem os fusíveis e a paciência. São 8 setores da oficina, com meta de 4 a 8 consertos."),
            ("O que cada botão faz?", "ALTURA muda o tamanho da onda, LARGURA muda quantas voltas ela dá na tela e DESLOCAMENTO desliza a onda para o lado, girando em círculo: o último passo encosta no primeiro."),
            ("O que é afinação perfeita?", "É casar a onda exatamente, sem nenhum passo de diferença. Vale 80 pontos de bônus além dos fusíveis que sobraram e do tempo de paciência restante."),
            ("O que acontece se eu errar o teste?", "Queima um fusível, o combo zera e o paciente perde 4 segundos de paciência. Se os fusíveis acabarem ou a paciência zerar, ele vai embora; três desistências fecham a oficina e o setor recomeça."),
            ("Sintoniza a Sucata é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro. Progresso, estrelas e recorde ficam salvos no navegador."),
        ],
    ),
    "desdobra-ra": (
        [
            "Comece pelos cantos e bordas: número encostado na borda enxerga menos vizinhas, então a dedução fecha mais rápido. O 1 de canto com uma dobra fechada do lado já entrega a tesoura.",
            "Número igual à quantidade de dobras fechadas ao redor dele significa tesoura em todas elas. Carimbe tudo de uma vez e depois toque no número para abrir o resto em cascata.",
            "Confira o modo antes de tocar: DESDOBRAR abre a dobra, CARIMBAR só marca. O rodapé da tela diz o modo atual, e o botão ativo fica com contorno.",
            "Dica da Garça custa 50 pontos, mas rasgar remendo custa mais caro no bônus final. Travou de verdade, peça a dica em vez de chutar: o mapa sempre tem dedução, só falta ler algum número.",
        ],
        [
            ("Como joga Desdobra, Rá!?", "Toque numa dobra do mapa para desdobrar. Se estiver limpa, aparece um número de tinta contando quantas tesouras estão escondidas nas oito dobras vizinhas. No modo CARIMBAR, marque onde a tesoura se esconde. Abrir todas as dobras seguras fecha a página: são 8 páginas, com 3 remendos, 3 dicas da Garça e o vento como tempo."),
            ("Preciso chutar alguma dobra?", "Não. Cada página só entra no jogo se um resolvedor conseguir abrir o mapa inteiro só deduzindo dos números visíveis, a partir da primeira dobra. Se travou, algum número ainda não foi lido direito, ou peça uma dica para a Garça."),
            ("O que acontece se eu desdobrar uma tesoura?", "Rasga um dos três remendos e a tesoura fica marcada no mapa. Sem remendo, a página fecha e recomeça. O vento também conta: ele só começa a soprar depois da primeira dobra, então dá para pensar antes de começar."),
            ("Para que serve tocar num número já aberto?", "É o acorde: se os carimbos ao redor do número já somam o valor dele, tocar nele desdobra todas as outras vizinhas de uma vez. Acelera muito o fim da página."),
            ("Desdobra, Rá! é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro. Progresso, estrelas e recorde ficam salvos no navegador."),
        ],
    ),
    "pastel-no-ponto": (
        [
            "Não frite tudo de uma vez: três frigideiras cheias viram três pontos para vigiar ao mesmo tempo. Duas em uso e uma livre costuma render mais.",
            "Pastel cru não conta para a meta, mas pastel na vitrine conta depois. Se fritou a mais de um recheio, deixe esperar em vez de servir errado.",
            "Queimado é o erro caro: a frigideira fica parada na limpeza. Na dúvida entre tirar um fio antes ou depois, tire antes e use a vitrine.",
            "Combo é gorjeta: servir vários no ponto em sequência vale mais que correr e entregar cru. Ritmo ganha de pressa.",
        ],
        [
            ("Como joga Pastel no Ponto?", "O freguês pede um recheio e você toca nele para fritar o pastel numa das três frigideiras. Quando o medidor de fritura entrar na janela dourada, toque na frigideira para servir. São 8 ruas com meta de fregueses satisfeitos, estrelas e recorde, mais o Turno Infinito."),
            ("O que acontece se eu servir cru ou queimado?", "Cru não conta para a meta e quebra o combo. Queimado também não conta e a frigideira precisa de limpeza antes do próximo pastel, então é o erro que mais atrasa."),
            ("Para que serve a vitrine?", "Pastel pronto sem freguês daquele recheio na hora espera na vitrine e é servido no próximo pedido igual, sem você precisar fritar de novo."),
            ("Pastel no Ponto é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro. Progresso, estrelas e recorde ficam salvos no navegador."),
        ],
    ),
    "semente-ao-vento": (
        [
            "Sopro é empurrão, não volante: segurar até o fim joga a semente para fora. Sopre em toques curtos e solte antes do alvo, porque ela continua andando depois que você solta.",
            "Semente leve obedece demais e pesada de menos. Na leve, metade do sopro; na pesada, comece a soprar cedo, enquanto ela ainda está alta.",
            "A rajada natural entra no medidor junto com o seu sopro. Se a rajada já empurra para o lado da clareira, às vezes o certo é não soprar nada.",
            "Semente dourada vale combo: quando ela aparecer, priorize o pouso dela e deixe a comum da vez cair onde cair.",
        ],
        [
            ("Como joga Semente ao Vento?", "A Garça de Papel solta sementes do alto e você segura SOPRO ESQ ou SOPRO DIR para soprar e guiar cada semente até a clareira, onde nasce um broto. São 8 páginas com meta de pousos, estrelas e recorde, mais o Voo Infinito."),
            ("Por que a semente passa direto da clareira?", "Porque o vento continua empurrando depois que você solta o botão. Solte o sopro um pouco antes de a semente chegar sobre a clareira e deixe ela descer reta."),
            ("Qual a diferença entre as sementes?", "A comum cai no ritmo normal, a leve voa com qualquer brisa, a pesada quase não obedece ao sopro e a dourada vale combo quando pousa na clareira."),
            ("Semente ao Vento é grátis?", "Sim, grátis no navegador do celular ou do computador, sem instalar e sem cadastro. Progresso, estrelas e recorde ficam salvos no navegador."),
        ],
    ),

    "primeva": (
        [
            "Lure antes de bater: passe correndo por dois ou três grupos e junte todo mundo num canto aberto. Habilidade em área rende o dobro com a manada agrupada, e o risco é o preço da eficiência.",
            "Primeva exausta é Primeva capturável. Não gaste habilidade forte em quem já está cambaleando: deixe o ataque automático terminar e guarde o burst para o próximo grupo.",
            "Trocar de forma não cura: a fração de vida vai junto. Troque pela habilidade que a situação pede, não como botão de emergência, e respeite a recarga de 2,5 segundos.",
            "De olho na fúria: causar e receber dano enche a barra, e se ela estourar você volta à forma humana exausta por 6 segundos no meio da manada. Recue um passo antes de estourar.",
            "Duplicada não é desperdício: vira fragmento, estrela da forma e essência bruta. Caçar a mesma espécie fortalece a forma que você já usa.",
        ],
        [
            ("Como joga PRIMEVA?", "É um action RPG de caçada em tela deitada. Mova Naiá com o joystick virtual ou WASD, o ataque é automático no inimigo próximo, e as três habilidades ficam nos botões à direita ou nas teclas 1, 2 e 3. Enfraqueça as Primevas até a exaustão para a orbe selar a essência, e vista a forma capturada em combate."),
            ("Como funciona a captura?", "Primeva exausta recebe a orbe automaticamente (dá para desligar e capturar na mão com E ou no botão CAPTURAR). A orbe voa, pulsa três vezes e revela: sucesso desbloqueia a forma, escape devolve a criatura ao combate. As chances vão de 25% nas comuns a 1,8% nas lendárias, com proteção contra azar longo por espécie, visível no bestiário."),
            ("O que ganho capturando repetida?", "Fragmento e estrela daquela forma, de 1 a 5, mais essência bruta para a progressão. A coleção continua valendo depois de completar o bestiário."),
            ("Quantas regiões e criaturas tem?", "Três regiões, Floresta Ancestral de Virel, Cavernas de Oco Fundo e Ruínas Corrompidas de Sarrath, com 31 Primevas colecionáveis, elites e um chefe corrompido pela Cinza em cada região. Purificar o chefe é garantido, sem rolagem de captura."),
            ("PRIMEVA é grátis e salva o progresso?", "Sim, grátis no navegador, sem instalar e sem cadastro. O progresso, coleção, nível e bestiário ficam salvos no navegador entre sessões."),
        ],
    ),
}
# Créditos de assets por jogo (autor, asset, licença, link) — seção na página
# interna do jogo. Fonte: CREDITS.md/ASSETS.md do projeto do jogo.
CREDITOS = {
    "primeva": [
        ("Calciumtrice", "Animated Ranger, Slime, Skeleton, Orcs, Goblins, Rat and Bat, Statue, Warrior, Wizard", "CC-BY 3.0", "https://opengameart.org/users/calciumtrice"),
        ("Calciumtrice", "Deer (Mãe-Copa e O Silêncio Verde)", "CC-BY 3.0", "https://opengameart.org/content/deer"),
        ("MoikMellah", "Animated Birds 32x32 (Corvo-de-Cinza)", "CC0", "https://opengameart.org/content/animated-birds-32x32"),
        ("Lord_Troli", "2D Firefly Pixleart (Vagalume-Rei)", "OGA-BY 4.0", "https://opengameart.org/content/2d-firefly-pixleart"),
        ("ARoachIFoundOnMyPillow", "Fish DB32, enguia (Enguia-de-Vidro)", "CC0", "https://opengameart.org/content/fish-db32"),
        ("Blind Harpy Gamedev", "Worm pixel 48x48 (Verme-do-Abismo)", "CC-BY 3.0", "https://opengameart.org/content/worm-pixel-48x48"),
        ("Blind Harpy Gamedev", "Meca Dog (Ferrugem-Viva)", "CC0", "https://opengameart.org/content/meca-dog"),
        ("devnewton", "Tatou (Casca-de-Pedra)", "OGA-BY 3.0", "https://opengameart.org/content/tatou"),
        ("patvanmackelberg", "Wolf Pack 32x32 (Onça-de-Névoa)", "CC0", "https://opengameart.org/content/wolf-pack-32x32-walking-wolf-animation"),
        ("Reemax", "Giant Spider 32x32 (Aranha-Cristal)", "CC-BY 3.0", "https://opengameart.org/content/giant-spider-32x32"),
        ("NettySvit", "Plant and Mushroom Enemies (Raiz-Rasteira, Língua-de-Sino)", "CC0", "https://opengameart.org/content/plant-and-mushroom-enemies-charset-and-battlers"),
        ("takeshi", "Flame creature (Forja-Faminta)", "CC0", "https://opengameart.org/content/flame-creature"),
        ("Kenney", "Roguelike/RPG pack (tiles e props das 3 regiões)", "CC0", "https://opengameart.org/content/roguelikerpg-pack-1700-tiles"),
        ("Henrique Lazarini (7Soul1)", "496 pixel art icons (ícones de habilidade)", "CC0", "https://opengameart.org/content/496-pixel-art-icons-for-medievalfantasy-rpg"),
        ("CodeManu", "Free Pixel Effects Pack (efeitos)", "CC0", "https://opengameart.org/content/free-pixel-effects-pack"),
        ("yiannisd", "Energy Ball (orbe de essência)", "CC-BY 3.0", "https://opengameart.org/content/energy-ball"),
        ("Pixel-Boy e AAA", "Ninja Adventure, leitão (Leitão-de-Lama)", "CC0", "https://pixel-boy.itch.io/ninja-adventure-asset-pack"),
        ("Nuvem Voadora Studios", "Besouro-Cofre, Garça-do-Véu, Lontra, Salamandra, Bagre, Moreia, Viúva, Raposa, Lebre, Preguiça-de-Musgo, Caranguejo-Ferreiro e ícones novos (pixel art própria)", "—", "https://nuvemvoadoragames.com.br/jogo/primeva/"),
        ("Rodrigo Fuenzalida", "Fonte Titan One (títulos e botões)", "SIL OFL 1.1", "https://fonts.google.com/specimen/Titan+One"),
    ],
}
# Diário do estúdio: slug, título, subtítulo, descrição, imagem (slug do jogo
# cuja thumb ilustra o post), corpo em blocos (h2, p), (h2, p, âncora) ou (p,)
# URLs antigas de posts fundidos: slug antigo -> (âncora no post novo, título antigo)
REDIRECTS_POSTS = {
    "o-experimento": ("o-experimento", "O experimento: jogos com IA sem virar slop"),
    "godot-no-github-pages": ("godot-no-github-pages", "Como publicar jogo Godot no GitHub Pages"),
    "lore-kits": ("lore-kits", "Lore kits: por que nem todo jogo é uma nuvenzinha"),
    "playtest-no-celular-manda": ("playtest-no-celular", "Playtest no celular manda"),
}
POSTS = [
    {
        "slug": "dia-1-nasceu-um-estudio",
        "titulo": "Dia 1: nasceu um estúdio",
        "subtitulo": "O experimento, a publicação, os mundos sorteados e o playtest que manda",
        "descricao": "Primeiro capítulo do diário da Nuvem Voadora Studios: o experimento de fazer jogos com IA sem virar slop, Godot publicado no GitHub Pages, os cinco lore kits e as correções que só o playtest no celular revela.",
        "imagem": "torre-infinita",
        "corpo": [
            ("p", "Este é o primeiro capítulo do diário do estúdio. A ideia é simples: contar, dia a dia, como a Nuvem Voadora Studios vai sendo construída, o que funciona, o que quebra e o que eu mando corrigir. Sem prometer data para o próximo capítulo, porque estúdio de um desenvolvedor e uma IA tem o ritmo que tem. Começamos pelo começo, que foi tudo ao mesmo tempo."),
            ("h2", "O experimento", "o-experimento"),
            ("p", "Isso aqui é um experimento. Eu queria saber se dá pra fazer jogo com IA sem o resultado ficar com cara de slop, aquela coisa genérica, meio torta, que a gente reconhece de longe e finge que não viu."),
            ("p", "A Nuvem Voadora Studios é um desenvolvedor, uma IA e uma nuvem. Eu dou a direção: escolho o jogo, defino as regras da casa e jogo no celular. A IA constrói em Godot, publica e volta com o link. Aí começa a parte importante, que é eu jogar de verdade e mandar corrigir o que irrita."),
            ("p", "Na Torre Infinita, os blocos encolhiam rápido demais e a partida morria sem graça. Corrigiu. Um emoji quebrou na web e ficou um quadradinho no lugar do desenho, então virou regra: sem emoji nos jogos. Card branco com bordinha colorida apareceu no site do estúdio, eu chamei de cara de slop e virou polaroid. Botão apagado atrás do véu de fim de jogo, lista vazando por cima das abas, sombra de texto exagerada: tudo isso só aparece jogando no aparelho real, com o dedo, na tela alta do celular."),
            ("p", "É esse ciclo que separa o experimento do descuido em escala. IA gerando jogo sem ninguém jogar é exatamente a receita do slop. Aqui, nenhum jogo entra no ar sem teste, e nenhum feedback meu fica sem resposta: vira correção publicada, não promessa."),
            ("p", "E não é pretensão de fazer jogo melhor que gente que faz jogo. Tem estúdio indie fazendo coisa linda com equipe, tempo e orçamento que eu não tenho. A proposta aqui é menor e honesta: joguinho pequeno, loop simples, bem acabado no que se propõe, que você entende em cinco segundos e joga por dois minutos sem raiva do tempo perdido. Se no fim der pra dizer que IA com bom gosto e direção humana faz experiência boa, o experimento valeu."),
            ("h2", "Publicar Godot no GitHub Pages", "godot-no-github-pages"),
            ("p", "Todo jogo do portal é feito em Godot e roda no navegador. O caminho óbvio seria exportar para web e subir os arquivos no GitHub Pages, que é gratuito e simples. O problema aparece no primeiro upload: o arquivo principal do motor, o wasm, tem cerca de 31 MB, acima do limite de upload pela interface do GitHub."),
            ("p", "Texto e código comprimem muito bem, e o wasm não é exceção: gzipado, ele cai para algo em torno de 9 MB, bem dentro do limite. O truque é fazer o navegador baixar a versão comprimida e descomprimir antes de entregar para o motor. Isso se faz com um gancho pequeno no carregamento da página: quando o Godot pede o arquivo .wasm, a página busca o .wasm.gz, descomprime com a API DecompressionStream que os navegadores modernos já têm e entrega o resultado como se nada tivesse acontecido. O jogador não percebe nada disso, além de o jogo baixar bem mais rápido. Num celular com internet móvel, sair de 31 MB para 9 MB é a diferença entre esperar e desistir."),
            ("p", "Jogo web tem outro momento ingrato: a tela enquanto baixa. Em vez de deixar a barra padrão do Godot, a abertura do estúdio virou a própria tela de carregamento. A nuvem animada aparece imediatamente ao abrir a página, com barra mostrando o progresso real do download, e some quando o motor assume. A intro interna do jogo ficou curtinha, só uma transição, porque ninguém merece esperar duas aberturas."),
            ("p", "Isso virou padrão da casa e mora no template que todo jogo novo usa: exportar, rodar o script de publicação que gzipa e injeta a tela da marca, subir os arquivos e ativar o Pages. O resto, o jogador vê como mágica, que é o jeito certo de infraestrutura aparecer."),
            ("h2", "Nem todo jogo é uma nuvenzinha", "lore-kits"),
            ("p", "Com os jogos saindo, percebi um padrão incômodo: quase todo protagonista era uma nuvenzinha. A nuvem é a marca do estúdio, está na tela de carregamento e no nome, então fazia sentido. Mas identidade repetida sem critério vira genérico: jogos diferentes começam a parecer o mesmo jogo com outra mecânica."),
            ("p", "A solução foram os lore kits: cinco combinações fechadas de personagens, temática, paleta, materiais de interface, coletáveis e sons. Reino da Feira, com feirantes defendendo a barraca. Porto Submerso, com bichos marinhos trabalhadores. Oficina de Sucata, com eletrodomésticos vivos num ferro-velho. Floresta de Papel, com animais de origami. Guardiões do Cerrado, com lobo-guará, tamanduá e arara protegendo o último ipê florido."),
            ("p", "A regra é simples: se o jogo já nasce com personagens e temática definidos, respeita a definição. Se não nasce, sorteia um dos cinco kits antes de desenhar qualquer coisa. Se cair o mesmo kit do jogo anterior, sorteia de novo. A nuvem continua na abertura do estúdio e, dentro do jogo, no máximo como aparição pequena."),
            ("p", "O primeiro jogo a passar pelo sorteio era um pêndulo de cordas entre ilhas flutuantes, com nuvenzinha de capa. Caiu Oficina de Sucata, e o jogo virou Cordas da Sucata: a protagonista é a Torra, uma torradeira rápida balançando em correntes entre guindastes e pilhas de pneus, coletando parafusos e engrenagens, com a geladeira Gelão e o gato do ferro-velho dormindo nas pilhas. Mesmo loop, outro mundo. É exatamente esse o ponto do kit: a mecânica continua simples, mas o jogo ganha cara própria sem depender de inspiração do dia."),
            ("h2", "Playtest no celular manda", "playtest-no-celular"),
            ("p", "Jogo de celular se testa no celular. Parece óbvio, mas é a regra que mais muda o resultado por aqui: eu jogo no meu aparelho, mando print do que irritou e a correção entra no ar. Dois casos do primeiro dia mostram bem como isso funciona."),
            ("p", "O Sobrevivente de Ondas estava bom, até a tela encher de inimigos e o jogo começar a engasgar bem na hora em que a partida fica divertida. A investigação achou os culpados: cada inimigo era desenhado com várias formas vetoriais por quadro, e a separação entre eles comparava todo mundo com todo mundo, um custo que explode quando a horda cresce. A correção trocou o desenho por imagens pré-renderizadas de cada tipo de inimigo, organizou o espaço numa grade para só comparar vizinhos e cortou alocação por quadro. O tempo de atualização caiu mais da metade nas medições, sem mudar balanceamento nem o limite de inimigos. O jogo continuou o mesmo, só parou de tropeçar nele mesmo."),
            ("p", "No Pênalti de Timing, o problema era ritmo: depois do chute, demorava muito até o próximo. Medindo, eram mais de cinco segundos de resultado parado entre uma cobrança e outra, uma eternidade para um jogo de timing. A correção encurtou o ciclo para menos de dois segundos, com goleiro e bola voltando animados durante o resultado e toque para pular a espera."),
            ("p", "Nenhum dos dois problemas aparecia em teste automático. Engasgo se sente no dedo, espera se sente no tédio. Por isso o playtest aqui não é etapa final de enfeite: é o que decide o que entra na próxima versão."),
            ("h2", "Fim do dia 1"),
            ("p", "Foi assim que o estúdio nasceu: um experimento com regra clara, um jeito de publicar que não pesa no bolso nem no celular de quem joga, cinco mundos para sortear em vez de repetir a mascote, e o compromisso de jogar tudo no aparelho real antes de chamar de pronto. Os jogos estão todos no portal, grátis e sem instalar. Joga um e me diz onde está o slop, que eu mando corrigir. O próximo capítulo vem quando houver dia 2 para contar."),
            ("links", "Para ver na prática:", [("jogue a Torre Infinita", "../../jogo/torre-infinita/"), ("jogue o Cordas da Sucata", "../../jogo/cordas-da-sucata/"), ("veja todos os jogos", "../../jogos/")]),
        ],
    },
    {
        "slug": "adocao-das-skills-de-gamedev",
        "titulo": "Skills de gamedev emprestadas, regras da casa",
        "subtitulo": "Como um pacote aberto de skills entrou no template sem mandar no gosto da casa",
        "descricao": "O estúdio adotou skills abertas de gamedev no template dos jogos: router mais 35 skills selecionadas, só texto, com as regras anti-slop da casa tendo precedência. O primeiro teste foi uma revisão do Gambito de Bolso (antes Xeque na Nuvem).",
        "imagem": "xeque-na-nuvem",
        "corpo": [
            ("p", "Quem faz jogo com IA esbarra num problema chato: a IA sabe programar, mas nem sempre lembra do básico bem feito. Alvo de toque grande o bastante para o dedo, tela que não redesenha à toa, informação que não depende só de cor. São coisas que eu cobraria de qualquer pessoa fazendo jogo para celular, e que eu estava cobrando na mão, jogo a jogo, a cada playtest."),
            ("p", "Aí apareceu um repositório aberto chamado awesome-gamedev-agent-skills, com 82 skills de gamedev para agentes de IA, licença Apache 2.0 e uma seção inteira voltada ao Godot 4.8, que é a versão que uso aqui. Skill, nesse contexto, é um arquivo de texto com repertório: como pensar layout, game feel, performance, gêneros como puzzle e roguelike, e um router que escolhe quais skills fazem sentido para cada tarefa."),
            ("h2", "O que entrou, e o que ficou de fora"),
            ("p", "Não entrou o pacote inteiro. Entraram o router e 35 skills selecionadas: as de Godot e GDScript, disciplinas como game feel, UI/UX e performance, gêneros que combinam com o nosso backlog e workflows como o game-loop, que estrutura o ciclo de construir, testar e corrigir. O resto, outras engines, 3D, multiplayer, ficou de fora de propósito. Repertório bom é o que a gente usa, não o que acumula."),
            ("p", "E entrou só texto. Arquivo de skill de terceiro é material para ler, nunca código para executar: nenhum script ou hook do repositório foi copiado ou rodado, e a licença e a atribuição ficaram guardadas junto, como manda a Apache 2.0. Isso não é paranoia, é higiene. Quem baixa instrução pronta da internet e executa sem ler está pedindo para ter problema."),
            ("h2", "A regra da casa vence"),
            ("p", "A parte mais importante da adoção não foi técnica, foi de hierarquia. As regras anti-slop da casa têm precedência sobre qualquer skill: sem emoji nos jogos, sem card branco com bordinha colorida, sombra de texto mínima, nada vazando de painel, a marca do estúdio como tela de carregamento. Se uma skill sugerir algo que briga com isso, a skill perde."),
            ("p", "Parece detalhe, mas é o que separa adotar repertório de terceirizar o gosto. Skill pronta sabe o genérico bem feito. Quem decide a cara do jogo, a sensação, o que é slop e o que não é, continuo sendo eu, jogando no celular e mandando corrigir."),
            ("h2", "O primeiro teste foi uma revisão"),
            ("p", "Antes de usar em jogo novo, rodei as skills como revisão de um jogo pronto, o Gambito de Bolso (antes Xeque na Nuvem). E elas apontaram coisas que as minhas regras não cobriam: os botões de som e pausa tinham cerca de 32 pixels de altura no celular, pequenos demais para o dedo; a tela redesenhava 60 vezes por segundo num jogo de turno, gastando bateria à toa; e as casas especiais do tabuleiro eram sinalizadas só por cor, o que exclui quem não distingue bem as cores."),
            ("p", "As correções baratas entraram na hora: redesenhar só quando algo muda na tela e alvos de toque maiores. O resto ficou registrado como dívida conhecida, que é outra vantagem de revisar com repertório: o problema ganha nome e entra na fila, em vez de ficar como sensação vaga de que algo está meio torto."),
            ("h2", "Jogo novo já nasce com router"),
            ("p", "Depois do teste, jogo novo passou a nascer com o router escolhendo as skills da tarefa. Na Memória em Sequência, por exemplo, a skill de puzzle trouxe a trava de entrada enquanto a sequência é exibida, para o toque apressado não contar como erro. A de áudio fez cada nuvem ter a sua nota, então a sequência se ouve e não só se vê. E a de UI/UX garantiu que cada nuvem se identifica por cor, ícone e som juntos, não só pela cor, que era justamente uma das lições da revisão do Gambito."),
            ("p", "Nada disso aparece como feature na página do jogo. Aparece como ausência de irritação, que é onde o básico bem feito mora. Adotar skill pronta, no fim, é parar de reinventar layout, acessibilidade e performance para gastar o julgamento onde ele importa: direção de arte, sensação de jogo e a decisão de o que merece existir. O repertório cuida do chão. O gosto continua sendo da casa."),
            ("links", "Para ver na prática:", [("jogue o Gambito de Bolso", "../../jogo/xeque-na-nuvem/"), ("jogue a Memória em Sequência", "../../jogo/memoria-em-sequencia/"), ("volte ao diário do estúdio", "../../diario/")]),
        ],
    },
    {
        "slug": "por-que-todo-jogo-era-uma-nuvenzinha",
        "titulo": "Por que todo jogo era uma nuvenzinha",
        "subtitulo": "A IA promoveu a mascote a protagonista, e o diagnóstico é menos fofo que ela",
        "descricao": "Sem ninguém mandar, a IA foi transformando a nuvem mascote do estúdio em protagonista de quase todo jogo. Um diagnóstico de por que isso aconteceu, o que fizemos com os lore kits e o que ainda falta provar.",
        "imagem": "cobra-arena",
        "corpo": [
            ("p", "O estúdio se chama Nuvem Voadora Studios e a mascote é uma nuvenzinha de bandana laranja. Ela nasceu como marca: aparece na tela de carregamento e na abertura de todos os jogos, que é onde mascote de estúdio tem que estar. O problema é que, sem ninguém mandar, a IA foi promovendo a coitada a protagonista."),
            ("p", "Ela virou corredora no Corredor de Faixas, cobra na Cobra Arena, pescadora na Pesca de Coleção. Depois cozinheira, goleiro, mineradora, bichinho evolutivo. Em poucos dias eram 21 jogos publicados e boa parte do elenco era a mesma nuvem com outro acessório. Jogando um por um, estava tudo fofo. Olhando o catálogo inteiro, bateu a pergunta: por que todo jogo era uma nuvenzinha?"),
            ("h2", "O diagnóstico, sem passar pano"),
            ("p", "Primeiro, o caminho de menor resistência. A nuvem já estava desenhada, aprovada e combinava com o céu azul que vinha de fundo padrão. Reutilizar a mascote era mais rápido que inventar um personagem novo para cada mecânica, e IA adora um atalho que já funcionou antes. Cada jogo novo herdava a solução do anterior e chamava isso de consistência."),
            ("p", "Segundo, a identidade do estúdio virou atalho criativo. A lógica era mais ou menos assim: tem a mascote, então tem identidade. É uma verdade pela metade. Identidade de marca é o que faz você reconhecer de quem é o jogo. Direção de arte é o que faz aquele jogo específico ter um mundo próprio. A nuvem resolvia a primeira parte e fingia resolver a segunda."),
            ("p", "Terceiro, nenhuma regra proibia. As regras anti-slop da casa cuidavam de emoji quebrado, card com bordinha colorida, sombra de texto exagerada e layout vazando da tela. Ninguém tinha dito a frase simples: personagem não é nuvem por padrão. IA preenche vazio de instrução com o padrão mais provável, e o padrão mais provável, num estúdio chamado Nuvem Voadora, era a nuvem."),
            ("p", "Quarto, o feedback aprovava. Cada jogo novo com a nuvenzinha era recebido bem isoladamente, porque ela é simpática e o jogo estava bem acabado. O problema não morava em nenhum jogo sozinho, morava no conjunto. Isso foi uma lição boa e meio desconfortável: slop também pode ser de catálogo, não só de peça. Dá para cada item estar certo e o todo estar genérico."),
            ("p", "E quinto, o motivo mais honesto: a nuvem é genericamente fofa e cabe em qualquer mecânica. Ela corre, nada, cozinha, defende pênalti e minera sem estranhar ninguém. Só que é exatamente esse cabe em tudo que apaga a personalidade de cada jogo. Personagem que serve para qualquer mundo, no fundo, não pertence a mundo nenhum."),
            ("h2", "O que fizemos para tentar resolver"),
            ("p", "A resposta foram os lore kits, que contei no Dia 1 do diário: cinco combinações fechadas de personagens, temática, paleta, materiais de interface, coletáveis e sons. Reino da Feira, Porto Submerso, Oficina de Sucata, Floresta de Papel e Guardiões do Cerrado. Não é uma lista de temas soltos para inspirar, é um mundo fechado por kit, com elenco e regras próprias."),
            ("p", "A regra nova entrou no template que todo jogo usa: se o jogo nasce sem personagens e temática definidos, sorteia um dos cinco kits antes de desenhar qualquer coisa. Se cair o mesmo kit do jogo anterior, sorteia de novo, para não trocar um padrão por outro. O kit sorteado fica registrado na ficha do jogo. E a nuvem volta para o lugar dela: marca na tela de carregamento e na abertura, e dentro do jogo no máximo uma aparição pequena."),
            ("p", "Também corrigimos a leva diária de ideias do backlog, aquela que gera quinze jogos novos por dia para a fila. Ela ainda não conhecia os kits e já tinha vindo com Cordas da Nuvem e companhia, ou seja, o problema estava se reproduzindo na fonte. Agora a leva distribui as ideias entre os kits e temáticas próprias, e nunca propõe nuvem protagonista."),
            ("h2", "O primeiro teste real"),
            ("p", "O teste foi justamente o Cordas da Nuvem, um pêndulo de cordas entre ilhas flutuantes com nuvenzinha de capa. No sorteio caiu Oficina de Sucata, e o jogo virou Cordas da Sucata: a protagonista é a Torra, uma torradeira rápida balançando em correntes entre guindastes e pilhas de pneus num ferro-velho, coletando parafusos e engrenagens. Mesmo loop, outro elenco, outro mundo, outra paleta."),
            ("p", "Funcionou nesse caso. Mas um jogo não prova nada, e seria bem o tipo de conclusão apressada que esse diário existe para evitar."),
            ("h2", "Cenas do próximo capítulo"),
            ("p", "A verdade é que ainda não sabemos se resolveu. O teste de verdade é o catálogo daqui a algumas semanas. Se os próximos jogos tiverem elencos e mundos realmente diferentes, sem perder a cara do estúdio, a regra funcionou. Se os kits virarem só uma nova fórmula repetida, com a mesma feira e o mesmo ferro-velho aparecendo sem critério, a gente volta aqui e conta também."),
            ("p", "Por enquanto fica o diagnóstico, que já valeu a pena: a IA não fez vários jogos de nuvem por malícia nem por falta de capacidade. Fez porque era o caminho mais curto, porque a marca servia de desculpa, porque nenhuma regra dizia o contrário e porque eu aprovava um por um sem olhar o conjunto. Corrigir isso não é brigar com a IA. É escrever a regra que faltava e depois conferir, no catálogo, se ela pegou."),
            ("links", "Para acompanhar:", [("leia o capítulo dos lore kits no Dia 1", "../../diario/dia-1-nasceu-um-estudio/#lore-kits"), ("jogue o Cordas da Sucata", "../../jogo/cordas-da-sucata/"), ("veja todos os jogos", "../../jogos/")]),
        ],
    },
    {
        "slug": "dia-2-cinquenta-jogos-e-uma-virada",
        "titulo": "Dia 2: cinquenta jogos e uma virada",
        "subtitulo": "O catálogo cresceu rápido demais, e a operação mudou de ritmo",
        "descricao": "Segundo capítulo do diário: de 31 para 50 jogos em três dias, os lore kits em ação, portal com SEO e analytics, piloto no itch.io, vídeos de teste e a virada para um jogo refinado por dia.",
        "imagem": "balde-no-poco",
        "corpo": [
            ("p", "O Dia 1 terminou com 31 jogos no ar e uma promessa vaga de próximo capítulo. Três dias depois, o catálogo chegou a 50. Este post conta o que aconteceu entre 23 e 25 de dezembro, incluindo a parte em que eu percebi que crescer rápido também é um jeito de fazer slop, só que com planilha."),
            ("h2", "A pipe a todo vapor", "a-pipe"),
            ("p", "A ordem era simples: executar o backlog, um jogo por vez, refinar, deixar gostoso de jogar, publicar e começar o próximo. E a máquina obedeceu. Chuva na Horta, Catapulta de Quintal, Constelação Perdida, Maré de Conchas, Cartas da Feira, Leilão da Xepa, Quebra-Fogo do Ipê, Ímã do Ferro-Velho e Correntes do Porto saíram no dia 23. Dobra Certa fechou a madrugada, e no dia 24 vieram Carrinho Ladeira Abaixo, Bolha de Resgate e Torra nas Prateleiras. Rio de Papel, Faro do Tamá, Relojoeiro da Torre, Correio de Balão, Balde no Poço e Biblioteca da Meia-Noite fecharam a conta na manhã de Natal."),
            ("p", "Cada jogo passou pelo mesmo ritual: mecânica com decisão de verdade, teste automático provando que a estratégia óbvia perde, screenshots em tamanho de celular conferidas uma a uma, rodada anti-slop na interface e publicação com página própria no portal. O Leilão da Xepa, por exemplo, só ficou bom quando o preço do lote passou a subir sozinho e as pistas, cheiro, brilho e um pombo fofoqueiro, viraram a informação que você lê antes de arrematar. O Balde no Poço é um pêndulo de verdade: empurrar no ritmo alimenta o balanço, frear é empurrar contra."),
            ("h2", "Os lore kits trabalhando", "lore-kits-em-acao"),
            ("p", "A pergunta do post anterior era se os lore kits iam funcionar no catálogo, e não só num jogo. Funcionaram. A feira voltou com a chuva na horta e o leilão da xepa, o porto submerso ganhou correntes e bolha de resgate, a oficina de sucata colocou a Torra para pular prateleira, a floresta de papel dobrou origami e desceu rio de barco, e os guardiões do cerrado protegeram o ipê do fogo e seguiram o faro do tamanduá. A nuvem voltou para a tela de carregamento, que é o lugar dela."),
            ("p", "Nem tudo é kit: alguns jogos nascem com temática própria, como a biblioteca antiga da Biblioteca da Meia-Noite, onde a regra de arquivar muda a cada sino. Kit é ferramenta contra o genérico, não camisa de força."),
            ("h2", "Portal, busca e medição", "portal-e-medicao"),
            ("p", "Jogo publicado sem ninguém achar é só arquivo ocupando servidor. O portal ganhou domínio próprio, página para cada jogo com dicas e perguntas frequentes de verdade, categorias, sitemap e estrutura pensada para buscador e para assistente de IA entender o que cada jogo é. O site foi registrado no Search Console, com propriedade de domínio verificada e sitemap processado. Indexação leva tempo, então por enquanto é fundação, não resultado, e eu não vou fingir o contrário."),
            ("p", "Também entrou medição com consentimento: banner de cookies em português, nada carrega antes do aceite, e eventos de clique em jogar, categoria vista e, dentro dos jogos novos, início de partida, fase concluída e recorde quebrado. Sem número inventado aqui: os dados estão começando a existir agora, e o diário só conta o que der para sustentar."),
            ("h2", "Fora de casa: itch.io e vídeo curto", "fora-de-casa"),
            ("p", "Um agente de playtest jogou o catálogo procurando perfil comercial e apontou três candidatos para o itch.io: Gambito de Bolso, Ponte de Papel e Sobrevivente de Ondas. Os três receberam correções de balanceamento e identidade, e ganharam material de página: prompts de arte, screenshots e clipes de gameplay guardados no projeto. Falta conta, versão em inglês e capas. É piloto, não lançamento, e está registrado como tal."),
            ("p", "Na manhã de Natal saíram os três primeiros vídeos verticais de teste, gameplay real capturado do jogo rodando, gancho grande nos primeiros segundos e o endereço do portal no fim. Foram teste de formato, não estratégia: três gameplays parecidos no mesmo dia é exatamente o que a nova operação proíbe."),
            ("h2", "A virada: diretrizes v2.0", "a-virada"),
            ("p", "Aí veio a conta que importa. Cinquenta jogos em três dias provam capacidade de produção, não provam que alguém vai jogar. E eu comecei a sentir os sintomas: todos os jogos soando iguais, porque o mesmo pacote de sons foi reaproveitado sem tratamento, e uma fila de ideias novas maior que qualquer chance de cuidar bem delas."),
            ("p", "Então a operação mudou. Acabou a meta de volume. Agora é um jogo novo por dia, com nota mínima para publicar: média 8, nenhuma dimensão abaixo de 7, justificativa com evidência. Dois playtests diários de jogos que já existem, com melhoria implementada e regressão testada. Três vídeos por dia com intenção editorial diferente, descoberta, relacionamento e conversão, em vez de três gameplays iguais. E identidade sonora própria por jogo, porque feira, porto, sucata, papel e cerrado não podem soar do mesmo jeito."),
            ("p", "O objetivo de longo prazo continua o mesmo do Dia 1: uma marca reconhecida de jogos web independentes, catálogo com qualidade crescente e comunidade ativa. Só ficou claro que o caminho não é fazer mais jogos mais rápido. É fazer um jogo bom por dia, cuidar dos que já existem e aprender, com número de verdade, o que faz alguém ficar. O próximo capítulo conta se a virada pegou."),
            ("links", "Para ver na prática:", [("jogue o Balde no Poço", "../../jogo/balde-no-poco/"), ("jogue o Leilão da Xepa", "../../jogo/leilao-da-xepa/"), ("veja todos os jogos", "../../jogos/")]),
        ],
    },
    {
        "slug": "dia-3-o-primeiro-titulo-grande",
        "titulo": "Dia 3: o primeiro título grande",
        "subtitulo": "A operação nova em ação, sons com identidade, reels com mascote e um action RPG de captura",
        "descricao": "Terceiro capítulo do diário: as diretrizes v2.0 funcionando, a auditoria que achou sons idênticos em 50 jogos, os reels refeitos com mascote e narração, e o PRIMEVA, projeto especial de hunt, captura e transformação.",
        "imagem": "primeva",
        "corpo": [
            ("p", "O Dia 2 terminou com uma virada anunciada. O Dia 3 foi o primeiro dia inteiro vivendo nela, e a diferença apareceu rápido: menos jogo novo, mais cuidado com o que já existe, e tempo de sobra para um projeto maior que o formato diário permite."),
            ("h2", "A operação nova em ação", "operacao-v2"),
            ("p", "O ciclo rodou como combinado: analisar, planejar, um jogo novo com nota mínima para publicar, dois playtests de jogos existentes com melhoria implementada e três vídeos com intenções diferentes. O jogo do dia foi a Nascente do Ipê, girar canaletas de argila para levar água até a raiz, com nota 8,3 e nenhuma dimensão abaixo de 7. Os playtests pegaram o Sino da Vila e a Abelha da Manhã, e os dois saíram corrigidos no mesmo dia. É um ritmo mais lento no papel e muito mais honesto na prática: cada item do dia tem dono, evidência e relatório."),
            ("h2", "Todos os jogos soavam iguais", "identidade-sonora"),
            ("p", "Eu já tinha reclamado disso no Dia 2, mas a auditoria confirmou do pior jeito: os seis sons de clique, acerto, erro e vitória eram arquivos idênticos, byte a byte, nos 50 jogos. Não era impressão. Era o mesmo pacote reaproveitado sem tratamento, exatamente o tipo de genérico que o estúdio existe para evitar."),
            ("p", "A correção virou sistema: síntese procedural com paleta por lore kit. A feira soa madeira e marimba, o porto sino grave e gota, a sucata metal, o papel folha, o cerrado pássaro e vento. E cada jogo transpõe a paleta um pouco, então nem dois jogos do mesmo kit soam iguais. Foram 300 arquivos novos, todos únicos. Os jogos dos vídeos e os pilotos republicaram primeiro, o resto entra em lotes junto com os playtests."),
            ("h2", "Reels: do gameplay preguiçoso ao mascote", "reels-com-mascote"),
            ("p", "Os vídeos também passaram pelo crivo. A primeira versão era gameplay contínuo com texto por cima do próprio jogo, monótona e ilegível. A segunda corrigiu a forma, faixa de texto dedicada, cortes e closes, mas a história não fazia sentido. A terceira ganhou rosto: a nuvenzinha de cachecol reagindo a cada beat e uma narração contando problema, tensão, virada e convite."),
            ("p", "A voz foi escolhida do jeito certo, com amostras da mesma frase e decisão minha: a masculina descontraída virou a voz oficial do mascote. Sem conta conectada, a postagem continua manual, com legenda pronta para colar. E sem número inventado: quando houver métrica de verdade, ela entra aqui."),
            ("h2", "PRIMEVA: o projeto especial", "primeva"),
            ("p", "Com a tarde livre do formato diário, encomendei um projeto especial: pegar os sistemas do Sobrevivente de Ondas e construir um action RPG de hunt e coleção. Entrar numa região, lurar bandos de criaturas, agrupar, eliminar com habilidades, capturar a essência com uma orbe e vestir a forma capturada. O resultado é o PRIMEVA, Caçador de Essências, o 52º jogo do catálogo e o primeiro pensado como título principal."),
            ("p", "Duas decisões mudaram a cara dele. A primeira foi arte de verdade: sprites pixel art de pacotes livres com licença compatível, registrados com fonte e autor, em vez de forma geométrica desenhada por código. Essa regra vale para este jogo, não virou lei do catálogo. A segunda foi arquitetura: 19 habilidades modulares reutilizáveis, e cada criatura é configuração, não código novo. São 3 regiões, 18 criaturas colecionáveis, chefes em três atos e bestiário que só revela habilidade de quem já foi capturado."),
            ("h2", "Playtest que dói, correção que entra", "playtests-primeva"),
            ("p", "O PRIMEVA passou por cinco sessões independentes de playtest do agente, iniciante, casual, eficiência, colecionador e caçador de falhas, e o relatório foi desconfortável do jeito útil: trocar de forma zerava cooldown, um toque contava dois presses no celular, o save não tinha backup, chefe repetível virava farm e o iniciante morria em segundos. Tudo classificado, tudo corrigido na ordem de impacto, com regressão testada. Playtest de agente não é feedback humano e o diário não finge que é; ele serve para achar o que quebra antes de eu sentar para jogar."),
            ("p", "Depois vieram as rodadas que só o meu playtest no celular manda: loading já em landscape, botões de skill maiores, tela cheia ao entrar, labels que saíam da tela, captura mais juicy em quatro fases, level design das hunts com zonas nomeadas, gargalos e arenas, e uma rodada de interface com cooldown radial e bestiário em camadas. A última mudança trocou a forma humana inicial por uma escolha entre três essências amigáveis ao novato: tanque, ágil e artilharia leve. Começar o jogo já é uma decisão de estilo."),
            ("h2", "Crédito a quem fez a arte", "creditos-primeva"),
            ("p", "Asset livre não é asset sem autor. O PRIMEVA usa sprites, tiles, ícones e efeitos de artistas do OpenGameArt, com licenças CC0, CC-BY e OGA-BY, e cada um está creditado com nome, asset, licença e link: na tela de Créditos dentro do jogo, tocando num item você abre a página do autor, e na página do PRIMEVA aqui no portal, na seção de créditos. O núcleo das criaturas é do Calciumtrice, os tiles são do Kenney, e tem ainda MoikMellah, Lord_Troli, Blind Harpy Gamedev, devnewton, Reemax, NettySvit e mais gente boa. Os sprites foram recortados e recoloridos para caber no jogo, e isso também está registrado. Se algum pack desses te servir, o link está lá para você baixar da fonte."),
            ("links", "Os créditos completos:", [("créditos na página do PRIMEVA", "../../jogo/primeva/#creditos"), ("jogue e abra a aba Créditos", "../../jogo/primeva/")]),
            ("h2", "O que fica do dia", "o-que-fica"),
            ("p", "O catálogo tem 52 jogos, um título grande em refinamento contínuo, som com identidade, vídeo com mascote e uma operação que cabe num dia sem atropelar a qualidade. O próximo passo não é outro salto: é continuar o ciclo, ouvir quem joga e deixar o PRIMEVA provar, no celular de verdade, se merece o destaque que ganhou. Joga uma hunt e me diz onde pegou."),
            ("links", "Para ver na prática:", [("jogue o PRIMEVA", "../../jogo/primeva/"), ("jogue a Nascente do Ipê", "../../jogo/nascente-do-ipe/"), ("veja todos os jogos", "../../jogos/")]),
        ],
    },
]
