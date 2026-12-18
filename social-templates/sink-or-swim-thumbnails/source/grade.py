# Consistent bright, cool grade for every still. No text.
# 1) crop burned-in text (trailer, ep5)  2) neutralize white balance from near-neutral pixels
# 3) cool shift  4) solve gamma so every frame hits the same mean luminance  5) matched contrast/saturation
from PIL import Image; import numpy as np, os
src=os.path.join(os.path.dirname(os.path.abspath(__file__)),'stills'); out=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET=0.56; COOL=np.array([0.955,1.0,1.06])
def lum(a): return a@np.array([.2126,.7152,.0722])
for n in ['trailer']+[f'ep{i}' for i in range(1,11)]:
    im=Image.open(f'{src}/{n}.jpg').convert('RGB'); w,h=im.size
    if n in('ep5','trailer'):
        s=1.12 if n=='ep5' else 1.08; im=im.resize((round(w*s),round(h*s)),Image.LANCZOS); W,H=im.size
        y=H-h if n=='ep5' else 0; im=im.crop(((W-w)//2,y,(W-w)//2+w,y+h))
    a=np.asarray(im).astype(np.float32)/255
    # white balance from low-saturation midtone/highlight pixels
    mx,mn=a.max(2),a.min(2); sat=(mx-mn)/(mx+1e-4); L=lum(a)
    m=(sat<0.18)&(L>0.25)&(L<0.97)
    ref=a[m].mean(0) if m.sum()>2000 else a.reshape(-1,3).mean(0)
    gain=np.clip(ref.mean()/ref,0.88,1.18); a=a*gain*COOL
    # levels
    L=lum(a); bp=np.percentile(L,0.3); wp=np.percentile(L,99.7)
    a=np.clip((a-bp*0.7)/(wp-bp*0.7)*0.98,0,1)
    # exact exposure match by gamma bisection
    lo,hi=0.3,2.0
    for _ in range(30):
        g=(lo+hi)/2; v=lum(a**g).mean()
        if v>TARGET: lo=g
        else: hi=g
    a=a**g
    # gentle s-curve + slight desaturation for a clean, cool look
    a=np.clip(a+0.06*np.sin(2*np.pi*a)*-0.5,0,1)
    L=lum(a)[...,None]; a=np.clip(L+(a-L)*0.95,0,1)
    Image.fromarray((a*255+.5).astype(np.uint8)).resize((1080,1920),Image.LANCZOS).save(f'{out}/sink-or-swim-{n}-thumbnail-1080x1920.png')
    print(n,round(g,2),round(float(lum(a).mean()),3),np.round(a.reshape(-1,3).mean(0),3))
