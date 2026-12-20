#!/usr/bin/env python3
from __future__ import annotations
import argparse
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REF = ROOT / 'assets' / 'one-sheet' / 'johari-contrarian-gold-standard.png'


def base_fixture(title, name, headline, question):
    return {
        'mode':'johari_contrarian',
        'title':title,
        'student_name':name,
        'date':'October 15, 2026',
        'frame':{'headline':headline,'question':question},
        'summary':'The visible crisis combines market pressure with a deeper transfer of authority. The exercise tests whether the dominant explanation is sufficient, which knowledge gaps matter, and what signals would raise or lower confidence in competing interpretations.',
        'image_caption':'Illustrative hero used for renderer regression testing.',
        'hero_banner':'FROM CENTRAL CONTROL TO SHARED AUTHORITY',
        'johari_context':{'self':'Institution','others':'users / partners'},
        'johari':{
            'arena':['Visible demand decline','Public strategy reset','Known channel friction','Existing recovery efforts'],
            'blindspot':['Local meaning gaps','Partner trust erosion','Unseen adoption barriers remain'],
            'facade':['Legacy success narrative','Control framed as consistency','Scale treated as relevance'],
            'unknown':['Future adoption pathway','Durable trust mechanism','Whether decentralization scales globally']
        },
        'movement_note':'Several issues once treated as hidden have moved toward Arena as leadership publicly acknowledges them.',
        'contrarian_techniques':[
            {'technique':'OUTSIDE-IN','counter_case':'The apparent failure may reflect a category transition in which specialist evidence and local intermediaries gain authority.','support_indicators':['Independent validation and specialist adoption rise'],'falsifiers':['Legacy scale regains trust without structural change']},
            {'technique':"DEVIL'S ADVOCACY",'counter_case':'The crisis may be materially earned through channel conflict and price decisions rather than a broad cultural rejection.','support_indicators':['Partner terms and service outcomes improve'],'falsifiers':['Partner exits continue despite corrective actions']},
            {'technique':'RED TEAM','counter_case':'A global narrative may be misreading regional codes; locally authored products and language could become the real recovery mechanism.','support_indicators':['Local-first launches gain organic adoption'],'falsifiers':['Global templates recover share across regions']},
            {'technique':'EDGE SUBCULTURES','counter_case':'Status may be migrating toward durability, modification, expertise, and repair rather than legacy symbolic scarcity.','support_indicators':['Repair and specialist communities expand'],'falsifiers':['Scarcity-led demand returns across cohorts']},
            {'technique':'OWNERSHIP LENS','counter_case':'Credibility may depend on shared authorship and economic participation rather than representation or endorsement alone.','support_indicators':['Revenue-sharing and co-owned initiatives expand'],'falsifiers':['Symbolic collaborations restore trust by themselves']}
        ],
        'evidence_signals':[
            {'label':'RECOVERY POCKET','detail':'One technical category shows sustained growth despite wider weakness.','status':'support'},
            {'label':'PARTNER REBUILD','detail':'Distribution partners regain a visible role in market strategy.','status':'support'},
            {'label':'LOCAL RESET','detail':'Decision-making and product authorship move closer to local markets.','status':'support'},
            {'label':'LEGACY WEAKNESS','detail':'Older symbolic products require heavier discounting and generate weaker heat.','status':'falsifier'},
            {'label':'TECHNICAL PROOF','detail':'Specialist communities increasingly evaluate outcomes, construction, and use case.','status':'support'},
            {'label':'CARE SIGNALS','detail':'Durability and repair discourse grows, but adoption remains uneven.','status':'mixed'}
        ],
        'key_tension':{
            'left':'CENTRALIZED SYMBOLIC AUTHORITY','left_note':'Scale, legacy, celebrity, and one-voice narrative control.',
            'right':'DISTRIBUTED CULTURAL AUTHORITY','right_note':'Outcome proof, local authorship, trusted intermediaries, and shared ownership.'
        },
        'next_moves':[
            {'label':'TRANSPARENCY','note':'Publish independent evidence and outcomes.'},
            {'label':'PARTNERSHIP','note':'Improve terms and co-create locally.'},
            {'label':'LOCAL AUTHORITY','note':'Move decisions closer to context.'},
            {'label':'DURABILITY','note':'Track repair, service, and longevity.'},
            {'label':'SHARED OWNERSHIP','note':'Test equity and revenue participation.'}
        ],
        'takeaway':'The crisis is best treated as an authority redistribution. Recovery depends on proving value through multiple trusted systems rather than assuming the institution itself is sufficient evidence of legitimacy.',
        'confidence':'Moderate',
        'sources':['Fixture Source A (2026)','Fixture Source B (2026)','Fixture Source C (2026)'],
        'footer':'ANALYZING TRENDS FALL 2026'
    }


def run(cmd):
    subprocess.run([str(x) for x in cmd], check=True)


def main():
    ap=argparse.ArgumentParser(description='Run Johari/Contrarian layout regression fixtures.')
    ap.add_argument('--outdir')
    args=ap.parse_args()
    if args.outdir:
        outdir=Path(args.outdir); outdir.mkdir(parents=True,exist_ok=True)
        temp_ctx=None
    else:
        temp_ctx=tempfile.TemporaryDirectory(prefix='one-sheet-regression-')
        outdir=Path(temp_ctx.name)

    hero=outdir/'hero.png'
    ref=Image.open(REF).convert('RGB')
    ref.crop((407,18,1006,471)).save(hero)

    fixtures=[
        base_fixture('NIKE','Tim Stock','LEGITIMACY SHOCK','OR REPOSITIONING WINDOW?'),
        base_fixture('CAMPUS AI TRUST','Alexandra Martinez-Santana','AUTHORITY MIGRATION','WHO DECIDES WHAT COUNTS AS LEARNING?'),
        base_fixture('URBAN NIGHTLIFE SAFETY','Li Wei','TRUST INFRASTRUCTURE','CAN SAFETY SCALE WITHOUT OVER-CONTROL?'),
    ]

    outputs=[]
    for i,data in enumerate(fixtures,1):
        jp=outdir/f'fixture-{i}.json'; png=outdir/f'fixture-{i}.png'
        jp.write_text(json.dumps(data,indent=2)+'\n')
        run([sys.executable,HERE/'validate_content.py',jp])
        run([sys.executable,HERE/'render_one_sheet.py',jp,'--hero',hero,'--out',png])
        run([sys.executable,HERE/'validate_johari_visual.py',png])
        outputs.append((jp,png))

    # Metadata-only regression on first fixture.
    old_json,old_png=outputs[0]
    new_json=outdir/'fixture-1-name-update.json'; new_png=outdir/'fixture-1-name-update.png'
    run([sys.executable,HERE/'update_metadata.py',old_json,'--student-name','Taylor Morgan','--out',new_json])
    run([sys.executable,HERE/'render_one_sheet.py',new_json,'--hero',hero,'--out',new_png])
    run([sys.executable,HERE/'verify_metadata_only_edit.py','--old-json',old_json,'--new-json',new_json,'--old-image',old_png,'--new-image',new_png])

    print('REGRESSION SUITE: PASS')
    print('fixtures:', len(fixtures))
    print('output:', outdir)
    if temp_ctx is not None:
        temp_ctx.cleanup()


if __name__=='__main__':
    main()
