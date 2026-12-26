"""Eski görünümle (AgX, pozlama 0) kaydedilmiş dokuları ana görüntünün görünümüne çevirecek 3B tablo. lut.py CIKTI.npz"""
import sys, bpy, numpy as np
S = bpy.context.scene; r = np.random.default_rng(1); n = 262144; w = 512
l = np.exp(r.uniform(np.log(2e-4), np.log(9), (n, 1))) * np.exp(r.normal(0, .55, (n, 3))); l[:4000] = np.exp(np.linspace(np.log(1e-5), np.log(12), 4000))[:, None]
def al(look, ex):
    S.view_settings.view_transform = "AgX"; S.view_settings.look = look; S.view_settings.exposure = ex; S.render.image_settings.file_format = "PNG"; S.render.image_settings.color_depth = "16"; S.render.image_settings.color_mode = "RGB"
    i = bpy.data.images.new("a", w, w, float_buffer=True); i.pixels.foreach_set(np.c_[l, np.ones(n)].astype("f4").ravel()); i.save_render("/tmp/web/_l.png", scene=S); j = bpy.data.images.load("/tmp/web/_l.png", check_existing=False); j.colorspace_settings.name = "Non-Color"; b = np.empty(n * 4, "f4"); j.pixels.foreach_get(b); return b.reshape(-1, 4)[:, :3]
np.savez(sys.argv[1], a=al("None", 0), b=al("AgX - Medium High Contrast", 1.1))
