import sys,html
H,B,G,SPLIT,PH,LH,HS=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]),float(sys.argv[7])
QA=[
("What is my warranty?",["**Labor:** Florida standard one-year warranty.","**Products:** Warranty varies by manufacturer and product line. Check your model’s manufacturer warranty for damage and workmanship."]),
("How do I care for my sink?",["Start with warm soap and water.","**Stainless steel:** Wash, dry, then shine with a stainless product recommended by the manufacturer, such as Bar Keepers Friend.","**Karran composite:** Wash, dry, then work in a little luster oil with paper towels. Repeat every couple of months, or as needed."]),
("My new stainless steel sink has a scratch. What should I do?",["Don’t worry. Light scratches are normal and will blend in with everyday use over the next few weeks.","Deep scratch or gouge caused by our technician during installation? Give us a call and we’ll assess it."]),
("I’m not getting hot water.",["Most new faucets run cold with the handle straight up, and hot with it turned sideways or toward you.","Run the water for 2–3 minutes with the handle down. Not hot? Turn the handle the other way and repeat.","Water flows both ways but still no hot water? Check a bathroom faucet. It’s likely a water heater issue."]),
("Do I need to keep my basin rack in at all times?",["No. Use it when washing or scrubbing large pots and pans to protect your sink from scratches and scuffs.","Remove it when not in use. Food and debris can collect around the rubber feet and cause stains.","Clean both the rack and the sink regularly."]),
("How do I care for my accessories?",["Most stainless accessories are dishwasher safe. Follow the product guide, if provided.","Always hand wash cutting boards."]),
("What do I do if I notice a slight drip under the sink?",["Take a few photos and a short video of the drip, if possible.","Send them right away to the number you’ve been receiving our messages from. It goes to our office and your installer, who will guide you from there.","**Severe leak from a valve or faucet line?** Turn off the water to your home immediately."]),
("My garbage disposal seems to be draining slowly after putting waste down.",["Run cold water and briefly turn on the disposal to clear leftover food.","A new rubber baffle can be stiff and slow the drain.","With the disposal off and unplugged, gently open the baffle using your Karran strainer stem, if provided and suitable for your model.","Still slow? Contact us."]),
]
import re
def fmt(x): return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',html.escape(x))
def q(t,a):
    return '<div class="q"><h2>%s</h2><ul>%s</ul></div>'%(html.escape(t),''.join('<li>%s</li>'%fmt(x) for x in a))
css=f"""
@font-face{{font-family:I;font-weight:400;src:url(/usr/share/fonts/opentype/inter/Inter-Regular.otf)}}
@font-face{{font-family:I;font-weight:600;src:url(/usr/share/fonts/opentype/inter/Inter-SemiBold.otf)}}
@font-face{{font-family:ID;font-weight:600;src:url(/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf)}}
@page{{size:8.5in 11in;margin:0}}
*{{box-sizing:border-box}}
html,body{{margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:816px;height:1056px;background:#FDFCFA;color:#161727;font-family:I;position:relative;overflow:hidden}}
.bar{{height:12px;background:#293B8F}}
.in{{padding:46px 56px 0}}
.ey{{font-weight:600;font-size:13px;letter-spacing:.06em;color:#293B8F;text-transform:uppercase}}
h1{{font-family:ID;font-weight:600;font-size:{HS}px;line-height:1.0;letter-spacing:-.03em;margin:10px 0 0;color:#161727}}
h1 span{{color:#161727}}
.ph{{width:100%;height:{PH}px;margin-top:22px;background:url(faq_photo_wide.jpg) center 60%/cover}}
.cols{{display:flex;gap:36px;margin-top:22px}}
.col{{flex:1;min-width:0}}
.q{{border-top:1px solid #D9DBE6;padding-top:{G*0.55}px}}
.q+.q{{margin-top:{G*0.55}px}}
.q h2{{font-weight:600;font-size:{H}px;line-height:1.25;margin:0 0 5px;color:#161727;letter-spacing:-.005em}}
.q ul{{list-style:none;margin:0;padding:0 0 0 14px}}
.q li{{position:relative;font-size:{B}px;line-height:{LH};color:#161727}}
.q li+li{{margin-top:4px}}
.q li b{{font-weight:600}}
.q li:before{{content:'';position:absolute;left:-13px;top:{B*LH/2-2}px;width:4px;height:4px;border-radius:50%;background:#293B8F}}
"""
c1=''.join(q(*x) for x in QA[:SPLIT]); c2=''.join(q(*x) for x in QA[SPLIT:])
doc=f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div class="pg"><div class="bar"></div><div class="in">
<div class="ey">Post Install</div><h1>Frequently Asked <span>Questions</span></h1>{'<div class="ph"></div>' if PH else ''}
<div class="cols"><div class="col">{c1}</div><div class="col">{c2}</div></div></div></div>
</body></html>"""
open('p1p.html','w',encoding='utf8').write(doc)
