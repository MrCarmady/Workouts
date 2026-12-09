import sys as _s, os as _o
_s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'shared'))
import theme as THEME
import re, shutil, markdown, os, html, subprocess, sys
# Stop the build if the shared block is out of sync or any test fails.
if subprocess.call([os.path.join(os.path.dirname(os.path.abspath(__file__)),'tests','run_tests.sh')])!=0: sys.exit('Tests failed: build stopped')
HERE=os.path.dirname(os.path.abspath(__file__)); SRC=HERE
OUT=os.environ.get('SITE_OUT') or (os.path.dirname(HERE) if os.path.basename(HERE)=='dev' else os.path.join(HERE,'site'))
os.makedirs(OUT+'/methods',exist_ok=True)
tools=[ # (src file, out file, title, desc, method md, method slug, group)
 ("run-session-calculator.html","run-session-generator.html","Sub-Threshold Session Generator","Rep pace, recovery, rep count and TSS from a race result and rep length.","run-session-calculator.md","run-session-generator","Sessions and blocks"),
 ("race-prediction-calculator.html","race-prediction-calculator.html","Race Prediction Calculator","Predicted times for 1500m to the marathon from one or two race results.","race-prediction-calculator.md","race-prediction-calculator","Race and pace"),
 ("marathon-qualifying-check.html","marathon-qualifying-check.html","Marathon Qualifying Check","Predicted marathon time against marathon majors qualifying standards.","marathon-qualifying-check.md","marathon-qualifying-check","Race and pace"),
 ("classic-session-generator.html","classic-session-generator.html","Classic Session Generator","Paces for tempo, ladders, Aussie quarters, Yasso 800s and more.","classic-session-generator.md","classic-session-generator","Sessions and blocks"),
 ("random-session-generator.html","random-session-generator.html","Random Session Generator","A random session for your 5k time and the time you have.","random-session-generator.md","random-session-generator","Sessions and blocks"),
 ("sub-t-trend-tracker.html","sub-t-trend-tracker.html","Sub-Threshold Trend Tracker","Log classic sub-threshold sessions and track implied threshold pace.","sub-t-trend-tracker.md","sub-t-trend-tracker","Sessions and blocks"),
("hard-workout-predictor.html","hard-workout-predictor.html","Hard Workout Predictor","Predict a race from a hard session, or check one is not too hard for you.","hard-workout-predictor.md","hard-workout-predictor","Race and pace"),
("parkrun-converter.html","parkrun-converter.html","Parkrun Converter","Convert a parkrun time to another course, using course difficulty scores.","parkrun-converter.md","parkrun-converter","Race and pace"),
("plan-builder.html","plan-builder.html","Plan Builder","Weekly distance, quality and easy running for a block, from a race result.","plan-builder.md","plan-builder","Sessions and blocks"),
 ("run-load-planner.html","run-load-planner.html","Run Load Planner","CTL, ATL and TSB from a planned week, or the TSS needed for a target.","run-load-planner.md","run-load-planner","Load"),
 ("run-tss-calculator.html","run-tss-calculator.html","Run TSS Calculator","Training stress score for a run, from your threshold pace and what you ran.","run-tss-calculator.md","run-tss-calculator","Load"),
 ("run-tss-planner.html","run-tss-planner.html","Run TSS Planner","The workout pace that hits a target TSS.","run-tss-planner.md","run-tss-planner","Load"),
 ("bike-session-generator.html","bike-session-generator.html","Bike Session Generator","Sweet spot, threshold, VO2max and over-under sessions in watts from your FTP.","bike-session-generator.md","bike-session-generator","Cross-training"),
 ("rowing-session-generator.html","rowing-session-generator.html","Rowing Session Generator","Steady state, threshold, 5k-pace and pyramid erg sessions from your 2k time.","rowing-session-generator.md","rowing-session-generator","Cross-training"),
 ("swim-session-generator.html","swim-session-generator.html","Swim Session Generator","CSS sets, pyramids and fast 50s from your swim speed, with a CSS test.","swim-session-generator.md","swim-session-generator","Cross-training"),
 ("xt-calculator.html","xt-calculator.html","XT Calculator","Bike power, rowing and swim times from one or two results, and your thresholds side by side.","xt-calculator.md","xt-calculator","Cross-training"),
 ("cross-training-tss.html","cross-training-tss.html","Cross-Training TSS","TSS for bike, rower, swim, treadmill walking and other cross-training.","cross-training-tss.md","cross-training-tss","Load"),
 ("treadmill-acsm-widget.html","treadmill-flat-equivalent.html","Treadmill Flat Equivalent","Flat-ground pace, and optional TSS, for a running or walking treadmill setting.","treadmill-flat-equivalent.md","treadmill-flat-equivalent","Race and pace"),
 ("lift-scheme-calculator.html","lift-scheme-calculator.html","1RM and Scheme Calculator","1RM estimate, working weights and a warm-up ladder from one set.","lift-scheme-calculator.md","lift-scheme-calculator","Lifting"),
 ("marathon-plans.html","marathon-plans.html","Marathon Plan Viewer","Daniels, Hansons, Copeland and Pfitzinger plans with paces and load.","marathon-plans.md","marathon-plans","Marathon plans"),
 ("short-plans.html","short-plans.html","Race Plan Viewer","Daniels, Davis and Pfitzinger plans, 5K to half marathon.","short-plans.md","short-plans","Other race plans"),
 ("short-plan-finder.html","short-plan-finder.html","Race Plan Finder","Which 5K to 10K plan fits your CTL and ATL.","short-plan-finder.md","short-plan-finder","Other race plans"),
 ("marathon-build.html","marathon-build.html","Marathon Build","Enschede bridge plan, adapted Copeland plan and fitness estimate.","marathon-build.md","marathon-build","Marathon plans"),
 ("copeland-base.html","copeland-base.html","Copeland Base","A ramp from your CTL to week 1 of the Copeland marathon plan.","copeland-base.md","copeland-base","Marathon plans"),
 ("marathon-plan-recommender.html","marathon-plan-recommender.html","Marathon Plan Finder","Which marathon plans fit your CTL and ATL, on form and the ATL to CTL ratio.","marathon-plan-recommender.md","marathon-plan-recommender","Marathon plans"),
 ("hybrid-load-planner.html","hybrid-load-planner.html","Hybrid Load Planner","CTL, ATL and TSB from a week of runs and lifts.","hybrid-load-planner.md","hybrid-load-planner","Load"),
 ("lifting-programme-planner.html","lifting-programme-planner.html","Lifting Programme Planner","Tactical Barbell, GZCLP, 5/3/1, nSuns and other lifting plans.","lifting-programme-planner.md","lifting-programme-planner","Lifting"),
]
HEAD='<!doctype html>\n<html lang="en">\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<style>body{margin:0}[hidden]{display:none!important}img{max-width:100%}.sitenav{font-size:.85rem;font-weight:600;letter-spacing:.04em;text-transform:uppercase;margin:0}.sitenav a{color:var(--accent);text-decoration:none}.sitenav a:hover{text-decoration:underline}</style>\n'
for src,out,title,desc,md,slug,grp in tools:
    s=open(f'{SRC}/{src}').read()
    assert s.lstrip().startswith('<title>'), src
    assert s.count('<main class="wrap">')==1, src
    s=s.replace('<main class="wrap">','<main class="wrap">\n  <p class="sitenav"><a href="tools.html">&larr; All tools</a></p>',1)
    if src in ('run-session-calculator.html','classic-session-generator.html','random-session-generator.html','cross-training-tss.html'):
        assert s.count('var SITE = false;')==1
        s=s.replace('var SITE = false;','var SITE = true; ')
    assert s.count('</main>')==1, src
    s=s.replace('</main>','  <p class="sitenav"><a href="methods/'+slug+'.html">How it works &rarr;</a></p>\n</main>',1)
    open(f'{OUT}/{out}','w').write(HEAD+s)
