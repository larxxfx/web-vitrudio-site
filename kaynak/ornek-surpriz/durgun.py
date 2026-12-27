"""Hareketsiz büyük görseller: python durgun.py KLASOR ad... (kapalı ve açık hal, 1440 piksel)"""
import sys, importlib
from ortak3b import render
O = sys.argv[1]
for ad in sys.argv[2:]:
    m = importlib.import_module(ad); s, G = m.kur(1440, 48); s.cycles.adaptive_threshold = .02
    for hal, f in (('kapali', 0), ('acik', m.DON + m.AC - 1)): m.poz(G, f); render(f'{O}/{ad}-{hal}.png')
