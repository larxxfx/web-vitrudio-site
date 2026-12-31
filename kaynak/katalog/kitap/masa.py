"""Katalog kitabı, tepeden. python masa.py <cikti> <en px> <ornek> <keten|ceviz> . Birim: metre. Açık sayfa 0.40 x 0.25"""
import sys,os,math,random
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from lib import *
from mathutils import noise
A=sys.argv; YOL,PX,ORN,MASA=A[1],int(A[2]),int(A[3]),A[4]
GEN,YUK=.94,.52; X0=-.14   # görüntünün kapladığı alan ve kitabın ortasına göre kayması
s=ac(); random.seed(7)
SW,SH=.40,.25; T=.0125
def yuk(x):
    u=abs(x)/.2; return .0025+T*(1-math.exp(-abs(x)/.0085))*(1-.10*u*u)+.0006*math.sin(u*5.2)
# sayfa yüzeyi
def yuzeyler(m,x0,x1,z=0,nx=140,ny=40,dal=.0):
    bm=bmesh.new(); V=[]
    for i in range(nx+1):
        t=i/nx; x=x0+(x1-x0)*t; V.append([bm.verts.new((x,-SH/2+SH*j/ny,yuk(x)+z+dal*noise.noise(Vector((x*9,j/ny*3.1,z*900+1.7))))) for j in range(ny+1)])
    for i in range(nx):
        for j in range(ny): bm.faces.new((V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]))
    return bmob(bm,m)
kagit=mal('#f7f4ee',.62,kabart=.035,olcek=900)
yuzeyler(kagit,-.2,-.00012,dal=.0007); yuzeyler(kagit,.00012,.2,dal=.0007)
# sayfa destesi: dışa doğru kademeli yapraklar
if os.environ.get('BAS'):
    nt=kagit.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/SW,1/SH,1); mp.inputs['Location'].default_value=(.5,.5,0); ti=nt.nodes.new('ShaderNodeTexImage'); ti.image=bpy.data.images.load(os.environ['BAS']); ti.interpolation='Cubic'; nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],ti.inputs[0]); nt.links.new(ti.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.42
yan=mal('#efe9dd',.7)
for sg in(-1,1):
    for i in range(26):
        t=(i+1)/26; dx=.0002+.0042*t**1.15+random.uniform(-.00018,.00018); zz=(yuk(.2)-.0044)*(1-t)+.0022
        kutu(yan,sg*(.035+(.165+dx)/2),0,zz-.0004,.165+dx,SH+.0002*math.sin(i*3)+.0008*t,.00036,0)
# destenin alt ve üst kesiti: yaprak çizgili
kes=mal('#efe9dd',.75); nt=kes.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); w=nt.nodes.new('ShaderNodeTexWave'); w.bands_direction='Z'; w.inputs['Scale'].default_value=420; w.inputs['Distortion'].default_value=1.2; nt.links.new(tc.outputs['Object'],w.inputs[0]); rr=nt.nodes.new('ShaderNodeValToRGB'); rr.color_ramp.elements[0].color=lin('#c9bda9'); rr.color_ramp.elements[1].color=lin('#f3eee4'); nt.links.new(w.outputs[1],rr.inputs[0]); nt.links.new(rr.outputs[0],b.inputs['Base Color'])
for yy in(-SH/2,SH/2):
    for sg in(-1,1):
        bm=bmesh.new(); L=[]
        for i in range(81):
            x=sg*.2*i/80; L.append((bm.verts.new((x,yy,.0015)),bm.verts.new((x,yy,yuk(x)))))
        for p,q in zip(L,L[1:]): bm.faces.new((p[0],q[0],q[1],p[1]))
        bmob(bm,kes,yum=False)
# kapak: bez cilt
bez=mal('#43071a',.82,sheen=.35); nt=bez.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); W1=[]
for yon in('X','Y'):
    w=nt.nodes.new('ShaderNodeTexWave'); w.bands_direction=yon; w.inputs['Scale'].default_value=620; w.inputs['Distortion'].default_value=.8; w.inputs['Detail'].default_value=2; nt.links.new(tc.outputs['Object'],w.inputs[0]); W1.append(w)
