#!/usr/bin/env python3
"""Valida o portal gerado: estrutura de URLs, links, JSON-LD e SEO básico.

Estrutura esperada:
- home em /
- listagem geral em /jogos/ e categorias em /jogos/<categoria>/
- página de cada jogo em /jogo/<slug>/ (com FAQPage)
- redirect noindex em /jogos/<slug>/ (URL antiga)
- diário em /diario/ + posts em /diario/<slug>/ (Article) + feed.xml
- redirect noindex em /diario/<slug-antigo>/ para o post que fundiu os antigos
Contagens derivadas dos diretórios gerados, sem número fixo de jogos.
"""
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMINIO = "https://nuvemvoadoragames.com.br"
GTM_ID = "GTM-NF4V6H4D"
erros = []


def erro(msg):
    erros.append(msg)


def subdirs(*partes):
    caminho = os.path.join(RAIZ, *partes)
    if not os.path.isdir(caminho):
        return []
    return sorted(
        d for d in os.listdir(caminho)
        if os.path.isfile(os.path.join(caminho, d, "index.html"))
    )


sys.path.insert(0, os.path.join(RAIZ, "tools"))
from conteudo import POSTS, REDIRECTS_POSTS  # noqa: E402

slugs = subdirs("jogo")
categorias = [d for d in subdirs("jogos") if d not in slugs]
posts = [post["slug"] for post in POSTS]
redirects_posts = REDIRECTS_POSTS

if len(slugs) < 21:
    erro(f"esperava pelo menos 21 jogos, achei {len(slugs)}")
if not categorias:
    erro("nenhuma página de categoria em /jogos/<categoria>/")
if len(posts) < 3:
    erro(f"esperava pelo menos 3 posts no diário, achei {len(posts)}")

# Páginas indexáveis: caminho relativo -> canonical esperada
indexaveis = {"index.html": DOMINIO + "/"}
indexaveis["jogos/index.html"] = DOMINIO + "/jogos/"
for cat in categorias:
    indexaveis[f"jogos/{cat}/index.html"] = f"{DOMINIO}/jogos/{cat}/"
for slug in slugs:
    indexaveis[f"jogo/{slug}/index.html"] = f"{DOMINIO}/jogo/{slug}/"
indexaveis["diario/index.html"] = DOMINIO + "/diario/"
for post in posts:
    indexaveis[f"diario/{post}/index.html"] = f"{DOMINIO}/diario/{post}/"

titulos, descricoes, canonicas = {}, {}, {}
emoji_re = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF\uFE0F]"
)


def checar_links(rel, caminho, texto):
    base = os.path.dirname(caminho)
    for href in re.findall(r'(?:href|src)="([^"]+)"', texto):
        if href.startswith(("http://", "https://", "data:", "mailto:", "#")):
            continue
        alvo = href.split("#")[0].split("?")[0]
        if not alvo:
            continue
        destino = os.path.normpath(os.path.join(base, alvo))
        if alvo.endswith("/"):
            destino = os.path.join(destino, "index.html")
        if not os.path.isfile(destino):
            erro(f"link interno quebrado em {rel}: {href}")


def tipos_jsonld(rel, texto):
    tipos = []
    for bloco in re.findall(r'<script type="application/ld\+json">(.*?)</script>', texto, re.S):
        try:
            dados = json.loads(bloco)
            tipos.append(dados.get("@type", "?"))
        except json.JSONDecodeError as e:
            erro(f"JSON-LD inválido em {rel}: {e}")
    return tipos


