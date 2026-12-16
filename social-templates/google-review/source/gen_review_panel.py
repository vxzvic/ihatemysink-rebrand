import re,sys
sys.argv=['x'];exec(open('gen.py').read().split("os.makedirs")[0])
def build(H,label):
    # geometry from rendered layout
    g=dict(post=dict(gl=(70,391,940,769),g=323,lbl=483,st=523,cd=(140,621,800,397)),
           story=dict(gl=(70,632,940,934),g=564,lbl=724,st=764,cd=(140,862,800,562)))[H]
    ox,oy=20,g['g']-20; x,y,w,h=g['gl']
    W=1040; Ht=y+h+110-oy
    T=lambda X,Y:f'translate({X-ox} {Y-oy})'
    import base64
    b64=base64.b64encode(open(f'glass-{H}.png','rb').read()).decode()
    body=f'<g transform="{T(x,y)}"><g filter="url(#ps)"><rect width="{w}" height="{h}" rx="44" fill="#1818BE"/></g><g clip-path="url(#pc)"><image width="{w}" height="{h}" preserveAspectRatio="none" href="data:image/png;base64,{b64}" xlink:href="data:image/png;base64,{b64}"/></g><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="43" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2"/></g>'
    pc=f'<clipPath id="pc"><rect width="{w}" height="{h}" rx="44"/></clipPath>'
    cx,cy,cw,ch=g['cd']
    body+=f'<rect transform="{T(cx,cy)}" width="{cw}" height="{ch}" rx="30" fill="{P}" filter="url(#cs)"/>'
    body+=f'<g transform="{T(472,g["g"])}"><circle cx="68" cy="68" r="68" fill="#fff" filter="url(#gs)"/><g transform="translate(29 29) scale(1.625)">{G}</g></g>'
    if label:
        d,lw=text_path('GOOGLE REVIEW','Inter-Bold.otf',20,.2)
        body+=f'<path transform="{T(540-lw/2,g["lbl"]+19)}" fill="{P}" d="{d}"/>'
    body+=''.join(f'<path transform="{T(361+i*74,g["st"])} scale(2.5833)" fill="{P}" d="{st}"/>' for i in range(5))
    defs=pc+sh('ps',40,30,.35)+'<linearGradient id="gf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1818BE" stop-opacity=".82"/><stop offset=".3" stop-color="#1818BE"/><stop offset="1" stop-color="#1818BE"/></linearGradient>'+sh('cs',18,20,.35)+sh('gs',14,15,.25)
    return svg(W,Ht,body,defs)
import os;os.makedirs('out3',exist_ok=True)
for H in ['post','story']:
    open(f'out3/review-panel-{H}.svg','w').write(build(H,False))
    open(f'out3/review-panel-{H}-with-label.svg','w').write(build(H,True))
