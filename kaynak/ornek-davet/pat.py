# özgün astar deseni: yarım kaydırmalı zeytin dalı
from PIL import Image,ImageDraw,ImageFilter; import math,random
S=4; W,H=700*S//1,900*S//1
im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im)
def leaf(x,y,a,l,w):
    P=[]
    for s in (1,-1):
        r=range(21) if s==1 else range(20,-1,-1)
        for i in r:
            t=i/20; q=w*math.sin(math.pi*t**.8)*s; P.append((x+math.cos(a)*l*t-math.sin(a)*q,y+math.sin(a)*l*t+math.cos(a)*q))
    d.polygon(P,fill=255); d.line([(x+math.cos(a)*l*.12,y+math.sin(a)*l*.12),(x+math.cos(a)*l*.86,y+math.sin(a)*l*.86)],fill=0,width=2*S)
def sprig(cx,cy,fl):
    pts=[]
    for i in range(41):
        t=i/40; pts.append((cx+fl*(math.sin(t*2.6)*60-30)*S,cy+(190-t*380)*S))
    d.line(pts,fill=255,width=4*S,joint='curve')
    for k in range(3,39,5):
        x,y=pts[k]; dx=pts[k+1][0]-pts[k-1][0]; dy=pts[k+1][1]-pts[k-1][1]; b=math.atan2(dy,dx); l=(92-k*.9)*S
        for s in (1,-1): leaf(x,y,b+s*.72,l,l*.17)
        if k in (13,23): 
            a=b+1.5*fl; r=11*S; d.ellipse((x+math.cos(a)*24*S-r,y+math.sin(a)*24*S-r*1.25,x+math.cos(a)*24*S+r,y+math.sin(a)*24*S+r*1.25),fill=255)
    leaf(*pts[40],math.atan2(pts[40][1]-pts[38][1],pts[40][0]-pts[38][0]),60*S,8*S)
for ox in (-W,0,W):
    for oy in (-H,0,H):
        sprig(W*.25+ox,H*.25+oy,1); sprig(W*.75+ox,H*.75+oy,-1)
im.resize((W//S,H//S),Image.LANCZOS).save('pat.png')
