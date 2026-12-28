import sys; sys.path[:0]=['/home/claude/is/n2','/home/claude/is/b']
import paket as p, ekranlar as e
for a in sys.argv[1:]:
    f=f'/home/claude/is/cikti/h3/{a}-son.png'; k=e.keskin(f); g=f'/home/claude/is/cikti/h3/{a}-net.png'; k.save(g); p.isle(g,f'/home/claude/p2/img/h2/{a}2',["2400:-b","1600:","800:-k"],84)
