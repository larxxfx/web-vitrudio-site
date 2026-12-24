from PIL import Image,ImageDraw,ImageFont,ImageFilter; import numpy as np, sys
n=900; im=Image.new('L',(n,n),0); d=ImageDraw.Draw(im)
f=ImageFont.truetype(sys.argv[1],int(sys.argv[2])); t='D&A' if len(sys.argv)<4 else sys.argv[3]
b=d.textbbox((0,0),t,font=f); d.text(((n-b[2]-b[0])/2,(n-b[3]-b[1])/2),t,font=f,fill=255,stroke_width=3,stroke_fill=255)
for r in (425,): d.ellipse((n/2-r,n/2-r,n/2+r,n/2+r),outline=255,width=12)
im=im.filter(ImageFilter.GaussianBlur(5)); im.save('out/seal.png'); np.save('seal.npy',np.asarray(im)/255.0)
