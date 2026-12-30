import sys; from PIL import Image
# yan.py çıktı sütun en dosya...
o,s,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=[Image.open(f).convert('RGB') for f in sys.argv[4:]]; L=[i.resize((w,round(w*i.height/i.width)),Image.LANCZOS) for i in L]; h=max(i.height for i in L); S=Image.new('RGB',(s*w,h*-(-len(L)//s)))
for k,i in enumerate(L): S.paste(i,(k%s*w,k//s*h))
S.save(o,quality=88)
