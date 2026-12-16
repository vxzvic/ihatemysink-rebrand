import re,os,base64,io
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
FD='/usr/share/fonts/opentype/inter/'
def text_path(txt,font,size,track=0):
    f=TTFont(FD+font);gs=f.getGlyphSet();cmap=f.getBestCmap();s=size/f['head'].unitsPerEm
    pen=SVGPathPen(gs);x=0
    for ch in txt:
        g=cmap[ord(ch)];gs[g].draw(TransformPen(pen,(s,0,0,-s,x,0)));x+=gs[g].width*s+track*size
    return pen.getCommands(),x-track*size
P='#FCFAF7';N='#08082E';B='#1818BE'
def svg(w,h,body,defs=''):return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs>{defs}</defs>{body}</svg>'
SRC='/home/user/ihatemysink-rebrand/social-templates/google-review/source/'
out={}
# faded photo 1080x602
im=Image.open(SRC+'after2.webp').convert('RGB').resize((1080,602),Image.LANCZOS)
bio=io.BytesIO();im.save(bio,'JPEG',quality=92);b64=base64.b64encode(bio.getvalue()).decode()
img=f'<image width="1080" height="602" href="data:image/jpeg;base64,{b64}" xlink:href="data:image/jpeg;base64,{b64}"/>'
fade='<linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset=".6" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="mk"><rect width="1080" height="602" fill="url(#f)"/></mask>'
out['photo-faded']=svg(1080,602,f'<g mask="url(#mk)">{img}</g>',fade)
for n,H in [('post',1350),('story',1920)]:
    out[f'background-{n}']=svg(1080,H,f'<rect width="1080" height="{H}" fill="{N}"/><g mask="url(#mk)">{img}</g>',fade)
# glass panel
for n,h in [('post',769),('story',934)]:
    out[f'glass-panel-{n}']=svg(944,h+4,f'<rect x="2" y="2" width="940" height="{h}" rx="44" fill="{P}" fill-opacity=".16" stroke="#fff" stroke-opacity=".55" stroke-width="2"/>')
# review card with shadow
sh=lambda i,dy,sd,op:f'<filter id="{i}" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="{dy}" stdDeviation="{sd}" flood-color="{N}" flood-opacity="{op}"/></filter>'
for n,h in [('post',397),('story',562)]:
    out[f'review-card-{n}']=svg(880,h+80,f'<rect x="40" y="20" width="800" height="{h}" rx="30" fill="{P}" filter="url(#s)"/>',sh('s',14,14,.3))
    out[f'review-card-{n}-flat']=svg(800,h,f'<rect width="800" height="{h}" rx="30" fill="{P}"/>')
# google G
G='<path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.570-.15-3.090-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.930-2.130 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/>'
G=open(SRC+'p.html').read().split('const G=`<svg viewBox="0 0 48 48">')[1].split('</svg>')[0]
out['google-g']=svg(48,48,G)
out['google-badge']=svg(196,196,f'<circle cx="98" cy="88" r="68" fill="#fff" filter="url(#s)"/><g transform="translate(59 49) scale(1.625)">{G}</g>',sh('s',14,15,.25))
out['google-badge-flat']=svg(136,136,f'<circle cx="68" cy="68" r="68" fill="#fff"/><g transform="translate(29 29) scale(1.625)">{G}</g>')
# label
d,w=text_path('GOOGLE REVIEW','Inter-Bold.otf',20,.2)
for c,n in [(P,'white'),(B,'blue')]:
    out[f'label-google-review-{n}']=svg(round(w),20,f'<path transform="translate(0 15)" fill="{c}" d="{d}"/>')
# stars
st='M12 1.8l3.1 6.6 7.2.9-5.3 5 1.4 7.1L12 17.9l-6.4 3.5 1.4-7.1-5.3-5 7.2-.9z'
for c,n in [(P,'white'),(B,'blue')]:
    out[f'star-{n}']=svg(62,62,f'<path transform="scale(2.5833)" fill="{c}" d="{st}"/>')
    out[f'stars-5-{n}']=svg(5*62+4*12,62,''.join(f'<path transform="translate({i*74} 0) scale(2.5833)" fill="{c}" d="{st}"/>' for i in range(5)))
os.makedirs('out',exist_ok=True)
for k,v in out.items(): open(f'out/{k}.svg','w').write(v)
print(len(out))
