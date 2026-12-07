#!/usr/bin/env python3
"""Read-only first-action reanalysis of archived R05/R06 (no simulation)."""
import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from zipfile import ZipFile

ARCHIVE_BLOB = 'cb03c57cdde885c9e0d53ad9c55819e5b4d41383'
POP_ZIP_SHA = '3b3c9d4f5da790be44748d28eeee915561d6480996ae25027396618e15adb8c7'
POP_JSON_SHA = 'e8cffba110dd20e81f90fd2df7d8f3eb037092663ae4f4ac604eafd790a723c3'
METHODS = ('fixed_order', 'greedy_coverage', 'greedy_distance', 'fixed_weight',
           'fuzzy_budget', 'feasible_greedy', 'gain_per_cost',
           'receding_horizon_2', 'receding_horizon_3')
FIELDS = ('completed', 'dead_end_first_action', 'failure_after_viable_first_action',
          'illegal_first_attempt', 'no_first_action')
EXPECTED = ((0,30,34,20,0),(9,23,38,14,0),(62,0,22,0,0),
            (62,4,18,0,0),(62,4,18,0,0),(17,28,39,0,0),
            (70,4,10,0,0),(41,22,21,0,0),(56,24,4,0,0))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_population(path):
    require(hashlib.sha256(path.read_bytes()).hexdigest() == POP_ZIP_SHA, 'R05 ZIP hash mismatch')
    with ZipFile(path) as archive:
        checks = dict((line.split()[1].removeprefix('./'), line.split()[0])
                      for line in archive.read('SHA256SUMS').decode().splitlines())
        require(len(checks) == 98 and set(checks) == set(archive.namelist()) - {'SHA256SUMS'}, 'R05 member list mismatch')
        require(all(hashlib.sha256(archive.read(p)).hexdigest() == h for p, h in checks.items()), 'R05 member hash mismatch')
        raw = archive.read('decision-population.json')
    require(hashlib.sha256(raw).hexdigest() == POP_JSON_SHA, 'R05 population hash mismatch')
    cases = [c for row in json.loads(raw)['rows'] for c in row['cases']]
    require(len(cases) == 192, 'Expected 192 cases')
    idx = {c['scene']['scene_id']: c for c in cases}
    require(len(idx) == len(cases), 'Duplicate scene identifier')
    for case in cases:
        raw_scene = json.dumps(case['scene'], sort_keys=True, separators=(',', ':'), allow_nan=False).encode()
        require(hashlib.sha256(raw_scene).hexdigest() == case['scene_sha256'], 'Scene hash mismatch')
    return idx


def load_full_archive(path, population):
    raw = path.read_bytes()
    require(hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest() == ARCHIVE_BLOB, 'R06 Git blob mismatch')
    data = json.loads(raw)
    require(data['archive_sha256'] == POP_ZIP_SHA and data['population_sha256'] == POP_JSON_SHA, 'R05/R06 provenance mismatch')
    rows = data['rows']
    require(len(rows) == 1728 and len({(r['scene_id'],r['method']) for r in rows}) == 1728, 'R06 pairing mismatch')
    require(set(population) == {r['scene_id'] for r in rows}, 'Scene join mismatch')
    for r in rows:
        c = population[r['scene_id']]
        require(r['method'] in METHODS and r['feasible'] == c['oracle']['full_feasible'] and r['ratio'] == c['budget_ratio'], 'R06 case label mismatch')
        require(not r['success'] or r['feasible'], 'Success in infeasible case')
        if r['feasible']:
            require(r['order_sensitive'] == bool(set(c['immediately_feasible_first_views']) - set(c['completion_feasible_first_views'])), 'Exposure label mismatch')
    return [(r['scene_id'],r['method'],r['route'][0] if r['route'] else 0,r['success']) for r in rows if r['feasible']]


def load_projection(path):
    # Compact derived projection, checked against the connector-side extraction.
    raw = path.read_bytes()
    fnv, weighted = 2166136261, 0
    for i, x in enumerate(raw):
        fnv = ((fnv ^ x) * 16777619) & 0xffffffff
        weighted = (weighted + x * (i+1)) & 0xffffffff
    require((len(raw), fnv, weighted) == (4284, 0x72130450, 0x26c811d7), 'Projection transfer checksum mismatch')
    records = []
    for line in raw.decode('ascii').splitlines():
        sid, values = line.split()
        require(len(values) == 2*len(METHODS), 'Invalid projection width')
        for i, method in enumerate(METHODS):
            require(values[2*i+1] in '01', 'Invalid outcome flag')
            records.append((sid, method, int(values[2*i]), values[2*i+1] == '1'))
    return records


def classify(records, population):
    feasible = {sid: c for sid, c in population.items() if c['oracle']['full_feasible']}
    require(len(feasible) == 84 and {(s,m) for s,m,_,_ in records} == {(s,m) for s in feasible for m in METHODS} and len(records) == 756, 'Incomplete feasible pairing')
    counts = defaultdict(Counter)
    strata = defaultdict(Counter)
    for sid, method, first, success in records:
        c = feasible[sid]
        a0, af = set(c['immediately_feasible_first_views']), set(c['completion_feasible_first_views'])
        require(af and af <= a0, 'Invalid oracle sets')
        require(not success or first in af, 'Completed run with nonviable first action')
        label = ('completed' if success else 'no_first_action' if first == 0 else
                 'illegal_first_attempt' if first not in a0 else 'dead_end_first_action' if first not in af else 'failure_after_viable_first_action')
        counts[method][label] += 1
        strata[(method, c['budget_ratio'], bool(a0-af))][label] += 1
    require(tuple(tuple(counts[m][f] for f in FIELDS) for m in METHODS) == EXPECTED, 'Published outcome decomposition mismatch')
    return {'counts': {m: {f:counts[m][f] for f in FIELDS} for m in METHODS},
            'strata': [{'method':m,'budget_ratio':b,'exposed':e,**{f:c[f] for f in FIELDS}} for (m,b,e),c in sorted(strata.items())]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--population',type=Path,required=True)
    sources=parser.add_mutually_exclusive_group(required=True)
    sources.add_argument('--archive',type=Path,help='Exact immutable R06 JSON (preferred)')
    sources.add_argument('--projection',type=Path,help='Derived first-action projection; not a replacement for full archive check')
    parser.add_argument('--out',type=Path)
    args=parser.parse_args()
    pop=load_population(args.population)
    result=classify(load_full_archive(args.archive,pop) if args.archive else load_projection(args.projection),pop)
    result['evidence_mode']='full_archive' if args.archive else 'derived_projection'
    result['verified_population_members']=98
    result['verified_scene_hashes']=192
    result['feasible_policy_records']=756
    output=json.dumps(result,indent=2,allow_nan=False)+'\n'
    if args.out:
        args.out.write_text(output,encoding='utf-8')
    print('PASS: first-action decomposition ('+result['evidence_mode']+').')
    for m,c in result['counts'].items():
        print(m,c)


if __name__ == '__main__':
    main()
