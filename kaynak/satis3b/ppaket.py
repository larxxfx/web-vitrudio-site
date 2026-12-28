"""python ppaket.py proje ad ... | vitrin ad ... | vitrin-d ad ..."""
import sys, os; sys.path[:0]=['/home/claude/is/n2','/home/claude/is/b']
import paket as p, ekranlar as e
R='/home/claude/p2/img/'; C='/home/claude/is/cikti/'
for a in sys.argv[2:]:
    t=sys.argv[1]; f={'proje':f'{C}h3/p-{a}-son.png','vitrin':f'{C}v3s/{a}.png','vitrin-d':f'{C}v3s/{a}-d.png'}[t]; g=f[:-4]+'-net.png'; e.keskin(f).save(g)
    if t=='proje': p.isle(g,f'{R}proje/{a}2',["1680:-b","1120:","640:-k"],84)
    elif t=='vitrin': p.isle(g,f'{R}vitrin2/{a}-3',["2400:-b","1600:","1000:-o"],84)
    else: p.isle(g,f'{R}vitrin2/{a}-3',["1350:-d"],82)