for rel, esperada in indexaveis.items():
    caminho = os.path.join(RAIZ, rel)
    if not os.path.isfile(caminho):
        erro(f"página faltando: {rel}")
        continue
    texto = open(caminho, encoding="utf-8").read()

    if emoji_re.search(texto):
        erro(f"emoji encontrado em {rel}")
    if 'lang="pt-BR"' not in texto:
        erro(f"sem lang pt-BR em {rel}")
    if "noindex" in texto:
        erro(f"página indexável com noindex: {rel}")

    # GTM com consentimento: loader gated, noscript, banner e rever escolha.
    if GTM_ID not in texto:
        erro(f"sem container GTM {GTM_ID} em {rel}")
    if "googletagmanager.com/gtm.js?id=" not in texto:
        erro(f"sem loader do GTM em {rel}")
    if f"googletagmanager.com/ns.html?id={GTM_ID}" not in texto:
        erro(f"sem noscript do GTM em {rel}")
    if "nv-consentimento" not in texto or "nv-consentimento-analytics" not in texto:
        erro(f"sem banner/chave de consentimento LGPD em {rel}")
    if "data-rever-consentimento" not in texto:
        erro(f"sem link para rever consentimento em {rel}")
    if "window.nuvemEvento" not in texto:
        erro(f"sem ponte nuvemEvento em {rel}")
    if 'data-jogar-clique' not in texto and rel in ("index.html", "jogos/index.html"):
        erro(f"sem botões Jogar instrumentados em {rel}")

    m = re.search(r"<title>(.*?)</title>", texto, re.S)
    titulo = m.group(1).strip() if m else ""
    if not titulo:
        erro(f"sem title em {rel}")
    elif titulo in titulos:
        erro(f"title repetido: {titulo!r} em {rel} e {titulos[titulo]}")
    titulos[titulo] = rel

    m = re.search(r'<meta name="description" content="(.*?)"', texto, re.S)
    desc = m.group(1).strip() if m else ""
    if not desc:
        erro(f"sem meta description em {rel}")
    elif desc in descricoes:
        erro(f"description repetida em {rel} e {descricoes[desc]}")
    descricoes[desc] = rel

    m = re.search(r'<link rel="canonical" href="(.*?)"', texto)
    canonica = m.group(1) if m else ""
    if canonica != esperada:
        erro(f"canonical errada em {rel}: {canonica!r} (esperada {esperada!r})")
    if canonica in canonicas:
        erro(f"canonical repetida: {canonica}")
    canonicas[canonica] = rel

    tipos = tipos_jsonld(rel, texto)
    if rel.startswith("jogo/"):
        for tipo in ("VideoGame", "BreadcrumbList", "FAQPage"):
            if tipo not in tipos:
                erro(f"sem schema {tipo} em {rel}")
        if "Dicas para ir mais longe" not in texto:
            erro(f"sem seção de dicas em {rel}")
        if "Perguntas frequentes" not in texto:
            erro(f"sem seção de FAQ em {rel}")
        if "data-jogar-tela-cheia" not in texto:
            erro(f"sem botão Jogar em tela cheia em {rel}")
        if "data-jogo-slug=" not in texto:
            erro(f"sem slug instrumentado para jogar_clique em {rel}")
    if rel == "jogos/index.html" or (rel.startswith("jogos/") and rel != "jogos/index.html"):
        for tipo in ("ItemList", "BreadcrumbList"):
            if tipo not in tipos:
                erro(f"sem schema {tipo} em {rel}")
    if rel.startswith("jogos/") and rel != "jogos/index.html":
        if "data-categoria-vista=" not in texto:
            erro(f"sem categoria instrumentada para categoria_vista em {rel}")
    if rel.startswith("diario/") and rel != "diario/index.html":
        for tipo in ("Article", "BreadcrumbList"):
            if tipo not in tipos:
                erro(f"sem schema {tipo} em {rel}")

    # Nenhum link interno pode apontar para a URL antiga do jogo.
    for slug in slugs:
        if re.search(rf'href="[^"]*jogos/{slug}/"', texto):
            erro(f"link para URL antiga /jogos/{slug}/ em {rel}")

    for slug_antigo in redirects_posts:
        if re.search(rf'href="[^"]*diario/{slug_antigo}/"', texto):
            erro(f"link para post antigo /diario/{slug_antigo}/ em {rel}")

    checar_links(rel, caminho, texto)

# Redirects das URLs antigas: noindex, refresh e canonical para /jogo/<slug>/
for slug in slugs:
    rel = f"jogos/{slug}/index.html"
    caminho = os.path.join(RAIZ, rel)
    if not os.path.isfile(caminho):
        erro(f"redirect antigo faltando: {rel}")
        continue
    texto = open(caminho, encoding="utf-8").read()
    if "noindex" not in texto:
        erro(f"redirect sem noindex: {rel}")
    if f'content="0; url=../../jogo/{slug}/"' not in texto:
        erro(f"redirect sem meta refresh para /jogo/{slug}/: {rel}")
    if f'<link rel="canonical" href="{DOMINIO}/jogo/{slug}/">' not in texto:
        erro(f"redirect sem canonical para a nova URL: {rel}")
    checar_links(rel, caminho, texto)

