# Nuvem Voadora Games

Portal de jogos da Nuvem Voadora Studios: vitrine com os 21 jogos do
estúdio e página interna para cada jogo, com o jogo jogável dentro da
página. Site estático puro (HTML/CSS/JS), sem build step, pronto para
GitHub Pages e para o domínio `nuvemvoadoragames.com.br`.

## Estrutura

- `index.html` — home: hero, destaques (6 jogos), vitrine completa com
  busca por nome e filtro por categoria, seção sobre o estúdio.
- `jogos/<slug>/index.html` — página interna de cada um dos 21 jogos:
  descrição, como joga, área jogável, relacionados e breadcrumb.
- `assets/portal.css` e `assets/portal.js` — estilo e comportamento
  compartilhados (mesma identidade visual do site do estúdio: céu azul,
  cards polaroid com fita, botões laranja).
- `sitemap.xml`, `robots.txt`, `llms.txt` — SEO e GEO (ver abaixo).
- `tools/gerar.py` — gerador das páginas. Ao entrar jogo novo, adicione
  uma entrada na lista `JOGOS` e rode `python3 tools/gerar.py`.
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
  `sameAs` para o portfólio e o GitHub) + `ItemList` dos 21 jogos;
  página de jogo com `VideoGame` (gênero, plataformas Web/Android,
  oferta gratuita em BRL, autor) + `BreadcrumbList`. Sem
  `aggregateRating`: nada de nota inventada.
- `sitemap.xml` com home + 21 páginas; `robots.txt` liberando tudo e
  apontando o sitemap.
- `llms.txt` (GEO): resumo factual do portal e do experimento anti-slop,
  com a lista dos 21 jogos e suas URLs, para crawlers de IA citarem.
- HTML semântico, alt descritivo, headings em ordem e links internos
  relativos, que funcionam tanto no `github.io` quanto no domínio final.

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
- Busca e filtro são client-side sobre os cards da home; com 21 jogos
  é mais que suficiente, sem índice nem backend.
