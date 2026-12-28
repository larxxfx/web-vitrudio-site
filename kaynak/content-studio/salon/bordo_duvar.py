"""Salonun duvarı: sıcak ışıkta kiremide kayan bordoyu geri çeker. bordo_duvar(im) -> im (ahşap, taş ve deriye dokunmaz)"""
import numpy as np
from PIL import Image
def bordo_duvar(im):
    a = np.asarray(im.convert("RGB")).astype("f4") / 255; mx, mn = a.max(2), a.min(2); d = mx - mn + 1e-5; r, g, b = a[..., 0], a[..., 1], a[..., 2]
    ton = np.where(mx == r, 60 * (g - b) / d, 90); w = np.clip((23 - ton) / 7, 0, 1) * np.clip((d / (mx + 1e-5) - .62) / .16, 0, 1) * np.clip((.62 - mx) / .15, 0, 1) * (mx == r)
    h = np.stack([r * .90, g * .66, np.maximum(b, g * .72 + r * .012)], 2); o = a * (1 - w[..., None]) + h * w[..., None]; return Image.fromarray((np.clip(o, 0, 1) * 255 + .5).astype("u1"))
