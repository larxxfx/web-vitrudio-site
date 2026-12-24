import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../ornek-panel')
from lib import *
import env as E_
def cutlery(kind,m):
    if kind=='bicak':
        P=[(-.035,-.62),(.035,-.62),(.042,-.30),(.03,-.05),(.045,.0),(.050,.30),(.030,.52),(-.012,.60),(-.032,.5),(-.030,0),(-.03,-.05),(-.042,-.30)]
    elif kind=='catal':
        P=[(-.035,-.62),(.035,-.62),(.026,-.2),(.018,.08),(.05,.17),(.078,.27),(.074,.60),(.060,.60),(.052,.32),(.036,.32),(.032,.60),(.018,.60),(.012,.32),(-.012,.32),(-.018,.60),(-.032,.60),(-.036,.32),(-.052,.32),(-.060,.60),(-.074,.60),(-.078,.27),(-.05,.17),(-.018,.08),(-.026,-.2)]
    else:
        P=[(-.035,-.62),(.035,-.62),(.026,-.2),(.018,.10)]+[(.105*math.sin(a),.35-.24*math.cos(a)) for a in [math.pi*k/14*2*.5+.18 for k in range(14)]]+[(-.105*math.sin(a),.35-.24*math.cos(a)) for a in [math.pi-.0-math.pi*k/14 for k in range(1,14)]]+[(-.018,.10),(-.026,-.2)]
    c=bpy.data.curves.new('k','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; sp=c.splines.new('BEZIER'); sp.bezier_points.add(len(P)-1); sp.use_cyclic_u=True
    for q,p in zip(sp.bezier_points,P): q.co=(p[0],p[1],0); q.handle_left_type=q.handle_right_type='AUTO'
    c.extrude=.006; c.bevel_depth=.009; c.bevel_resolution=3; c.materials.append(m)
    o=bpy.data.objects.new('k',c); bpy.context.scene.collection.objects.link(o); return o
def build(w,h,spp):
    s,G=E_.build(w,h,spp)
    for o in list(G['root'].children_recursive)+[G['root']]: bpy.data.objects.remove(o)
    por=mat('por',(.80,.765,.70),.14,Coat_Weight=.5); gold=mat('gold2',(.80,.53,.22),.22,1.0); nap=mat('nap',(.115,.008,.020),.92,Sheen_Weight=.4,Specular_IOR_Level=.1); bump(nap,170,.35,.004)
    def rr(r,z): return r*1.12,z
    lathe('servis',[(0,.02),(.95,.02),(1.0,.03),(1.28,.075),(1.33,.09),(1.335,.082),(1.28,.06),(1.0,.0),(0,0)],por,200)
    lathe('halka',[(1.295,.0815),(1.333,.0925),(1.337,.086)],gold,200,(0,0,.0015))
    lathe('tabak',[(0,.115),(.66,.115),(.72,.125),(.93,.17),(.985,.19),(.99,.182),(.94,.155),(.70,.095),(0,.095)],por,200)
    lathe('halka2',[(.955,.1795),(.988,.1925),(.992,.185)],gold,200,(0,0,.0015))
    # peçete: katlı dikdörtgen, kenarı dalgalı
    for lay,(ww,z) in enumerate(((.62,.178),(.60,.200))):
        n=60;k=16;v=[];f=[]
        for i in range(n+1):
            y=(i/n-.5)*2.75
            for j in range(k+1):
                x=(j/k-.5)*ww+.015*math.sin(y*2.1+lay); zz=z+ (.045 if abs(y)<.9 else .045-.13*min(1,(abs(y)-.9)/.35))+.012*math.sin(y*3.1+j*.35)+.010*math.sin(j/k*math.pi*2.0+y)
                v.append((x,y,max(.105+lay*.018 if abs(y)<1.32 else .03+lay*.018,zz)))
        for i in range(n):
            for j in range(k): a=i*(k+1)+j; f.append((a,a+1,a+k+2,a+k+1))
        o=mesh('pec',v,f,nap); sd=o.modifiers.new('s','SOLIDIFY'); sd.thickness=.014
    for kd,x,y in (('catal',-1.62,0),('catal',-1.86,-.03),('bicak',1.62,0),('kasik',1.86,-.03)):
        o=cutlery(kd,gold); o.location=(x,y,.024); o.scale=(1.35,1.45,1)
    # isim kartı
    card=E_.paper('kart',(.87,.80,.69),.30); c=box('kart',1.50,.62,.012,card,(0,.16,.275),.004); c.rotation_euler=(.02,0,.03); G['kart']=c
    for x0,y0,sx,sy in ((0,.262,1.40,.006),(0,-.262,1.40,.006),(.70,0,.006,.53),(-.70,0,.006,.53)): q=box('c',sx,sy,.003,gold,(x0,y0,.0065),0); q.parent=c
    lm=[bpy.data.materials[n] for n in ('lf1','lf2','lf3')]; sm=bpy.data.materials['stem']; om=bpy.data.materials['olive']
    E_.olive((-.80,-1.02,0),.10,1.45,lm,sm,om,3,.25,8,None,.05)
    G['cam'].location=(0,.12,9.8)
    if h>w: G['cam'].data.lens=92
    else: G['cam'].data.lens=80
    return s,G
if __name__=='__main__':
    w,h=[int(x) for x in sys.argv[1].split('x')]; s,G=build(w,h,int(sys.argv[2])); render(sys.argv[3])
    from bpy_extras.object_utils import world_to_camera_view as W2
    bpy.context.view_layer.update(); print('KART',[(round(q.x,4),round(1-q.y,4)) for q in [W2(s,G['cam'],G['kart'].matrix_world@Vector(p)) for p in ((-.66,.22,.007),(.66,.22,.007),(.66,-.22,.007),(-.66,-.22,.007))]])
