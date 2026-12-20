#!/usr/bin/env python3
"""Kertas Potong: build the HyperFrames project from the scene source.

Inputs (all inside the project):
  frames/scenes_src.html   hand-built SVG scenes (one <svg id="sNN"> per scene)
  build/dump_dom.html      the rendered DOM of scenes_src.html (make it with build/dump.sh)
  build/script.json        {"s01": "VO text of scene 1", ...}  (scene order = key order)
  build/scenes_js.py       GSAP per scene, cued to the VO with V(absolute seconds)
  build/beats.json         {"s01": seconds, ...} real scene lengths measured from the VO (optional)
  hf/assets/vo.mp3         the voice-over, untouched (optional until it exists)

Output: hf/compositions/sNN.html and hf/index.html.
Re-run after any change:  /usr/bin/python3 build/build.py
"""
import re, json, os, sys, subprocess

BUILD = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BUILD)
HF = os.path.join(ROOT, 'hf')
sys.path.insert(0, BUILD)
from scenes_js import JS

dump_path = os.path.join(BUILD, 'dump_dom.html')
if not os.path.exists(dump_path):
    sys.exit('build/dump_dom.html missing: run build/dump.sh first')
dump = open(dump_path, encoding='utf-8').read()

TEXT = json.load(open(os.path.join(BUILD, 'script.json'), encoding='utf-8'))
IDS = list(TEXT)
MINDUR = {}          # optional floor per scene for the estimate, e.g. {"s02": 5.5}
SLIDE = 0.6          # slide-left transition length
HOLD_END = 2.5       # extra hold on the last scene when it is still estimated

beats_path = os.path.join(BUILD, 'beats.json')
over = json.load(open(beats_path)) if os.path.exists(beats_path) else {}

def est(sid):
    """Estimate a scene length from its words when the VO is not measured yet."""
    t = TEXT[sid]
    w = len(t.split()); n = len(re.findall(r'[.,]', t))
    return max(MINDUR.get(sid, 4.5), round(w / 2.8 + 0.35 * n + 0.3, 1))

DUR = {s: over.get(s, est(s)) for s in IDS}
if IDS[-1] not in over:
    DUR[IDS[-1]] += HOLD_END

missing = [s for s in IDS if s not in JS]
if missing:
    sys.exit('scenes_js.py has no JS for: ' + ', '.join(missing))

# ---- shared <defs>: copied into every scene with a per-scene prefix (ids must be unique)
defs = re.search(r'<defs>(.*?)</defs>', dump, re.S).group(1)
def_ids = re.findall(r'\bid="([\w-]+)"', defs)

def prefix(markup, sid):
    p = sid + '-d-'
    for d in def_ids:
        markup = markup.replace('url(#%s)' % d, 'url(#%s%s)' % (p, d))
        markup = markup.replace('href="#%s"' % d, 'href="#%s%s"' % (p, d))
        markup = markup.replace('id="%s"' % d, 'id="%s%s"' % (p, d))
    return markup

PRELUDE = r'''
const ID="__ID__", D=__D__, e=__E__, FIRST=__FIRST__, S0=__S0__;
const V=t=>t-S0;
const tl=gsap.timeline({paused:true});
const S="#"+ID+"-svg ";
const q=s=>Array.from(document.querySelectorAll(S+s));
const p=f=>e+f*(D-e-0.5);
const figs=q(".figw");
const tg=pre=>q("g.tag").find(g=>g.textContent.trim().startsWith(pre))||null;
const popTag=(el,t)=>{ if(!el) return; tl.fromTo(el,{opacity:0,scale:.7,transformOrigin:"50% 50%"},{opacity:1,scale:1,duration:.45,ease:"back.out(1.6)"},t); };
const popFig=(el,t,dx=0,dy=36,dur=.6)=>{ if(!el) return; const o=el.getAttribute("data-fx")+" "+el.getAttribute("data-fy");
  tl.fromTo(el,{opacity:0,x:dx,y:dy,scale:.88,svgOrigin:o},{opacity:1,x:0,y:0,scale:1,svgOrigin:o,duration:dur,ease:"back.out(1.25)"},t); };
const capIn=t=>{ const c=q(".cap"); if(c.length) tl.fromTo(c,{opacity:0,y:34},{opacity:1,y:0,duration:.55,ease:"power3.out"},t); };
const hdr=t=>{
  tl.fromTo(S+".hd-chip",{opacity:0,y:-36,scale:.8,transformOrigin:"50% 50%"},{opacity:1,y:0,scale:1,duration:.5,ease:"back.out(1.5)"},t);
  tl.fromTo(S+".hd-title",{opacity:0,x:-40},{opacity:1,x:0,duration:.55,ease:"power3.out"},t+.12);
  tl.fromTo(S+".hd-sub",{opacity:0,x:-30},{opacity:1,x:0,duration:.5,ease:"power3.out"},t+.3);
  tl.fromTo(S+".hd-dots",{opacity:0},{opacity:1,duration:.5},t+.4);
};
// slide-left: incoming scene from the right, outgoing scene parallaxes 220 px left
if(!FIRST){ tl.fromTo("#"+ID+"-wrap",{x:1920},{x:0,duration:__SL__,ease:"power2.inOut"},0); }
tl.fromTo("#"+ID+"-svg",{scale:1,transformOrigin:"50% 50%"},{scale:1.025,duration:D+__SL__,ease:"none"},0);
tl.fromTo("#"+ID+"-wrap",{x:0},{x:-220,duration:__SL__,ease:"power2.inOut",immediateRender:false},D);
'''

