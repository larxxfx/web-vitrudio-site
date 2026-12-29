"""Örnek sayfanın HTML iskeleti: ad, başlık, tarif, renk, ön yüklenen yazı ve görseller."""
import sys,os
def sayfa(slug,ad,baslik,tarif,renk,govde,css="1",js="1",on="",ek=""):
    h=f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{baslik} · Örnek tasarım | VİTRUDİO</title>
<meta name="robots" content="noindex">
<meta name="description" content="{tarif}">
<meta name="theme-color" content="{renk}">
<link rel="icon" href="/favicon.png" type="image/png">
{on}<link rel="stylesheet" href="/ornek/katalog/ortak.css?v=1">
<link rel="stylesheet" href="/ornek/katalog/{slug}/{slug}.css?v={css}">
<script src="/ornek/katalog/ortak.js?v=2" defer></script>
{ek}<script src="/ornek/katalog/{slug}/{slug}.js?v={js}" defer></script>
</head>
<body data-ornek="{slug}" data-ad="{ad}">
{govde.strip()}
</body>
</html>
'''
    assert '—' not in h, 'uzun tire'
    open(f'/home/claude/web-vitrudio-site/ornek/katalog/{slug}/index.html','w',encoding='utf-8').write(h)
def yaziyukle(*a): return ''.join(f'<link rel="preload" href="/ornek/katalog/yazi/{x}.woff2" as="font" type="font/woff2" crossorigin>\n' for x in a)
