import sys, html
# Client-approved copy (verbatim from client screenshot). Two pages, large type for older readers.
Q, B, LH, G = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
QA = [
("What is my warranty?",
 "We provide a Florida standard one year warranty on labor. Product warranty varies by manufacturer and product line. Please refer to your specific model of product for the manufacturer warranty on damage and workmanship."),
("How do I care for my sink?",
 "Warm soap and water is the best starting treatment. For SS sinks, wash with soap and water and dry. Then you can shine with a stainless product recommended by the manufacturer, usually barkeepers friend etc. For Karran composite you want to use soap and water, dry and then drizzle on a little bit of luster oil and work it in with a few paper towels. Do this every couple of months, or as you see fit."),
("My new stainless steel sink has a scratch. What should I do?",
 "Don’t worry! Light scratches are a normal part of owning a stainless steel sink, even with careful use. Over the next few weeks, everyday use will naturally create fine scratches that gradually blend together, making the first scratch less noticeable. If you notice a deep scratch or gouge caused by one of our technicians during installation, please give us a call so we can assess the issue and assist you."),
("I’m not getting hot water.",
 "Most new faucet manufacturers have adapted to a cold flow with the handle pointed straight up, and hot pointed sideways, or towards you. To check this you want to turn the water on with the handle in the down position, let the water run for approximately 2-3 minutes, if not hot water then turn the handle in the opposite direction and repeat the process. If you’ve confirmed flow in both direction but still do not have hot water, check a bathroom faucet as more than likely you may be having a water heater issue."),
("Do I need to keep my basin rack in at all times?",
 "No. Your basin rack is designed to be used as needed, particularly when washing or scrubbing large pots and pans, to help protect your sink from scratches and scuffs. We recommend removing the rack when not in use, as food particles and debris can accumulate around the rubber feet, potentially causing stains. Clean both the rack and the sink regularly."),
("How do I care for my accessories?",
 "Most stainless accessories are dishwasher safe. It’s best to refer to the product guides (if provided) and adhere to their recommendations. Cutting boards should always be hand washed."),
("What do I do if I notice a slight drip under the sink?",
 "Although we take several steps to ensure the plumbing is sealed correctly and leak free, things happen. Please take a few pictures along with a short video of the drip (if possible) and send it to us immediately using the number you’ve received your correspondence from. That sends the info to our office, and directly to the installer(s). They will be able to guide you from there. Please note if severely leaking from a valve or faucet lines then immediately turn the water to your home off."),
("My garbage disposal seems to be draining slowly after putting waste down.",
 "Run cold water and briefly operate your garbage disposal to help clear any residual food particles from the unit. Sometimes, the rubber baffle is stiff when new, restricting water flow and causing water to collect in the sink. With the disposal switched off and disconnected from power, you can use your Karran strainer stem, if provided and suitable for your model, to gently open the rubber baffle and allow water to drain more freely. If the issue persists, please contact us for assistance."),
]
SPLIT = int(sys.argv[5]) if len(sys.argv)>5 else 4
def qa(items):
    return "".join(f'<div class="q"><h2>{html.escape(q)}</h2><p>{html.escape(a)}</p></div>' for q, a in items)
def page(items, first):
    head = '<div class="eb">POST INSTALL</div><h1>Frequently Asked Questions</h1>' 
    return f'<section class="page"><div class="bar"></div><div class="in">{head}{qa(items)}</div></section>'
css = f"""
@font-face{{font-family:I;src:url(/usr/share/fonts/opentype/inter/Inter-Regular.otf);font-weight:400}}
@font-face{{font-family:I;src:url(/usr/share/fonts/opentype/inter/Inter-SemiBold.otf);font-weight:600}}
@font-face{{font-family:ID;src:url(/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf);font-weight:600}}
@page{{size:8.5in 11in;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:I;color:#161727;background:#FDFCFA}}
.page{{width:816px;height:1056px;position:relative;overflow:hidden;background:#FDFCFA;page-break-after:always}}
.bar{{height:12px;background:#293B8F}}
.in{{padding:46px 64px 0}}
.eb{{font:600 14px I;letter-spacing:.08em;color:#293B8F;text-transform:uppercase;margin-bottom:10px}}
h1{{font:600 46px ID;letter-spacing:-.02em;line-height:1.05;margin-bottom:{G+4}px}}
.q{{margin-bottom:{G}px}}
h2{{font:600 {Q}px I;line-height:1.3;margin-bottom:6px}}
p{{font-size:{B}px;line-height:{LH}}}
"""
open("p2v.html", "w").write(f"<!doctype html><html><head><meta charset=utf-8><style>{css}</style></head><body>{page(QA[:SPLIT],True)}{page(QA[SPLIT:],False)}</body></html>")
