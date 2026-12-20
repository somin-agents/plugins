#!/usr/bin/env python3
"""Turn validated insight chains into creative concepts (copy + visual idea), then draw them as
schematic wireframes.

  python3 concepts.py build
      reads chains_*.json (recent-window chains) and ws_chains.json, writes
      expr/concepts_chains.json + expr/pillar_map_chains.json   (pillar ids 1..N)
      expr/concepts_ws.json     + expr/pillar_map_ws.json       (pillar ids 101..)
      One pillar per chain, one TOFU / MOFU / BOFU concept per pillar: keys P<pillar>-T-01, -M-01, -B-01.
      Every concept carries the chain's hook, a caption (body) and a visual idea taken from the chain itself.
      Claude then reviews and enriches expr/concepts_*.json (visual scene, layout, format) before drawing.

  python3 concepts.py schematic [--theme theme.json]
      draws one schematic wireframe per concept into expr/renders/<key>.png with the creative-concepts skill's
      schematic.py.

  python3 concepts.py status
      lists keys with no visual in expr/renders/ (png > 10 KB).
"""
import json, glob, os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cfg import RUN

EX = RUN + 'expr/'
os.makedirs(EX + 'renders', exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMATIC = os.path.normpath(os.path.join(HERE, '..', '..', 'creative-concepts', 'scripts', 'schematic.py'))

def chains_files():
    return sorted(f for f in glob.glob(RUN + 'chains_*.json'))

def to_concepts(chains, start):
    out, pm = [], {}
    for i, c in enumerate(sorted(chains, key=lambda c: c['key'])):
        pid = start + i; pm[c['key']] = pid
        ins = c['insight']; quote = ins.get('quote') or c['title']
        cs = []
        for st, k in (('TOFU', 'T'), ('MOFU', 'M'), ('BOFU', 'B')):
            b = c['build'][st]; cc = b['concept']
            x = {'key': f'P{pid}-{k}-01', 'type': st, 'subtype': cc['subtype'], 'hook': cc['hook'],
                 'body': cc.get('tagline') or b.get('idea') or '', 'format': '4:5',
                 'visual': {'layout': 'photo', 'scene': b.get('idea') or cc.get('tagline') or '',
                            'text_zone': 'bottom'},
                 'evidence': b.get('refs') or b.get('evidence') or []}
            if st == 'BOFU' and (b.get('cta') or cc.get('cta')): x['cta'] = b.get('cta') or cc.get('cta')
            cs.append(x)
        out.append({'pillar_id': pid, 'pillar': c['title'], 'chain_key': c['key'],
                    'insight': {'quote': quote, 'theme_id': ins.get('theme_id'), 'persona': ins.get('persona'),
                                'tension': ins.get('tension')}, 'concepts': cs})
    return {'insights': out}, pm

def concept_files():
    return [f for f in (EX + 'concepts_chains.json', EX + 'concepts_ws.json') if os.path.exists(f)]

cmd = sys.argv[1] if len(sys.argv) > 1 else ''
if cmd == 'build':
    theme = json.load(open(RUN + 'theme.json')) if os.path.exists(RUN + 'theme.json') else {}
    CH = [c for f in chains_files() for c in json.load(open(f))]
    for name, chains, start in (('chains', CH, 1), ('ws', json.load(open(RUN + 'ws_chains.json')) if os.path.exists(RUN + 'ws_chains.json') else [], 101)):
        if not chains: continue
        cj, pm = to_concepts(chains, start); cj['brand'] = theme.get('name', '')
        json.dump(cj, open(EX + f'concepts_{name}.json', 'w'), ensure_ascii=False, indent=1)
        json.dump(pm, open(EX + f'pillar_map_{name}.json', 'w'), indent=1)
        print(f'concepts_{name}:', len(cj['insights']), 'pillars,', 3 * len(cj['insights']), 'concepts')
elif cmd == 'schematic':
    th = sys.argv[sys.argv.index('--theme') + 1] if '--theme' in sys.argv else None
    tfile = None
    if th or os.path.exists(RUN + 'theme.json'):
        T = json.load(open(th or RUN + 'theme.json')); L = T.get('light', {})
        tfile = EX + '_schematic_theme.json'
        json.dump({'name': T.get('name', ''), 'paper': L.get('surface', '#FFFFFF'), 'ink': L.get('ink', '#16201F'),
                   'accent': L.get('accent', '#2DBF9C'), 'soft': L.get('accent-soft', '#EEF2F1')}, open(tfile, 'w'))
    if not os.path.exists(SCHEMATIC): sys.exit('creative-concepts/scripts/schematic.py not found next to this skill')
    for f in concept_files():
        a = [sys.executable, SCHEMATIC, '--concepts', f, '--out', EX + 'renders']
        if tfile: a += ['--theme', tfile]
        subprocess.run(a, check=True)
elif cmd == 'status':
    keys = [c['key'] for f in concept_files() for ins in json.load(open(f))['insights'] for c in ins['concepts']]
    miss = [k for k in keys if not (os.path.exists(EX + f'renders/{k}.png') and os.path.getsize(EX + f'renders/{k}.png') > 10_000)]
    print('concepts', len(keys), 'with visuals', len(keys) - len(miss), 'missing', len(miss), miss[:40])
else:
    sys.exit(__doc__)
