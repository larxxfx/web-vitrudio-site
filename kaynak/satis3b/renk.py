import numpy as np
from PIL import Image, ImageFilter
def bordo(im, ust=0):
    """Gövdedeki soluk pembeyi koyu bordoya çeker; ahşap, mermer ve pirince dokunmaz (ton maskesi). ust: karenin bu oranından yukarısına dokunmaz (bulanık fon için)."""
    a = np.asarray(im.convert("RGB"), float)/255; mx, mn = a.max(2), a.min(2); d = mx-mn+1e-6; r, g, b = a[..., 0], a[..., 1], a[..., 2]
    h = np.where(mx == r, ((g-b)/d*60), 180); s = d/(mx+1e-6)
    m = np.clip((23-h)/4, 0, 1)*np.clip((.72-s)/.10, 0, 1)*np.clip((h+32)/8, 0, 1)*np.clip((s-.20)/.07, 0, 1)*np.clip((mx-.16)/.10, 0, 1)
    m[:int(m.shape[0]*ust)] = 0
    m = np.asarray(Image.fromarray((m*255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.6)), float)[..., None]/255
    k = a*np.array([.66, .36, .44]); return Image.fromarray(((a*(1-m)+k*m)*255+.5).clip(0, 255).astype("uint8"))
