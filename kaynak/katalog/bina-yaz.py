from PIL import Image
import json,re
from html import escape
R='/home/claude/web-vitrudio-site/'; C=R+'img/katalog/'
for ad,w in(('bina',1900),('bina-dar',1000)):
    a=Image.open(f'/tmp/s/{ad}.png').convert('RGBA'); a=a.resize((w,round(w*a.height/a.width)),Image.LANCZOS); a.save(C+ad+'.webp',quality=82,method=6); print(ad,a.size)
a=Image.open('/tmp/s/bina.png').convert('RGBA'); z=Image.new('RGB',(1200,630),'#F8F4EC'); h=600; b=a.resize((round(h*a.width/a.height),h),Image.LANCZOS); z.paste(b,((1200-b.width)//2,30),b); z.save(C+'paylas.jpg',quality=88)

# ana sayfadaki binada her dükkân kendi sayfasına açılır: bağlantılar index.html'e, yerleri katalog-ana.css'e yazılır
K=json.load(open('/tmp/s/bina.json')); kural=lambda L:"".join(f".kt-ana-bina a:nth-of-type({i+1}){{left:{x}%;top:{y}%;width:{w}%;height:{h}%}}\n" for i,(_,_,x,y,w,h) in enumerate(L))
p=R+'katalog-ana.css'; s=open(p,encoding='utf-8').read().split('/* bina-yaz.py yazar */')[0]
open(p,'w',encoding='utf-8').write(s+'/* bina-yaz.py yazar */\n'+kural(K['bina'])+'@media(max-width:760px){\n'+kural(K['bina-dar'])+'}\n')
p=R+'index.html'; s=open(p,encoding='utf-8').read()
s=re.sub(r'(<div class="kt-ana-bina"><picture>.*?</picture>).*?</div>',lambda m:m.group(1)+"".join(f'<a href="/katalog/{a}" aria-label="{escape(b)}"></a>' for a,b,*_ in K['bina'])+'</div>',s,flags=re.S)
im=Image.open(C+'bina.webp').size; dar=Image.open(C+'bina-dar.webp').size
s=re.sub(r'(bina-dar\.webp\?v=\d+" width=")\d+(" height=")\d+',rf'\g<1>{dar[0]}\g<2>{dar[1]}',s); s=re.sub(r'(/bina\.webp\?v=\d+" width=")\d+(" height=")\d+',rf'\g<1>{im[0]}\g<2>{im[1]}',s)
open(p,'w',encoding='utf-8').write(s)
