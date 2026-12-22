# Nuvem Voadora Games

Portal de jogos da Nuvem Voadora Studios: vitrine com os jogos do
estúdio, listagens por categoria, página interna para cada jogo com o
jogo jogável dentro da página e o Diário do estúdio. Site estático puro (HTML/CSS/JS), sem build step, pronto para
GitHub Pages e para o domínio `nuvemvoadoragames.com.br`.

## Estrutura

- `index.html` — home: hero, destaques, vitrine completa com busca por
  nome e filtro por categoria, seção sobre o estúdio.
- `jogos/index.html` — listagem indexável de todos os jogos, com busca e
  filtro; `jogos/<categoria>/index.html` — listagem de cada categoria
  (corrida, puzzle, idle, ação, estratégia, habilidade, ritmo, coleção,
  reflexo), com texto próprio e ItemList.
- `jogo/<slug>/index.html` — página interna de cada jogo: descrição,
  como joga, área jogável com botão de tela cheia, dicas, perguntas
  frequentes (schema FAQPage), relacionados e breadcrumb
  Início > Jogos > Categoria > Nome.
- `jogos/<slug>/index.html` — redirect noindex da URL antiga do jogo
  para `/jogo/<slug>/` (meta refresh + canonical), preservando links
  já compartilhados sem duplicar conteúdo indexável.
- `diario/index.html` + `diario/<slug>/index.html` — Diário do estúdio
  (blog de bastidores, schema Article) e `diario/feed.xml` (RSS).
- `assets/portal.css` e `assets/portal.js` — estilo e comportamento
  compartilhados (mesma identidade visual do site do estúdio: céu azul,
  cards polaroid com fita, botões laranja).
- `sitemap.xml`, `robots.txt`, `llms.txt` — SEO e GEO (ver abaixo).
- `tools/gerar.py` — gerador das páginas. Ao entrar jogo novo, adicione
  uma entrada na lista `JOGOS`, o guia dele em `tools/conteudo.py`
  (dicas + FAQ; categorias e posts do Diário também moram lá) e rode
  `python3 tools/gerar.py`.
- `tools/validar.py` — checagens automáticas (links internos, JSON-LD,
  canonical/title/description únicos, sitemap, emojis).

As thumbs são referenciadas pela URL já publicada no site do estúdio
(`https://son-goku-dev.github.io/nuvem-voadora-studios/assets/<slug>.jpg`),
então este repositório é só texto: nenhum binário para subir.

## Jogo jogável na página: iframe com fachada click-to-play

Decisão: **iframe**, não web component.

- Cada jogo Godot já é uma página completa e própria
  (`https://son-goku-dev.github.io/<slug>/`), com canvas, wasm e áudio.
  O iframe embute essa página como está, isolando CSS/JS do portal e
  evitando conflito de foco e teclado.
- Web component exigiria reescrever o loader do Godot dentro do portal
  (inicialização do motor, caminho dos arquivos, áudio) sem ganho real:
  o isolamento que o shadow DOM daria, o iframe já dá de graça.
- A página interna existe por SEO: título, descrição, como joga e
  relacionados ficam em HTML textual fora do iframe, indexável.

Implementação: fachada click-to-play (thumb + botão "Jogar agora"). O
iframe só é injetado no clique, então os ~10 MB de wasm do jogo não
baixam antes da hora e o áudio nasce de um gesto do usuário, como os
navegadores exigem. A moldura tem proporção de celular (largura máxima
de 430px, `aspect-ratio: 9/16`), com botão de tela cheia e link para
abrir o jogo em nova aba como alternativa.

## SEO, schemas e GEO

Domínio final já assumido em tudo: `https://nuvemvoadoragames.com.br`.

- Canonical, title e meta description únicos por página; `lang="pt-BR"`,
  meta robots, OpenGraph e Twitter Card completos (imagem = thumb do jogo).
