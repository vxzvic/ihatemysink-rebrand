# Brighten each still: set white point, lift midtones toward a bright target, gentle saturation. No text.
from PIL import Image, ImageEnhance; import numpy as np, sys, os
src=os.path.join(os.path.dirname(__file__),'stills'); out=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
names=['trailer']+[f'ep{i}' for i in range(1,11)]
for n in names:
    im=Image.open(f'{src}/{n}.jpg').convert('RGB')
    if n=='ep5':  # crop off the burned-in LIVE label at the top
        w,h=im.size; s=1.12; im=im.resize((round(w*s),round(h*s)),Image.LANCZOS); W,H=im.size
        im=im.crop(((W-w)//2,H-h,(W-w)//2+w,H))
    if n=='trailer':  # crop off burned-in text at the bottom
        w,h=im.size; s=1.08; im=im.resize((round(w*s),round(h*s)),Image.LANCZOS); W,H=im.size
        im=im.crop(((W-w)//2,0,(W-w)//2+w,h))
    a=np.asarray(im).astype(np.float32)/255
    L=a.mean(2); bp=np.percentile(L,0.5); wp=np.percentile(L,99.6)
    a=np.clip((a-bp*0.6)/(wp-bp*0.6)*0.97,0,1)
    m=a.mean(2).mean(); g=np.log(0.54)/np.log(max(m,1e-3)); g=min(max(g,0.55),1.0)
    a=a**g
    im=Image.fromarray((a*255+.5).astype(np.uint8))
    im=ImageEnhance.Color(im).enhance(1.06); im=ImageEnhance.Contrast(im).enhance(1.03)
    im=im.resize((1080,1920),Image.LANCZOS)
    im.save(f'{out}/sink-or-swim-{n}-thumbnail-1080x1920.png')
    print(n,round(m,3),round(g,2))
