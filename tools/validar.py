#!/usr/bin/env python3
"""Valida o portal gerado: páginas, links internos, JSON-LD, SEO básico."""
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMINIO = "https://nuvemvoadoragames.com.br"
erros = []


def erro(msg):
    erros.append(msg)


paginas = [os.path.join(RAIZ, "index.html")]
jogos_dir = os.path.join(RAIZ, "jogos")
slugs = sorted(os.listdir(jogos_dir)) if os.path.isdir(jogos_dir) else []
for slug in slugs:
    paginas.append(os.path.join(jogos_dir, slug, "index.html"))

if len(slugs) < 21:
    erro(f"esperava pelo menos 21 jogos, achei {len(slugs)}")

titulos, descricoes, canonicas = {}, {}, {}
emoji_re = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF\uFE0F]"
)

for caminho in paginas:
    rel = os.path.relpath(caminho, RAIZ)
    if not os.path.isfile(caminho):
        erro(f"página faltando: {rel}")
        continue
    texto = open(caminho, encoding="utf-8").read()

    if emoji_re.search(texto):
        erro(f"emoji encontrado em {rel}")
    if 'lang="pt-BR"' not in texto:
        erro(f"sem lang pt-BR em {rel}")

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
    esperada = DOMINIO + "/" if rel == "index.html" else f"{DOMINIO}/jogos/{os.path.basename(os.path.dirname(caminho))}/"
    if canonica != esperada:
        erro(f"canonical errada em {rel}: {canonica!r} (esperada {esperada!r})")
    if canonica in canonicas:
        erro(f"canonical repetida: {canonica}")
    canonicas[canonica] = rel

    for bloco in re.findall(r'<script type="application/ld\+json">(.*?)</script>', texto, re.S):
        try:
            json.loads(bloco)
        except json.JSONDecodeError as e:
            erro(f"JSON-LD inválido em {rel}: {e}")

    # Links internos relativos precisam resolver para arquivo existente.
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

# Sitemap: home + uma URL por jogo, no domínio final.
sitemap = os.path.join(RAIZ, "sitemap.xml")
try:
    arvore = ET.parse(sitemap)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [e.text for e in arvore.getroot().findall(".//sm:loc", ns)]
    if len(locs) != len(slugs) + 1:
        erro(f"sitemap com {len(locs)} URLs, esperava {len(slugs) + 1}")
    for loc in locs:
        if not loc.startswith(DOMINIO):
            erro(f"sitemap fora do domínio final: {loc}")
except Exception as e:  # noqa: BLE001
    erro(f"sitemap ilegível: {e}")

for nome in ("robots.txt", "llms.txt", "assets/portal.css", "assets/portal.js"):
    if not os.path.isfile(os.path.join(RAIZ, nome)):
        erro(f"arquivo faltando: {nome}")

robots = open(os.path.join(RAIZ, "robots.txt"), encoding="utf-8").read()
if f"Sitemap: {DOMINIO}/sitemap.xml" not in robots:
    erro("robots.txt sem apontar o sitemap do domínio final")

llms = open(os.path.join(RAIZ, "llms.txt"), encoding="utf-8").read()
for slug in slugs:
    if f"{DOMINIO}/jogos/{slug}/" not in llms:
        erro(f"llms.txt sem o jogo {slug}")

if os.path.exists(os.path.join(RAIZ, "CNAME")):
    erro("CNAME presente antes da hora (fundador configura o domínio depois)")

if erros:
    print(f"FALHOU com {len(erros)} problema(s):")
    for e in erros:
        print(" -", e)
    sys.exit(1)
print(f"OK: home + {len(slugs)} páginas de jogo, links internos, JSON-LD, "
      "canonical/title/description únicos, sitemap com home + jogos, sem emojis.")