POST = r'''
window.__timelines=window.__timelines||{};
window.__timelines["__ID__"]=tl;
'''

TEMPLATE = '''<template>
  <style>
    #root{position:absolute;inset:0;overflow:hidden}
    #root .wrap{position:absolute;left:0;top:0;width:1920px;height:1080px;will-change:transform}
    #root svg{display:block;position:absolute;left:0;top:0;width:1920px;height:1080px}
    #root .edge{position:absolute;left:-70px;top:0;width:70px;height:1080px;background:linear-gradient(90deg,rgba(40,28,18,0),rgba(40,28,18,.34))}
    #root text{font-family:'Poppins',sans-serif}
  </style>
  <div id="root" data-composition-id="__ID__" data-width="1920" data-height="1080">
    <div class="wrap" id="__ID__-wrap">
      __EDGE__
      __SVG__
    </div>
  </div>
  <script>
__JS__
  </script>
</template>
'''

os.makedirs(os.path.join(HF, 'compositions'), exist_ok=True)
starts, t = {}, 0.0
for sid in IDS:
    starts[sid] = round(t, 2)
    t += DUR[sid]
TOTAL = round(t, 2)

report = []
for i, sid in enumerate(IDS):
    a = dump.index('<svg id="%s"' % sid)
    b = dump.index('</svg>', a) + 6
    svg = dump[a:b]
    # the scene svg id must differ from the host clip id
    svg = svg.replace('<svg id="%s" class="frame"' % sid, '<svg id="%s-svg" class="frame"' % sid, 1)
    open_end = svg.index('>') + 1
    svg = svg[:open_end] + '<defs>' + defs + '</defs>' + svg[open_end:]
    svg = prefix(svg, sid)
    first = (i == 0)
    e = 0.25 if first else 0.5
    js = PRELUDE + JS[sid] + POST
    js = (js.replace('__ID__', sid).replace('__D__', str(DUR[sid])).replace('__E__', str(e))
            .replace('__FIRST__', 'true' if first else 'false').replace('__S0__', str(starts[sid]))
            .replace('__SL__', str(SLIDE)))
    js = js.replace('\n', '\n    ')
    html = (TEMPLATE.replace('__ID__', sid).replace('__SVG__', svg)
            .replace('__EDGE__', '' if first else '<div class="edge"></div>').replace('__JS__', js))
    open(os.path.join(HF, 'compositions', sid + '.html'), 'w', encoding='utf-8').write(html)
    report.append((sid, starts[sid], DUR[sid], svg.count('class="tag cap"'), len(re.findall(r'class="figw"', svg))))

# every tg('prefix') in scenes_js.py must match a tag in its scene
for sid in IDS:
    a = dump.index('<svg id="%s"' % sid); b = dump.index('</svg>', a)
    txt = re.sub(r'<[^>]+>', '', dump[a:b]).replace('&amp;', '&')
    for m in re.finditer(r"tg\('([^']+)'\)", JS[sid]):
        if m.group(1) not in txt:
            print('MISSING TAG', sid, m.group(1))

# ---- root index.html
vo = os.path.join(HF, 'assets', 'vo.mp3')
audio = ''
if os.path.exists(vo):
    vdur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', vo],
                                capture_output=True, text=True).stdout.strip())
    audio = ('      <audio id="vo" src="assets/vo.mp3" data-start="0" data-duration="%.2f" '
             'data-track-index="9" data-volume="1"></audio>' % vdur)
    if vdur > TOTAL:
        print('NOTE: VO (%.2f s) is longer than the scenes (%.2f s): fill build/beats.json' % (vdur, TOTAL))

hosts = []
for i, sid in enumerate(IDS):
    last = (i == len(IDS) - 1)
    slot = DUR[sid] + (0 if last else SLIDE)
    hosts.append(
      '      <div id="%s" class="clip" data-composition-id="%s" data-composition-src="compositions/%s.html"\n'
      '           data-start="%s" data-duration="%s" data-track-index="%d" data-track-kind="graphics"\n'
      '           data-width="1920" data-height="1080" style="z-index:%d"></div>'
      % (sid, sid, sid, starts[sid], round(slot, 2), 1 + (i % 2), i + 1))

index = '''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@500;600;700;800&display=swap" rel="stylesheet" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      *{margin:0;padding:0;box-sizing:border-box}
      html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#F4EBD6}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="%s" data-width="1920" data-height="1080">
%s
%s
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = gsap.timeline({ paused: true });
    </script>
  </body>
</html>
''' % (TOTAL, '\n'.join(hosts), audio)
open(os.path.join(HF, 'index.html'), 'w', encoding='utf-8').write(index)

print('scene start dur caps figs')
for r in report:
    print(*r)
print('TOTAL', TOTAL, '=', int(TOTAL // 60), 'm', round(TOTAL % 60, 1), '| measured:', len(over), 'of', len(IDS))
