import sys; from PIL import Image
L=sys.argv[3:]; I=[Image.open(f).convert('RGBA') for f in L]; h=int(sys.argv[2]); I=[i.resize((round(i.width*h/i.height),h),Image.LANCZOS) for i in I]; W=Image.new('RGBA',(sum(i.width for i in I),h),'#cfd9e0'); x=0
for i in I: W.alpha_composite(i,(x,0)); x+=i.width
W.convert('RGB').save(sys.argv[1],quality=93)
