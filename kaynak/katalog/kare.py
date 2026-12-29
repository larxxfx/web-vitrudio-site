import sys,os; from PIL import Image,ImageDraw
C='/home/claude/web-vitrudio-site/img/katalog/'
for s in sys.argv[1:]:
    p=f'/tmp/v/{s}.png'
    if os.path.exists(p):
        i=Image.open(p).convert('RGB'); i.save(C+s+'.webp',quality=80,method=6); i.resize((800,500),Image.LANCZOS).save(C+s+'-k.webp',quality=78,method=6)
        W=Image.new('RGB',(1200,630)); j=i.resize((1200,750),Image.LANCZOS); W.paste(j.crop((0,0 if s!='maket' else 0,1200,630))); W.save(C+s+'-p.jpg',quality=84,optimize=True,progressive=True)
    for n in(1,2,3):
        t=f'/tmp/v/{s}-t{n}.png'
        if os.path.exists(t): Image.open(t).convert('RGB').save(C+f'{s}-t{n}.webp',quality=78,method=6)
    print(s,sum(os.path.getsize(C+f)//1024 for f in os.listdir(C) if f.startswith(s) and f.endswith('.webp')),'KB')
