# kare paketleri: [4 bayt başlık uzunluğu][JSON][webp...]
import sys,json,struct,io; from PIL import Image
out=sys.argv[1]; q=int(sys.argv[2]); crop=sys.argv[3]; files=sys.argv[4:]
B=[]
for f in files:
    im=Image.open(f).convert('RGB'); W,H=im.size
    if crop!='-':
        a,b=[float(x) for x in crop.split(',')]; im=im.crop((int(W*a),0,int(W*b),H))
    b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6); B.append(b.getvalue())
h=json.dumps(dict(n=len(B),w=im.width,h=im.height,b=[len(x) for x in B]),separators=(',',':')).encode()
open(out,'wb').write(struct.pack('<I',len(h))+h+b''.join(B)); print(out,len(B),im.size,sum(map(len,B))//1024,'KB')