# Redirects dos posts fundidos: noindex, refresh com âncora e canonical do post novo.
for slug_antigo, (ancora, _titulo) in redirects_posts.items():
    rel = f"diario/{slug_antigo}/index.html"
    caminho = os.path.join(RAIZ, rel)
    if not os.path.isfile(caminho):
        erro(f"redirect de post antigo faltando: {rel}")
        continue
    texto = open(caminho, encoding="utf-8").read()
    if "noindex" not in texto:
        erro(f"redirect de post sem noindex: {rel}")
    if f'content="0; url=../dia-1-nasceu-um-estudio/#{ancora}"' not in texto:
        erro(f"redirect de post sem meta refresh para o Dia 1: {rel}")
    if f'<link rel="canonical" href="{DOMINIO}/diario/dia-1-nasceu-um-estudio/">' not in texto:
        erro(f"redirect de post sem canonical para o Dia 1: {rel}")
    checar_links(rel, caminho, texto)

# Sitemap: exatamente as URLs indexáveis novas.
try:
    arvore = ET.parse(os.path.join(RAIZ, "sitemap.xml"))
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [e.text for e in arvore.getroot().findall(".//sm:loc", ns)]
    esperadas = set(indexaveis.values())
    if set(locs) != esperadas:
        faltando = sorted(esperadas - set(locs))
        sobrando = sorted(set(locs) - esperadas)
        if faltando:
            erro(f"sitemap sem URLs: {faltando}")
        if sobrando:
            erro(f"sitemap com URLs inesperadas (antigas?): {sobrando}")
    if len(locs) != len(set(locs)):
        erro("sitemap com URL repetida")
except Exception as e:  # noqa: BLE001
    erro(f"sitemap ilegível: {e}")

# Feed do diário
feed = os.path.join(RAIZ, "diario", "feed.xml")
if not os.path.isfile(feed):
    erro("diario/feed.xml faltando")
else:
    try:
        raiz_feed = ET.parse(feed).getroot()
        itens = raiz_feed.findall(".//item")
        if len(itens) != len(posts):
            erro(f"feed com {len(itens)} itens, esperava {len(posts)}")
    except Exception as e:  # noqa: BLE001
        erro(f"feed ilegível: {e}")

for nome in ("robots.txt", "llms.txt", "assets/portal.css", "assets/portal.js"):
    if not os.path.isfile(os.path.join(RAIZ, nome)):
        erro(f"arquivo faltando: {nome}")

portal_js = open(os.path.join(RAIZ, "assets", "portal.js"), encoding="utf-8").read()
for evento in ("jogar_clique", "categoria_vista"):
    if evento not in portal_js:
        erro(f"assets/portal.js sem evento {evento}")
portal_css = open(os.path.join(RAIZ, "assets", "portal.css"), encoding="utf-8").read()
if ".nv-consentimento" not in portal_css:
    erro("assets/portal.css sem estilo do banner de consentimento")

robots = open(os.path.join(RAIZ, "robots.txt"), encoding="utf-8").read()
if f"Sitemap: {DOMINIO}/sitemap.xml" not in robots:
    erro("robots.txt sem apontar o sitemap do domínio final")

llms = open(os.path.join(RAIZ, "llms.txt"), encoding="utf-8").read()
for slug in slugs:
    if f"{DOMINIO}/jogo/{slug}/" not in llms:
        erro(f"llms.txt sem o jogo {slug} na URL nova")
    if f"{DOMINIO}/jogos/{slug}/" in llms:
        erro(f"llms.txt ainda com URL antiga do jogo {slug}")
for cat in categorias:
    if f"{DOMINIO}/jogos/{cat}/" not in llms:
        erro(f"llms.txt sem a categoria {cat}")
for post in posts:
    if f"{DOMINIO}/diario/{post}/" not in llms:
        erro(f"llms.txt sem o post {post}")
for slug_antigo in redirects_posts:
    if f"{DOMINIO}/diario/{slug_antigo}/" in llms:
        erro(f"llms.txt ainda com post antigo {slug_antigo}")

cname = os.path.join(RAIZ, "CNAME")
if not os.path.exists(cname) or open(cname, encoding="utf-8").read().strip() != "nuvemvoadoragames.com.br":
    erro("CNAME ausente ou diferente de nuvemvoadoragames.com.br")

if erros:
    print(f"FALHOU com {len(erros)} problema(s):")
    for e in erros:
        print(" -", e)
    sys.exit(1)
print(f"OK: home + listagem + {len(categorias)} categorias + {len(slugs)} jogos em /jogo/ "
      f"+ {len(slugs)} redirects noindex + diário com {len(posts)} posts "
      f"+ {len(redirects_posts)} redirects de posts e feed; "
      "links internos, JSON-LD (VideoGame/FAQPage/Article/ItemList), "
      "canonical/title/description únicos, sitemap só com URLs novas, sem emojis.")
