"""Maintainers only: build the stored lesson template from the render scripts.

Run: python3 scripts/build_lesson_template.py OUT.js
Publish the result as widget/lesson-vN.js in the public repository and point
references/lesson-pack.md at that commit. Never change a published version."""
import sys,json,pathlib
S=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(S))
import render_lesson_widget as w, render_map_table as t, render_record as r, render_options as o
from render_map import MAPS,ARCHETYPES
heads={k:list(t.row_heads(k,m)) for k,m in MAPS.items()}
C=dict(steps=w.STEPS,results=sorted(w.RESULTS),slots=w.SLOTS,cardCss=w.CARD_CSS,mapCss=t.WIDGET_CSS,recCss=r.CSS,optCss=o.CSS,
 short=w.SHORT,wrap=w.WRAP_CSS,maps=MAPS,heads=heads,pal={k:{c:[v[1],v[2]] for c,v in p.items()} for k,p in t.PALETTE.items()},
 arch=ARCHETYPES,status=t.STATUS,neutral=t.NEUTRAL,material=t.DEFAULT_MATERIAL,greimas=t.GREIMAS_NOTE,markers=t.MARKERS)
js=(S/'lesson_template.js').open(encoding='utf-8').read().replace('/*CONST*/null',json.dumps(C,ensure_ascii=False))
pathlib.Path(sys.argv[1]).write_text(js,encoding='utf-8')
