import numpy as np
from PIL import Image
def boya(p,c):
    im=np.asarray(Image.open(p)).astype(float)/255; g=(im[...,:3]@np.array((.3,.59,.11)))[...,None]*1.04; r=g*np.array(c)/255; r=1-(1-r)*(1-.2*g**2.2); im=np.dstack([r.clip(0,1),im[...,3:]]); return Image.fromarray((im*255).astype('uint8'))
