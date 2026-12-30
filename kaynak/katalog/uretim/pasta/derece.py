"""python derece.py giris.exr cikis.png poz look doygunluk : EXR'den görünüm (render yok)"""
import bpy,sys
def uygula(g,c,poz=0,look='AgX - Punchy',vt='AgX'):
    s=bpy.context.scene; s.view_settings.view_transform=vt; s.view_settings.look=look; s.view_settings.exposure=poz; r=s.render.image_settings; r.file_format='PNG'; r.color_depth='8'; r.color_mode='RGB'
    im=bpy.data.images.load(g); im.save_render(c); bpy.data.images.remove(im)
if __name__=='__main__':
    a=sys.argv; uygula(a[1],a[2],float(a[3]),a[4],a[5] if len(a)>5 else 'AgX')
