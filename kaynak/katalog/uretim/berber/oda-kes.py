# yakın deneme: python oda-kes.py x0 x1 y0 y1 px orn yol
import sys; sys.path.insert(0,'/root/oda'); A=[float(v) for v in sys.argv[1:5]]; px,orn,yol=int(sys.argv[5]),int(sys.argv[6]),sys.argv[7]; sys.argv=['odalar.py']
exec(compile(open('/root/oda/odalar.py').read().split("if __name__=='__main__'")[0],'o','exec'),globals()); exec(compile(open('/root/yeni/berber/oda.py').read(),'b','exec'),globals())
ac(); p=berber(); r=bpy.context.scene.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=A
_y=bpy.ops.render.render
class Dur(Exception): pass
src=__import__('inspect').getsource(cek).split('    # maske')[0]; exec(src.replace('def cek','def cek2'),lib.__dict__); lib.cek2(yol,px,orn,poz=p)