TOK='''
:root { --bg:#f2f2f1; --surface:#ffffff; --surface-2:#f0f0ee; --fg:#17181a; --muted:#6a6d72; --line:#deded9; --accent:#c8372d; --accent-soft:#f8e3e0;
  --font-display:"Archivo Narrow","Arial Narrow",system-ui,sans-serif; --font-body:"Archivo",system-ui,-apple-system,"Segoe UI",sans-serif; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg:#141416; --surface:#1c1c1f; --surface-2:#25252a; --fg:#ececea; --muted:#9a9ca2; --line:#34343a; --accent:#ef6a5e; --accent-soft:#3a1f1c; color-scheme:dark; } }
:root[data-theme="dark"] { --bg:#141416; --surface:#1c1c1f; --surface-2:#25252a; --fg:#ececea; --muted:#9a9ca2; --line:#34343a; --accent:#ef6a5e; --accent-soft:#3a1f1c; color-scheme:dark; }
body { margin:0; background:var(--bg); color:var(--fg); font-family:var(--font-body); font-size:15px; line-height:1.5; }
.wrap { max-width:760px; margin:0 auto; padding-inline:16px; padding-block:24px 48px; display:grid; gap:20px; }
.wrap > * { min-width:0; }
h1 { font-family:var(--font-display); font-weight:700; font-size:2rem; letter-spacing:.02em; text-transform:uppercase; margin:0; text-wrap:balance; }
h2 { font-family:var(--font-display); font-weight:600; font-size:1.15rem; letter-spacing:.06em; text-transform:uppercase; margin:0 0 12px; color:var(--muted); }
a { color:var(--accent); }
.head > div:first-child { min-width:0; }
.head { display:flex; flex-wrap:nowrap; align-items:flex-start; justify-content:space-between; gap:12px; }
.sub { color:var(--muted); margin:6px 0 0; max-width:62ch; }
'''+THEME.CSS+'\n'
THEME_JS='<script>'+THEME.JS+'</script>'
TOGGLE=THEME.HTML
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700&family=Archivo+Narrow:wght@500;600;700&display=swap">'
# index
ORDER=['Race and pace','Sessions and blocks','Marathon plans','Other race plans','Load','Cross-training','Lifting']
TITLE_ORDER=['Race Prediction Calculator','Marathon Qualifying Check','Hard Workout Predictor','Parkrun Converter','Treadmill Flat Equivalent','Sub-Threshold Session Generator','Classic Session Generator','Random Session Generator','Sub-Threshold Trend Tracker','Plan Builder','Marathon Plan Finder','Marathon Plan Viewer','Copeland Base','Marathon Build','Race Plan Finder','Race Plan Viewer','Run Load Planner','Run TSS Calculator','Run TSS Planner','Hybrid Load Planner','Cross-Training TSS','Bike Session Generator','Rowing Session Generator','Swim Session Generator','XT Calculator','1RM and Scheme Calculator','Lifting Programme Planner']
assert sorted(TITLE_ORDER)==sorted(t[2] for t in tools),'TITLE_ORDER must list every tool once'
cards={}
for src,out,title,desc,md,slug,grp in sorted(tools,key=lambda t:(ORDER.index(t[6]),TITLE_ORDER.index(t[2]))):
    cards.setdefault(grp,[]).append(f'''      <li class="card"><div><a class="name" href="{out}">{html.escape(title)}</a><p>{html.escape(desc)}</p></div><a class="meth" href="methods/{slug}.html">How it works</a></li>''')
