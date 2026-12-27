import math,sys,random
from PIL import Image
def lin(c): c/=255; return c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
def gam(c): c=max(0,min(1,c)); return 255*(12.92*c if c<=.0031308 else 1.055*c**(1/2.4)-.055)
def ok(h):
    r,g,b=[lin(int(h[i:i+2],16)) for i in (1,3,5)]
    l=(.4122214708*r+.5363325363*g+.0514459929*b)**(1/3);m=(.2119034982*r+.6806995451*g+.1073969566*b)**(1/3);s=(.0883024619*r+.2817188376*g+.6299787005*b)**(1/3)
    return (.2104542553*l+.793617785*m-.0040720468*s,1.9779984951*l-2.428592205*m+.4505937099*s,.0259040371*l+.7827717662*m-.808675766*s)
def rgb(q):
    L,a,b=q;l=(L+.3963377774*a+.2158037573*b)**3;m=(L-.1055613458*a-.0638541728*b)**3;s=(L-.0894841775*a-1.291485548*b)**3
    return tuple(gam(x) for x in (4.0767416621*l-3.3077115913*m+.2309699292*s,-1.2684380046*l+2.6097574011*m-.3413193965*s,-.0041960863*l-.7034186147*m+1.707614701*s))
def egri(st,yum=.075,n=20):
    st=[(p,ok(c)) for p,c in st]
    def f(t):
        t=min(1,max(0,t))
        for (p0,a),(p1,b) in zip(st,st[1:]):
            if t<=p1: k=(t-p0)/(p1-p0);return [a[i]+(b[i]-a[i])*k for i in range(3)]
    def g(t):
        w=0;s=[0]*3
        for j in range(-30,31):
            u=j/30*2.4*yum;k=math.exp(-(u/yum)**2/2);v=f(t+u);w+=k
            for i in range(3): s[i]+=k*v[i]
        return rgb([x/w for x in s])
    return [(i/n,g(i/n)) for i in range(n+1)]
S={'c':[(0,'#130806'),(.12,'#130806'),(.34,'#38101A'),(.50,'#6A2C22'),(.66,'#B58259'),(.80,'#E2CBA8'),(.92,'#F6F0E5'),(1,'#F8F4EC')],
   'e':[(0,'#130806'),(.12,'#130806'),(.36,'#3A0C18'),(.52,'#74301F'),(.64,'#BC8248'),(.78,'#E9CE9E'),(.92,'#F7F1E6'),(1,'#F8F4EC')],
   'f':[(0,'#130806'),(.14,'#130806'),(.40,'#430C1B'),(.55,'#7C3A2A'),(.68,'#C4966C'),(.80,'#E8D5B8'),(.92,'#F7F1E6'),(1,'#F8F4EC')]}
R={k:egri(v) for k,v in S.items()}
if __name__=='__main__':
    W=560;H=230;o=Image.new('RGB',(W*3,H+160))
    for k,r in enumerate(R.values()):
        for y in range(H+160):
            t=min(.9999,max(0,(y-60)/H));i=int(t*20);f=t*20-i;c=[r[i][1][j]*(1-f)+r[i+1][1][j]*f for j in range(3)]
            for x in range(W-6): o.putpixel((k*W+x,y),tuple(int(v+random.random()) for v in c))
    o.save('/tmp/g.png')
    for k,r in R.items(): print(k,','.join('#%02X%02X%02X %g%%'%(*[round(v) for v in c],p*100) for p,c in r))
