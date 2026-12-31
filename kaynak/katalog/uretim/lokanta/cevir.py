"""renderları siteye koyar: python3 cevir.py <küvet klasörü öneki> <tabak öneki>"""
import sys,os,glob
from PIL import Image
K='/home/claude/web-vitrudio-site/ornek/katalog/lokanta/'; k,t=sys.argv[1],sys.argv[2]
AD='kuru nohut kofte bezelye taze dolma sarma pilav bulgur mercimek yayla cacik sutlac bos'.split()
def kay(im,ad,w,h,q): im.resize((w,h),Image.LANCZOS).save(K+ad,quality=q,method=6,alpha_quality=90)
for a in AD:
    p=k+a+'.png'
    if os.path.exists(p): i=Image.open(p).convert('RGB'); kay(i,a+'.webp',680,round(680*i.height/i.width),78); kay(i,a+'-s.webp',400,round(400*i.height/i.width),74)
    p=t+a+'.png'
    if a!='bos' and os.path.exists(p): i=Image.open(p).convert('RGBA'); kay(i,a+'-t.webp',260,260,80)
for a,w,q in(('tepsi',760,82),('tezgah',1000,60),('yakin',1500,76)):
    p='/tmp/lk/e/'+a+'.png'
    if os.path.exists(p):
        i=Image.open(p); i=i if a=='tepsi' else i.convert('RGB'); kay(i,a+'.webp',w,round(w*i.height/i.width),q)
        if a=='yakin': kay(i,'yakin-k.webp',760,round(760*i.height/i.width),74)
print(sum(os.path.getsize(f) for f in glob.glob(K+'*.webp'))//1024,'KB')