def _sec(g,v,lvl):
    return f'''    <section>
      <h{lvl}>{g}</h{lvl}>
      <ul class="cards">
{chr(10).join(v)}
      </ul>
    </section>
'''
RUNNING=['Planning and load','Sessions','Race and pace']
groups=('    <nav class="jump" aria-label="Sections"><a href="#running">Running</a><a href="#load">Load</a><a href="#crosstraining">Cross-training</a><a href="#lifting">Lifting</a></nav>\n'
 +'    <h2 class="big" id="running">Running</h2>\n'+''.join(_sec(g,cards[g],3) for g in ['Race and pace','Sessions and blocks','Marathon plans','Other race plans'])
 +'    <h2 class="big" id="load">Load</h2>\n'+_sec('Training load and TSS',cards['Load'],3)
 +'    <h2 class="big" id="crosstraining">Cross-training</h2>\n'+_sec('Bike and rowing sessions',cards['Cross-training'],3)
 +'    <h2 class="big" id="lifting">Lifting</h2>\n'+_sec('Programmes and weights',cards['Lifting'],3))
START=[ # (question, [(tool file, tool title), ...]); titles must match the tools list
 ("What does my race or hard session predict?",[("race-prediction-calculator.html","Race Prediction Calculator"),("hard-workout-predictor.html","Hard Workout Predictor")]),
 ("Can I qualify for a major marathon?",[("marathon-qualifying-check.html","Marathon Qualifying Check")]),
 ("I want a plan that fits my current fitness.",[("marathon-plan-recommender.html","Marathon Plan Finder"),("short-plan-finder.html","Race Plan Finder")]),
 ("I want to see a plan's paces and weekly load.",[("marathon-plans.html","Marathon Plan Viewer"),("short-plans.html","Race Plan Viewer")]),
 ("I need paces for a threshold or tempo session.",[("run-session-generator.html","Sub-Threshold Session Generator")]),
 ("I just want a session. Pick one for me.",[("random-session-generator.html","Random Session Generator")]),
 ("How hard is my week? Is load climbing too fast?",[("hybrid-load-planner.html","Hybrid Load Planner"),("run-load-planner.html","Run Load Planner")]),
 ("I cross-trained on a bike, rower or treadmill. How much load is that?",[("cross-training-tss.html","Cross-Training TSS")]),
 ("I want working weights for a lifting scheme.",[("lift-scheme-calculator.html","1RM and Scheme Calculator")]),
 ("I want to build a training block from a race result.",[("plan-builder.html","Plan Builder")]),
]
_titles={t[1]:t[2] for t in tools}
for _q,_ls in START:
    for _f,_t in _ls: assert _titles.get(_f)==_t,(_f,_t)
