# bak.py klasor en sutun T...: kareleri tek sayfada göster
import sys; from PIL import Image,ImageDraw
k,w,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); import os
F=[f'{float(t):.3f}' for t in sys.argv[4:]] or sorted(f[:-4] for f in os.listdir(k) if f.endswith('.png')); S=[]
for t in F: im=Image.open(f'{k}/{t}.png').convert('RGB'); im=im.resize((w,round(w*im.height/im.width))); ImageDraw.Draw(im).text((6,4),t,fill='white'); S.append(im)
h=S[0].height; M=Image.new('RGB',(w*n,h*((len(S)+n-1)//n)))
for i,s in enumerate(S): M.paste(s,(i%n*w,i//n*h))
M.save('r/bak.jpg',quality=88)
