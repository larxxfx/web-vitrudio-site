import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../ornek-panel')
from lib import *
import env as E_
def temiz(s,G,keep_cloth=False):
    for o in list(G['root'].children_recursive)+[G['root']]: bpy.data.objects.remove(o)
    for o in list(s.objects):
        if o.type=='MESH' and o.parent is None and (not keep_cloth or o.name!='cloth'): bpy.data.objects.remove(o)
def golge(w,h,spp,p):
    s,G=E_.build(w,h,spp); temiz(s,G)
    pp=E_.paper('zem',(.86,.80,.705),.30); mesh('z',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],pp)
    lm=[bpy.data.materials[n] for n in ('lf1','lf2','lf3')]; sm=bpy.data.materials['stem']; om=bpy.data.materials['olive']
    if h>w: E_.olive((1.9,2.95,0),-2.75,2.0,lm,sm,om,2,.05); E_.olive((-1.95,-3.1,0),.75,1.9,lm,sm,om,1,.05)
    else: E_.olive((3.2,2.0,0),-2.5,2.2,lm,sm,om,2,.05); E_.olive((-3.3,-2.0,0),.75,2.0,lm,sm,om,1,.05)
    render(p)
def kagit(p):
    s,G=E_.build(1200,1500,40); temiz(s,G); G['gobo'].location=(0,0,-50)
    for o in list(s.objects):
        if o.parent==G['gobo']: o.hide_render=True
    pp=E_.paper('zem',(.86,.80,.705),.42); mesh('z',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],pp); G['cam'].data.lens=150; render(p)
def varak(p):
    s=reset(1200,600,48,world=(.5,.45,.42),ws=.5,look='AgX - Medium High Contrast',exposure=.1)
    g=mat('g',(.80,.53,.22),.34,1.0); bump(g,5,.35,.05,detail=9); bump(g,90,.12,.004,detail=6,stretch=(.08,1,1)); mesh('z',[(-5,-5,0),(5,-5,0),(5,5,0),(-5,5,0)],[(0,1,2,3)],g)
    area((-3,2,3),(0,0,0),1.2,180,(1,.90,.75)); area((3,-2,3.5),(.5,0,0),2.2,90,(1,.8,.6)); cam((0,0,6),(0,0,0),70); render(p)
def kumas(p):
    s=reset(1600,520,48,world=(.8,.8,.82),ws=.35,look='AgX - High Contrast',exposure=.35)
    C=[(.085,.10,.035),(.13,.006,.020),(.56,.42,.27),(.42,.12,.045),(.020,.032,.085)]
    for k,c in enumerate(C):
        m=mat('k%d'%k,c,.48,Sheen_Weight=.5,Sheen_Roughness=.35,Specular_IOR_Level=.35); bump(m,300,.10,.002)
        v=[];f=[];n=150;x0=(k-2)*1.62;S=.78
        for i in range(n+1):
            for j in range(n+1):
                x=(i/n-.5)*2*S;y=(j/n-.5)*2*S; a=x*.8+y*.55+k
                d=noise.noise(Vector((x*1.3+k*7,y*1.3,0))); z=.20*abs(math.sin((a+d*1.1)*3.1))**.7+.10*noise.noise(Vector((x*2.6,y*2.1,k*3+1)))+.12
                e=1-.045*math.sin(i*.12+k)*abs(y/S); v.append((x0+x*(1+.03*math.sin(y*6+k)),y*(1+.03*math.sin(x*7+k*2)),z*(1-.55*max(abs(x),abs(y))/S)))
        for i in range(n):
            for j in range(n): a=i*(n+1)+j; f.append((a,a+n+1,a+n+2,a+1))
        o=mesh('k',v,f,m); sd=o.modifiers.new('s','SOLIDIFY'); sd.thickness=.012
    pp=E_.paper('zem',(.86,.80,.705),.30); mesh('z',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],pp)
    sun=bpy.data.lights.new('sun','SUN'); sun.energy=4.6; sun.angle=.05; sun.color=(1,.86,.68); so=bpy.data.objects.new('sun',sun); s.collection.objects.link(so); so.rotation_euler=Vector((.62,-.42,-.60)).to_track_quat('-Z','Y').to_euler()
    cam((0,0,12.6),(0,0,0),54); render(p)
if __name__=='__main__':
    O='/home/user/w/b/son/'; a=sys.argv[1]
    if a=='golge': golge(1600,1000,40,O+'golge-yan.png')
    if a=='golge2': golge(900,1600,40,O+'golge-dik.png')
    if a in ('kagit','varak','kumas'): globals()[a](O+a+'.png')