startsec='    <section>\n      <h2>Start here</h2>\n      <div class="start-wrap"><ul class="start">\n'+'\n'.join(f'        <li><span>{html.escape(q)}</span><span class="links'+(' one' if len(ls)==1 else '')+'">'+''.join(f'<a href="{f}">{html.escape(t)}</a>' for f,t in ls)+'</span></li>' for q,ls in START)+'\n      </ul></div>\n    </section>\n'
PAGECSS='''
.cards { list-style:none; margin:0; padding:0; display:grid; gap:10px; }
.card { display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:10px 16px; background:var(--surface); border:1px solid var(--line); border-radius:2px; padding:14px 16px; }
.card > div { min-width:0; flex:1 1 320px; }
.card .name { font-family:var(--font-display); font-weight:600; font-size:1.25rem; text-decoration:none; }
.card .name:hover { text-decoration:underline; }
.card p { margin:2px 0 0; color:var(--muted); font-size:.92rem; }
.card .meth { font-size:.85rem; font-weight:600; letter-spacing:.04em; text-transform:uppercase; white-space:nowrap; }
.start { list-style:none; margin:0; padding:0; display:grid; gap:0; background:var(--surface); border:1px solid var(--line); border-radius:2px; }
.start-wrap { container-type:inline-size; }
.start li { display:block; padding:9px 16px 10px; }
.start li > span:first-child { color:var(--muted); font-size:.92rem; }
.start li + li { border-top:1px solid var(--line); }
.start .links { display:grid; grid-template-columns:13em 15em; gap:2px 16px; margin-top:2px; }
.start .links.one { grid-template-columns:15em; }
@container (min-width:880px) { .start li { display:flex; align-items:baseline; justify-content:space-between; gap:16px; } .start .links { margin-top:0; } .start li > span:first-child { min-width:0; } }
@media (max-width:560px) { .start .links, .start .links.one { grid-template-columns:auto; } }
.start li a { font-weight:600; text-decoration:none; white-space:nowrap; }
.start li a:hover { text-decoration:underline; }
.all { font-weight:600; font-size:.95rem; }
nav.jump { display:flex; flex-wrap:wrap; gap:8px 20px; font-family:var(--font-display); font-weight:600; letter-spacing:.04em; text-transform:uppercase; font-size:.9rem; }
h2.big { color:var(--fg); font-size:1.5rem; margin:8px 0 0; padding-top:12px; border-top:2px solid var(--fg); }
h3 { font-family:var(--font-display); font-weight:600; font-size:1.05rem; letter-spacing:.06em; text-transform:uppercase; margin:0 0 10px; color:var(--muted); }
.note { color:var(--muted); font-size:.85rem; margin:0; }
'''
def page(title,css,inner):
    return f'''<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{FONTS}
<style>{TOK}{css}</style>
<main class="wrap">
{inner}
</main>
{THEME_JS}
'''
index=page('Training Tools',PAGECSS,f'''  <header class="head">
    <div>
      <h1>Training Tools</h1>
      <p class="sub">Calculators for running sessions, race predictions, training load and lifting. Pick what you want to do, or see every tool.</p>
    </div>
    {TOGGLE}
  </header>
{startsec}  <p><a class="all" href="tools.html">See all tools &rarr;</a></p>
  <p class="note">All figures are estimates for training. Check paces against heart rate or feel.</p>''')
