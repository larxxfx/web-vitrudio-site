"""Boya masası ve saç yakın çekimini site boyutlarına çevirir."""
from PIL import Image; import os
R='/root/yeni/kuafor/r/'; D='/home/claude/web-vitrudio-site/ornek/katalog/kuafor/'
def k(i,ad,w,q): i.resize((w,round(w*i.height/i.width)),Image.LANCZOS).save(D+ad+'.webp',quality=q,method=6); print(ad,os.path.getsize(D+ad+'.webp')//1024,'KB')
if os.path.exists(R+'masa.png'): i=Image.open(R+'masa.png').convert('RGB'); k(i,'masa',1600,80); k(i.crop((110,0,1262,1152)),'masa-k',900,78)
if os.path.exists(R+'makro.png'): i=Image.open(R+'makro.png').convert('RGB'); k(i,'makro',1600,76); k(i.crop((560,0,1320,900)),'makro-k',760,74)