mx=nt.nodes.new('ShaderNodeMath'); mx.operation='MULTIPLY'; nt.links.new(W1[0].outputs[1],mx.inputs[0]); nt.links.new(W1[1].outputs[1],mx.inputs[1]); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.0004; nt.links.new(mx.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
for sg in(-1,1): kutu(bez,sg*.1072,0,0,.2050,SH+.0100,.0026,.0009)
kutu(bez,0,0,0,.0125,SH+.0100,.0018,.0006)
# şirit
kur=mal('#4c0a1f',.5,sheen=.4)
if os.environ.get('SERIT'):
    bm=bmesh.new(); P=[(.004,-.10,.0055),(.006,-.120,.010),(.0085,-.1262,.0095),(.013,-.133,.0025),(.021,-.146,.0012),(.026,-.162,.0014),(.024,-.178,.0010),(.029,-.196,.0010)]
    def cr(L,t):
        n=len(L)-1; i=min(int(t*n),n-1); f=t*n-i; g=lambda j: L[max(0,min(n,j))]; a,b_,c,d=g(i-1),g(i),g(i+1),g(i+2)
        return tuple(.5*((2*b_[k])+(-a[k]+c[k])*f+(2*a[k]-5*b_[k]+4*c[k]-d[k])*f*f+(-a[k]+3*b_[k]-3*c[k]+d[k])*f**3) for k in range(3))
    R=[]
    for i in range(121):
        p=Vector(cr(P,i/120)); q=Vector(cr(P,min(1,i/120+.004)))-Vector(cr(P,max(0,i/120-.004))); n=Vector((-q.y,q.x,0)).normalized()*.0036; R.append((bm.verts.new(p-n),bm.verts.new(p+n)))
    for a,c in zip(R,R[1:]): bm.faces.new((a[0],c[0],c[1],a[1]))
    o=bmob(bm,kur); m=o.modifiers.new('k','SOLIDIFY'); m.thickness=.0004
# masa
if MASA=='ceviz':
    cv=mal('#5b3622',.42,kat=.12); nt=cv.node_tree; b=nt.nodes['Principled BSDF']; N_=nt.nodes.new; LK=nt.links.new
    tc=N_('ShaderNodeTexCoord'); sep=N_('ShaderNodeMapping'); sep.inputs['Scale'].default_value=(1,1,1); LK(tc.outputs['Object'],sep.inputs[0])
    def gur(olc,scale,det,dis,rough=.55):
        mp=N_('ShaderNodeMapping'); mp.inputs['Scale'].default_value=olc; LK(tc.outputs['Object'],mp.inputs[0]); n=N_('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=det; n.inputs['Distortion'].default_value=dis; n.inputs['Roughness'].default_value=rough; LK(mp.outputs[0],n.inputs[0]); return n
    # damar: boydan akan halkalar
    buyuk=gur((1.1,7,1),1.6,3,.9); hal=N_('ShaderNodeMath'); hal.operation='MULTIPLY'; hal.inputs[1].default_value=13; LK(buyuk.outputs[0],hal.inputs[0]); pp=N_('ShaderNodeMath'); pp.operation='PINGPONG'; pp.inputs[1].default_value=1; LK(hal.outputs[0],pp.inputs[0])
    r=N_('ShaderNodeValToRGB'); e=r.color_ramp; e.elements[0].color=lin('#3a2014'); e.elements[0].position=0; e.elements[1].color=lin('#8a5a38'); e.elements[1].position=1; q=e.elements.new(.45); q.color=lin('#6a4128'); LK(pp.outputs[0],r.inputs[0])
    lif=gur((3,120,1),4,8,.2,.7); mr=N_('ShaderNodeMapRange'); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.7; mr.inputs[3].default_value=.62; mr.inputs[4].default_value=1.18; LK(lif.outputs[0],mr.inputs[0])
    goz=gur((14,420,1),3,2,0,.5); mg=N_('ShaderNodeMapRange'); mg.inputs[1].default_value=.30; mg.inputs[2].default_value=.40; mg.inputs[3].default_value=.45; mg.inputs[4].default_value=1; LK(goz.outputs[0],mg.inputs[0])
    c1=N_('ShaderNodeMath'); c1.operation='MULTIPLY'; LK(mr.outputs[0],c1.inputs[0]); LK(mg.outputs[0],c1.inputs[1]); vm=N_('ShaderNodeVectorMath'); vm.operation='SCALE'; LK(r.outputs[0],vm.inputs[0]); LK(c1.outputs[0],vm.inputs['Scale']); LK(vm.outputs[0],b.inputs['Base Color'])
    bp=N_('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.0005; LK(c1.outputs[0],bp.inputs['Height']); LK(bp.outputs[0],b.inputs['Normal'])
    kutu(cv,0,0,-.03,2.4,1.6,.03,0)
else:
    bm=bmesh.new(); N,M=560,560; V=[]
    def kat(x,y):
        z=0
        for ax,ay,d,g,h in ((-.62,.0,1.12,.030,.0065),(-.42,.1,1.30,.022,.0045),(.30,.0,1.02,.028,.0055),(-.2,.30,.12,.026,.005),(-.52,-.2,.55,.02,.004)):
            u=(x-ax)*math.sin(d)-(y-ay)*math.cos(d); u+=.012*noise.noise(Vector((x*5,y*5,ax))); z+=h*1.5*math.exp(-(u/g)**2)
        k=min(1,max(0,(max(abs(x)-.215,abs(y)-.135))/.05)); return z*k*k*(3-2*k)+.0008*noise.noise(Vector((x*14,y*14,0)))*k
    for i in range(N+1):
        x=-1.1+2.2*i/N; V.append([bm.verts.new((x,-.42+1.7*j/M,kat(x,-.42+1.7*j/M))) for j in range(M+1)])
    for i in range(N):
        for j in range(M): bm.faces.new((V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]))
    kt=mal('#e8decd',.9,sheen=.25,oyna=.03); nt=kt.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); L=[]
    for yon in('X','Y'):
        w=nt.nodes.new('ShaderNodeTexWave'); w.bands_direction=yon; w.inputs['Scale'].default_value=330; w.inputs['Distortion'].default_value=2.2; w.inputs['Detail'].default_value=3; w.inputs['Detail Scale'].default_value=.6; nt.links.new(tc.outputs['Object'],w.inputs[0]); L.append(w)
    ad=nt.nodes.new('ShaderNodeMath'); ad.operation='ADD'; nt.links.new(L[0].outputs[1],ad.inputs[0]); nt.links.new(L[1].outputs[1],ad.inputs[1]); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.8; bp.inputs['Distance'].default_value=.0009; nt.links.new(ad.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    bmob(bm,kt)
# pencere ışığı: sol üstten alçak güneş, arada dal gölgesi
s.world.node_tree.nodes['Background'].inputs[0].default_value=lin('#fff0dc'); s.world.node_tree.nodes['Background'].inputs[1].default_value=.62
g=bpy.data.lights.new('g','SUN'); g.energy=5.2; g.angle=math.radians(2.3); g.color=lin('#ffe6c4')[:3]; go=bpy.data.objects.new('g',g); s.collection.objects.link(go)
yon=Vector((-.62,.46,.64)).normalized(); go.rotation_euler=yon.to_track_quat('Z','Y').to_euler()
yap=mal('#2c3a1c',.7); e1=yon.cross(Vector((0,0,1))).normalized(); e2=yon.cross(e1).normalized()
def yaprak(c,a,uz,en,eg):
    bm=bmesh.new(); n=14; L=[]
    d=e1*math.cos(a)+e2*math.sin(a); t=e1*-math.sin(a)+e2*math.cos(a)
    for i in range(n+1):
        u=i/n; w=en*math.sin(math.pi*u**.85)*.5; L.append((bm.verts.new(c+d*uz*u+t*w+yon*eg*u),bm.verts.new(c+d*uz*u-t*w+yon*eg*u)))
    for p,q in zip(L,L[1:]): bm.faces.new((p[0],q[0],q[1],p[1]))
    o=bmob(bm,yap); o.visible_camera=False
def dal_(hedef,a,n,uz):
    c=Vector(hedef)+yon*.62; d=e1*math.cos(a)+e2*math.sin(a); t=e1*-math.sin(a)+e2*math.cos(a); L=[]
    for i in range(n):
        u=i/n; p=c+d*uz*u+t*.03*math.sin(u*3); L.append(tuple(p))
        for sg in(-1,1): yaprak(p,a+sg*random.uniform(.55,.95),random.uniform(.075,.11)*(1-.35*u),random.uniform(.015,.021),random.uniform(-.03,.03))
    o=boru(yap,L,.0018,'BEZIER'); o.visible_camera=False
dal_((-.52,.30,0),2.4 if MASA!='ceviz' else 2.4,9,.42); dal_((.36,.33,0),2.9,8,.36); dal_((-.60,-.12,0),2.0,6,.30)
# pencere kayıtları: ışığı büyük, yumuşak dikdörtgenlere böler
c=bpy.data.cameras.new('k'); k=bpy.data.objects.new('k',c); s.collection.objects.link(k); s.camera=k; CDZ=3.2
k.location=(0,0,CDZ+yuk(.1)); c.sensor_fit='HORIZONTAL'; c.sensor_width=36; c.lens=36*CDZ/GEN; c.shift_x=X0/GEN; c.clip_start=.05
ORAN=YUK/GEN
if os.environ.get('KAM'):
    bx,by,bz,hx,hy,lens,ORAN=[float(x) for x in os.environ['KAM'].split(',')]; k.location=(bx,by,bz); k.rotation_euler=(Vector((hx,hy,.01))-Vector((bx,by,bz))).to_track_quat('-Z','Y').to_euler(); c.lens=lens; c.shift_x=float(os.environ.get('KAYDIR','0')); c.dof.use_dof=True; c.dof.focus_distance=(Vector((0,-.02,.012))-Vector((bx,by,bz))).length; c.dof.aperture_fstop=9
r=s.render; r.resolution_x=PX; r.resolution_y=round(PX*ORAN); r.image_settings.file_format='PNG'; r.image_settings.color_depth='16'; r.filepath=YOL+'.png'
s.cycles.samples=ORN; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.012; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.max_bounces=6; s.cycles.sample_clamp_indirect=5
s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - High Contrast'; s.view_settings.exposure=float(os.environ.get('POZ','0'))
bpy.ops.render.render(write_still=True)