tools_page=page('All tools: Training Tools',PAGECSS,f'''  <header class="head">
    <div>
      <h1>All tools</h1>
      <p class="sub"><a href="index.html">&larr; Back to start</a></p>
    </div>
    {TOGGLE}
  </header>
{groups}  <p class="note">All figures are estimates for training. Check paces against heart rate or feel.</p>''')
open(f'{OUT}/index.html','w').write(index)
open(f'{OUT}/tools.html','w').write(tools_page)
open(f'{OUT}/.nojekyll','w').write('')
# method pages
mdcss='''
.doc { background:var(--surface); border:1px solid var(--line); border-radius:2px; padding:20px; }
.doc h1 { font-size:1.6rem; margin-bottom:12px; }
.doc h2 { margin:24px 0 8px; }
.doc p, .doc li { max-width:78ch; }
.doc table { border-collapse:collapse; display:block; overflow-x:auto; max-width:100%; font-variant-numeric:tabular-nums; margin:12px 0; }
.doc th, .doc td { text-align:left; padding:7px 12px; border:1px solid var(--line); vertical-align:top; }
.doc th { background:var(--surface-2); font-family:var(--font-display); letter-spacing:.05em; text-transform:uppercase; font-size:.85rem; color:var(--muted); }
.doc pre { background:var(--surface-2); padding:12px; overflow-x:auto; border-radius:2px; max-width:100%; }
.doc code { font-size:.9em; background:var(--surface-2); padding:1px 4px; border-radius:2px; }
.doc pre code { background:none; padding:0; }
.crumbs { font-size:.85rem; display:flex; flex-wrap:wrap; gap:8px 16px; }
@media (max-width:560px) { .doc { padding:14px; } }
'''
for src,out,title,desc,md,slug,grp in tools:
    body=markdown.markdown(open(f'{SRC}/methodology/{md}').read(),extensions=['tables','fenced_code'])
    page=f'''<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}: how it works</title>
{FONTS}
<style>{TOK}{mdcss}</style>
<main class="wrap">
  <header class="head">
    <nav class="crumbs"><a href="../tools.html">All tools</a><a href="../{out}">Open {html.escape(title)}</a></nav>
    {TOGGLE}
  </header>
  <article class="doc">
{body}
  </article>
</main>
{THEME_JS}
'''
    open(f'{OUT}/methods/{slug}.html','w').write(page)
print('ok')