- JSON-LD: home com `WebSite` + `Organization` (Nuvem Voadora Studios,
  `sameAs` para o portfólio e o GitHub) + `ItemList` dos jogos;
  listagens com `ItemList` + `BreadcrumbList`; página de jogo com
  `VideoGame` (gênero, plataformas Web/Android, oferta gratuita em BRL,
  autor) + `BreadcrumbList` + `FAQPage`; posts do Diário com `Article`
  + `BreadcrumbList`. Sem `aggregateRating`: nada de nota inventada.
- `sitemap.xml` só com URLs indexáveis (home, listagens, categorias,
  jogos em `/jogo/`, Diário e posts; redirects antigos fora);
  `robots.txt` liberando tudo e apontando o sitemap.
- `llms.txt` (GEO): resumo factual do portal e do experimento anti-slop,
  com jogos, categorias e posts do Diário e suas URLs, para crawlers
  de IA citarem.
- HTML semântico, alt descritivo, headings em ordem e links internos
  relativos, que funcionam tanto no `github.io` quanto no domínio final.

## Analytics (GTM)

Google Tag Manager, container **`GTM-NF4V6H4D`**, instalado pelo gerador
em todas as páginas (loader no `head` + `noscript` no `body`), com
consentimento LGPD: banner discreto no rodapé, o container só baixa
depois do aceite, escolha salva em `localStorage` na chave
`nv-consentimento-analytics` e link "Privacidade e cookies" no rodapé
para rever a escolha. Recusar não carrega nada; o `noscript` padrão só
dispara em navegador sem JavaScript, onde o banner não roda. O mesmo
container e a mesma chave valem para a casca dos jogos (template
`publish_web.py`); nos `github.io` a escolha é compartilhada entre os
jogos, no domínio do portal é separada.

Eventos no `dataLayer` (além do page view do próprio container):

- `jogar_clique` — clique em Jogar, com `jogo_slug`, `jogo_nome` e
  `origem` (`card`, `fachada`, `fachada-tela-cheia` ou `nova-aba`).
- `categoria_vista` — listagem de categoria aberta ou filtro aplicado,
  com `categoria`/`categoria_nome` e `origem` (`listagem` ou `filtro`).
- Nos jogos, via `window.nuvemEvento` / `scripts/analytics.gd` do
  template: `game_start`, `level_complete`, `game_over`,
  `record_broken` (a casca inclui `jogo_slug`).

O validador exige snippet, banner e eventos em toda página indexável.

## Publicar e ligar o domínio

1. Publique esta pasta num repositório público e ative GitHub Pages
   (Settings > Pages > Deploy from a branch, `main`, `/ (root)`).
   Confira o site no endereço `github.io` primeiro.
2. **Só depois** de o DNS estar pronto, crie o arquivo `CNAME` na raiz
   com uma linha: `nuvemvoadoragames.com.br`. Ele não está no repo de
   propósito: com CNAME e sem DNS, o endereço `github.io` redireciona
   para um domínio que ainda não responde.
3. DNS no provedor do domínio (conforme a documentação do GitHub Pages):
   - Domínio raiz: registros `A` para `185.199.108.153`,
     `185.199.109.153`, `185.199.110.153` e `185.199.111.153`
     (e, se quiser IPv6, `AAAA` para `2606:50c0:8000::153`,
     `2606:50c0:8001::153`, `2606:50c0:8002::153`, `2606:50c0:8003::153`).
   - `www`: registro `CNAME` apontando para `son-goku-dev.github.io`.
4. Em Settings > Pages, informe o domínio personalizado e aguarde a
   verificação de DNS. Quando liberar, ative **Enforce HTTPS**.

## Limitações conhecidas

- As thumbs moram no repositório do site do estúdio; se ele sair do ar
  ou mudar de endereço, as imagens do portal quebram. Migrar as thumbs
  para cá é um passo futuro simples.
- O jogo embutido carrega do `github.io` de cada jogo; o domínio do
  portal não muda isso (e nem precisa: o iframe aponta para a URL
  pública de cada jogo).
- Busca e filtro são client-side sobre os cards da home e da listagem;
  com esse tamanho de catálogo é mais que suficiente, sem backend.
