import sys,html
H,B,G,SPLIT,PH=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
QA=[
("What is my warranty?",["We provide a Florida standard one year warranty on labor. Product warranty varies by manufacturer and product line. Please refer to your specific model of product for the manufacturer warranty on damage and workmanship."]),
("How do I care for my sink?",["Warm soap and water is the best starting treatment. For SS sinks, wash with soap and water and dry. Then you can shine with a stainless product recommended by the manufacturer, usually barkeepers friend etc. For Karran composite you want to use soap and water, dry and then drizzle on a little bit of luster oil and work it in with a few paper towels. Do this every couple of months, or as you see fit."]),
("My new stainless steel sink has a scratch. What should I do?",["Don't worry! Light scratches are a normal part of owning a stainless steel sink, even with careful use. Over the next few weeks, everyday use will naturally create fine scratches that gradually blend together, making the first scratch less noticeable.","If you notice a deep scratch or gouge caused by one of our technicians during installation, please give us a call so we can assess the issue and assist you."]),
("I’m not getting hot water.",["Most new faucet manufacturers have adapted to a cold flow with the handle pointed straight up, and hot pointed sideways, or towards you. To check this you want to turn the water on with the handle in the down position, let the water run for approximately 2-3 minutes, if not hot water then turn the handle in the opposite direction and repeat the process. If you’ve confirmed flow in both direction but still do not have hot water, check a bathroom faucet as more than likely you may be having a water heater issue."]),
("Do I need to keep my basin rack in at all times?",["No. Your basin rack is designed to be used as needed, particularly when washing or scrubbing large pots and pans, to help protect your sink from scratches and scuffs. We recommend removing the rack when not in use, as food particles and debris can accumulate around the rubber feet, potentially causing stains. Clean both the rack and the sink regularly."]),
("How do I care for my accessories?",["Most stainless accessories are dishwasher safe. It’s best to refer to the product guides (if provided) and adhere to their recommendations. Cutting boards should always be hand washed."]),
("What do I do if I notice a slight drip under the sink?",["Although we take several steps to ensure the plumbing is sealed correctly and leak free, things happen. Please take a few pictures along with a short video of the drip (if possible) and send it to us immediately using the number you’ve received your correspondence from. That sends the info to our office, and directly to the installer(s). They will be able to guide you from there. Please note if severely leaking from a valve or faucet lines then immediately turn the water to your home off."]),
("My garbage disposal seems to be draining slowly after putting waste down.",["Run cold water and briefly operate your garbage disposal to help clear any residual food particles from the unit. Sometimes, the rubber baffle is stiff when new, restricting water flow and causing water to collect in the sink. With the disposal switched off and disconnected from power, you can use your Karran strainer stem, if provided and suitable for your model, to gently open the rubber baffle and allow water to drain more freely. If the issue persists, please contact us for assistance."]),
]
def q(t,a):
    return '<div class="q"><h2>%s</h2><ul>%s</ul></div>'%(html.escape(t),''.join('<li>%s</li>'%html.escape(x) for x in a))
css=f"""
@font-face{{font-family:I;font-weight:400;src:url(/usr/share/fonts/opentype/inter/Inter-Regular.otf)}}
@font-face{{font-family:I;font-weight:500;src:url(/usr/share/fonts/opentype/inter/Inter-Medium.otf)}}
@font-face{{font-family:I;font-weight:600;src:url(/usr/share/fonts/opentype/inter/Inter-SemiBold.otf)}}
@font-face{{font-family:ID;font-weight:600;src:url(/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf)}}
@page{{size:8.5in 11in;margin:0}}
*{{box-sizing:border-box}}
html,body{{margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:816px;height:1056px;background:#FCFAF7;color:#08082E;font-family:I;position:relative;overflow:hidden;page-break-after:always}}
.bar{{height:12px;background:#293B8F}}
.in{{padding:58px 72px 0}}
.ey{{font-weight:600;font-size:15px;letter-spacing:.02em;color:#293B8F;text-transform:uppercase}}
.top{{display:flex;gap:32px;align-items:flex-end}}
.top .t{{flex:1}}
h1{{font-family:ID;font-weight:600;font-size:64px;line-height:1.0;letter-spacing:-.03em;margin:14px 0 0;color:#08082E}}
h1 span{{color:#293B8F}}
.ph{{width:100%;height:{PH}px;margin-top:30px;background:url(faq_photo_wide.jpg) center/cover}}
.bd{{margin-top:32px}}
.p2 .bd{{margin-top:22px}}
.q+.q{{margin-top:{G}px}}
.q h2{{font-weight:600;font-size:{H}px;line-height:1.3;margin:0 0 6px;color:#293B8F;letter-spacing:-.005em}}
.q ul{{list-style:none;margin:0;padding:0 0 0 18px}}
.q li{{position:relative;font-size:{B}px;line-height:1.55;color:#08082E}}
.q li+li{{margin-top:6px}}
.q li:before{{content:'';position:absolute;left:-16px;top:{B*0.62}px;width:5px;height:5px;border-radius:50%;background:#293B8F}}
"""
p1=''.join(q(*x) for x in QA[:SPLIT]); p2=''.join(q(*x) for x in QA[SPLIT:])
doc=f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div class="pg p1"><div class="bar"></div><div class="in">
<div class="ey">Post Install</div><h1>Frequently Asked<br><span>Questions</span></h1><div class="ph"></div>
<div class="bd">{p1}</div></div></div>
<div class="pg p2"><div class="bar"></div><div class="in"><div class="ey">Post Install</div>
<div class="bd">{p2}</div></div></div>
</body></html>"""
open('p2.html','w',encoding='utf8').write(doc)
