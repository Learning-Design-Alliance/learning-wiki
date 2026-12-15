import json, os, sys
sys.path.insert(0, 'scripts')
import numpy as np
import search_graph_tasks as g
changed = set(open('eval/search/graph-evidence/changed-since-retest.txt').read().split())
params = json.load(open(g.STUDY / 'params.json'))
routing = {r['id']: r for r in g.read_ndjson(g.STUDY / 'routing.ndjson')}
rank = json.load(open(g.RUNS / 'rankings.json'))
grades = g.grades_by_query()
g2 = g.G2()
out = {t: {"top50_pages_reached": 0, "relevant": 0, "changed_since_retest": 0} for t in g.EDGE_TYPES}
tot = {"test_queries": 0, "top50_not_in_S_top50": 0, "of_which_relevant": 0, "of_which_changed_since_retest": 0,
       "S_top50_not_in_G2_top50": 0, "of_which_relevant_lost": 0}
for q in g.queries():
    if q['split'] != 'test': continue
    tot['test_queries'] += 1
    fam = routing[q['id']]['router_family'] or 'B'
    p = params[fam]['G2']
    cand, s, F, sit = g2.load(q['id'], p['m'], p['hops'])
    idx = {g2.ids[c]: i for i, c in enumerate(cand)}
    G = [x for x in g2.ranked(q['id'], p) if g.answering('B', x)][:50]
    S = [x for x in rank[q['id']]['S'] if g.answering('B', x)][:50]
    gr = grades[q['id']]
    rel = lambda x: ((gr.get(x) or {}).get('grade') or 0) > 0
    for x in G:
        i = idx[x]
        for t_i, t in enumerate(g.EDGE_TYPES):
            if F[t_i, i] > 0 and p['w'][t_i] > 0:
                out[t]['top50_pages_reached'] += 1
                out[t]['relevant'] += rel(x)
                out[t]['changed_since_retest'] += x in changed
    new = [x for x in G if x not in set(S)]
    tot['top50_not_in_S_top50'] += len(new)
    tot['of_which_relevant'] += sum(map(rel, new))
    tot['of_which_changed_since_retest'] += sum(x in changed for x in new)
    lost = [x for x in S if x not in set(G)]
    tot['S_top50_not_in_G2_top50'] += len(lost)
    tot['of_which_relevant_lost'] += sum(map(rel, lost))
res = {"by_edge_type": out, **tot, "tuned_B_weights": dict(zip(g.EDGE_TYPES, params['B']['G2']['w'])),
       "pages_changed_since_retest": len(changed)}
json.dump(res, open(g.STUDY / 'edge-use.json', 'w'), indent=1)
print(json.dumps(res, indent=1))
