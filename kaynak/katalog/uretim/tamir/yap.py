"""Sprite şeridi, simgeler, index.html üretir."""
import json,sys,os
from sahne_yap import *; import simge as S
H='/home/claude/web-vitrudio-site/ornek/katalog/tamir/'; os.makedirs(H,exist_ok=True)
def kaydet(im,ad): im.save(H+ad,lossless=True,quality=100,method=6)
KAY={'tel':telefon(),'biz':bilgisayar()}; J={}
W=max(sum(p['R'].shape[1]+1 for p in L) for L in KAY.values()); HH=[max(p['R'].shape[0] for p in L) for L in KAY.values()]
A=Image.new('RGBA',(W,sum(HH)+1),O); y=0
for (ad,L),h in zip(KAY.items(),HH):
    x=0; J[ad]=[]
    for p in L:
        hh,ww=p['R'].shape[:2]; A.paste(Image.fromarray(p['R']),(x,y)); J[ad].append([p['ad'],x,y,ww,hh,int(p['x']),int(p['y']),*map(int,p['e']),*map(int,p['d']),int(p['sec'])]); x+=ww+1
    y+=h+1
kaydet(A,'parcalar.webp')
for ad,L in KAY.items(): i=kare(L,'e',bg=None); kaydet(i,ad+'.webp'); print(ad,i.size)
for f,n in((S.i_bozuk,'bozuk'),(S.i_fiyat,'fiyat'),(S.i_sira,'sira'),(S.i_garanti,'garanti'),(S.i_dukkan,'dukkan'),(S.i_cop,'cop'),(S.i_logo,'logo'),(S.a1,'adim1'),(S.a2,'adim2'),(S.a3,'adim3'),(S.a4,'adim4'),(S.a5,'adim5'),(S.vida,'vida')): kaydet(f().i,n+'.webp')
S.imlec().i.save(H+'imlec.png',optimize=True); S.imlec(True).i.save(H+'imlec-tik.png',optimize=True)
d=S.duvar().i; kaydet(d.resize((d.width*2,d.height*2),0),'duvar.webp')
mv=T(64,140,'m'); mv.dit(0,0,64,140,'n',(0,.75)); kaydet(mv.i.resize((128,280),0),'mavi.webp')
g=T(2,2); g.p(0,0,'k').p(1,1,'k'); kaydet(g.i.resize((8,8),0),'golge.webp')
json.dump(J,open('cikti/parca.json','w'))
V=json.load(open('veri.json'))
tl=lambda n:f'{n:,}'.replace(',','.')
YAS=['0-2 yıl','3-5 yıl','Daha eski']
def tablo(c):
    r=''.join(f'<tr><th scope="row">{p["a"]}</th>'+''.join('<td>'+(f'<b>{tl(p["e"][i])}</b><span>{tl(p["o"][i])}</span>' if p.get('o') else f'<b>{tl(p["e"][i])}</b>')+'</td>' for i in range(3))+'</tr>' for p in V[c])
    ad={'tel':'Telefon','biz':'Bilgisayar'}[c]
    return f'<table data-tablo="{c}"><caption>{ad}</caption><thead><tr><td></td>'+''.join(f'<th scope="col">{y}</th>' for y in YAS)+f'</tr></thead><tbody>{r}</tbody></table>'
def pen(id,ad,renk,ic,h='h2'): return f'''<section class="pen {renk}" id="{id}" aria-labelledby="{id}-b"><div class="ust"><div class="sekme"><{h} id="{id}-b" tabindex="-1">{ad}</{h}></div><button type="button" class="tut" aria-label="{ad.strip("?")} penceresini taşı, ok tuşlarıyla"></button><button type="button" class="kapat" aria-label="{ad.strip("?")} penceresini kapat"></button></div><div class="ic">{ic}</div></section>'''
SIM=[('bozuk','bozuk','Neresi bozuk'),('fiyatlar','fiyat','Fiyatlar'),('sira','sira','Sıradaki işler nasıl yürür'),('garanti','garanti','Garanti'),('dukkan','dukkan','Dükkân'),('cop','cop','Eski şarj aletleri')]
nav=''.join(f'<li><a href="#{a}" data-ac="{a}"><img src="{b}.webp" width="64" height="64" alt=""><span>{c}</span></a></li>' for a,b,c in SIM)
M=open('govde.html').read()
def et(c): return ''.join(f'<li><button type="button" class="et" data-c="{c}" data-p="{p["s"]}" aria-pressed="false"><i>{i+1}</i><span>{p["a"]}</span><em></em></button></li>' for i,p in enumerate(V[c]))
bol=dict(x.split('\n',1) for x in M.split('@@')[1:])
bol={k.strip():v.strip() for k,v in bol.items()}
bz=bol['bozuk'].replace('{ET-tel}',et('tel')).replace('{ET-biz}',et('biz'))
fy=bol['fiyatlar'].replace('{T}',tablo('tel')+tablo('biz'))
govde=pen('bozuk','Neresi bozuk?','turuncu',bz,'h1')+pen('fiyatlar','Fiyatlar','mavi',fy)+pen('garanti','Garanti','nane',bol['garanti'])+pen('sira','Sıradaki işler nasıl yürür','turuncu',bol['sira'])+pen('dukkan','Dükkân','mavi',bol['dukkan'])+pen('cop','Eski şarj aletleri','buz',bol['cop'])
html=bol['kabuk'].replace('{NAV}',nav).replace('{PEN}',govde).replace('{VERI}',json.dumps({'parca':V,'sprite':J},ensure_ascii=False,separators=(',',':')))
open(H+'index.html','w').write(html); print('html',len(html)//1024,'KB'); print({f:os.path.getsize(H+f)//1024 for f in os.listdir(H)})
