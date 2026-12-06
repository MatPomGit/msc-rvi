import json, hashlib, zipfile, collections, statistics as st
import numpy as np
from pathlib import Path
zpath=Path('/mnt/data/r05.zip'); z=zipfile.ZipFile(zpath); pop=z.read('decision-population.json'); d=json.loads(pop)
print('zip',hashlib.sha256(zpath.read_bytes()).hexdigest(),'population',hashlib.sha256(pop).hexdigest()); checks={l.split()[1].removeprefix('./'):l.split()[0] for l in z.read('SHA256SUMS').decode().splitlines()}; print('members',len(checks),set(checks)==set(z.namelist())-{'SHA256SUMS'},sum(hashlib.sha256(z.read(p)).hexdigest()==h for p,h in checks.items())); cases=sorted((c for r in d['rows'] for c in r['cases']),key=lambda c:c['scene']['scene_id']); print('hash encoding',d['scene_hash_encoding']); print('scene hashes',sum(hashlib.sha256(json.dumps(c['scene'],sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()==c['scene_sha256'] for c in cases));
assert len(cases)==len({c['scene']['scene_id'] for c in cases})==192
fs=[c for c in cases if c['oracle']['full_feasible']]; print('feasible',len(fs),collections.Counter(c['budget_ratio'] for c in fs)); print('label contradictions',sum(bool(c['completion_feasible_first_views'])!=c['oracle']['full_feasible'] or not set(c['completion_feasible_first_views'])<=set(c['immediately_feasible_first_views']) for c in cases)); print('first min contradictions',sum(set(c['completion_feasible_first_views'])!={i+1 for i,t in enumerate(c['oracle']['first_full_min_times_s']) if t is not None} for c in cases));
firsts='''12222542B 1BBBB54BB 12222241B 122222DAB 11C337566 11CCC7EFF 113331566 11333AEFF 11DDD2433 11DDD2DCC 11DDD3413 11DDD3D1C 115EE2544 11EEE2E4D 115EE2514 11EEE2EAD 134444D4D 1CDDDDDDD 134444D4D 1CDDDDD4D 126665F55 12FFF5FEE 126665F65 126FFEF6E 11BBB1B33 11BBB1BC3 11BBB1B33 11BBB1BC3 132883B88 13B883BHH 132883B38 13288CBCH 11EEE1E32 11EEE1E3B 11EEE3E32 11EEE3E3B 11666156F 11FFF1EFF 11666656F 11FFFFE6F 11EEE1E32 11EEE1E3B 11EEE3E32 11EEE3E3B 118881E66 11HHH1EFF 118887E66 11HHHGEFF 11AAA1A11 11AAA1AAA 11AAA1A11 11AAA1AAA 11AAA8188 1AAAA8A8H 11AAA8188 11AAA8A8H 1AAAA8A88 1AAAA8AHH 1AAAA8AA8 1AAAAHAAH 12BBB2B2B 12BBB2BBB 12BBB2B2B 12BBB2BBB 12BBB5BBB 1BBBBEBBB 12BBB5BB5 12BBBEBBE 11DDD4DDD 11DDDDDDD 11DDD4DDD 11DDDDDDD 11DDD4DDD 11DDDDDDD 11DDD4DDD 11DDDDDDD 11EEE5EEE 11EEEEEEE 11EEE5EEE 11EEEEEEE 12577757E 12E777EGE 125777EE7 12577GEEG'''.split()
h=2166136261
for c in '\n'.join(firsts): h=((h^ord(c))*16777619)&0xffffffff
print('projection hash',hex(h)); assert h==0x733d3909
assert len(firsts)==len(fs)==84 and all(len(r)==9 for r in firsts)
exposure='111011111010101011111111101011111010111110101111111110101111111011111010101010101110'
print('exposure matching',len(exposure),sum(str(int(bool(set(c['immediately_feasible_first_views'])-set(c['completion_feasible_first_views']))))==e for c,e in zip(fs,exposure)))
methods=['fixed_order','greedy_coverage','greedy_distance','fixed_weight','fuzzy_budget','feasible_greedy','gain_per_cost','receding_horizon_2','receding_horizon_3']
counts=collections.defaultdict(collections.Counter); groups=collections.defaultdict(collections.Counter); paired=collections.Counter(); byfamily=collections.defaultdict(list); bad=[]
for c,s in zip(fs,firsts):
 a0=set(c['immediately_feasible_first_views']); af=set(c['completion_feasible_first_views']); e=bool(a0-af); sid=c['scene']['scene_id']; pair=[]
 for m,x in zip(methods,s):
  n=int(x,36); a=n%9; success=n>=9
  if success and a not in af: bad.append((sid,m,a,sorted(af)))
  label='done' if success else 'missing' if a==0 else 'illegal' if a not in a0 else 'dead' if a not in af else 'viable'
  counts[m][label]+=1; groups[m,c['budget_ratio'],e][label]+=1
  if m in ('gain_per_cost','receding_horizon_3'): pair.append(success)
 paired[tuple(pair)]+=1; byfamily[sid.split('_n')[0]].append(int(pair[0])-int(pair[1]))
print('counts',dict(counts)); print('bad success',bad); print('paired',paired); print('strata', {k:v for k,v in groups.items() if k[0] in ('gain_per_cost','receding_horizon_3')}); print('family omission',[(f,100*sum(v for k,vs in byfamily.items() if k!=f for v in vs)/sum(len(vs) for k,vs in byfamily.items() if k!=f)) for f in byfamily]);
rawchecks=['15 18 20 20 21 26 26 26 18 20 20 21 26 30 30 33 18 18 18 18 21 26 26 26 18 20 18 21 21 26 26 26 20 21 18 21 15 18 18 18 30 33 26 33 21 26 26 26 18 20 18 20 26 33 30 33 21 26 26 26 18 20 18 20 26 26 26 26 20 21 20 21 20 21 20 21 30 33 30 33 21 26 26 26','18 20 18 20 30 26 30 26 21 21 21 21 33 33 33 33 18 18 18 18 26 26 26 26 21 21 21 21 26 26 26 26 21 21 21 21 18 18 18 18 33 33 33 33 26 26 26 26 20 20 20 20 33 33 33 33 26 26 26 26 20 20 20 20 26 26 26 26 21 21 21 21 21 21 21 21 33 33 33 33 26 26 26 26','82 84 63 67 129 162 103 131 88 91 71 74 174 195 136 149 80 84 68 76 139 162 130 153 90 91 76 77 157 170 119 132 84 91 72 77 80 84 68 72 169 195 145 161 157 170 132 132 84 88 72 76 187 195 153 161 157 170 130 138 84 88 72 74 162 170 130 138 91 91 72 72 91 91 72 72 195 197 157 159 144 166 132 140','270 284 173 179 558 787 370 498 297 301 190 190 827 934 497 526 267 285 194 199 609 800 397 469 287 300 203 213 655 824 438 502 287 301 203 211 272 285 194 199 826 931 521 562 674 828 442 498 266 292 190 206 810 935 533 596 659 812 459 520 284 296 200 207 748 822 442 499 300 301 190 190 300 301 190 190 907 944 546 557 780 846 406 496']
for m,s in zip(methods[5:],rawchecks):
 a=list(map(int,s.split())); print(m,len(a),sum(a),st.mean(a),st.median(a),np.quantile(a,[.25,.75]))
def fnv(s):
 h=2166136261
 for c in s: h=((h^ord(c))*16777619)&0xffffffff
 return f'{h:08x}'
assert fnv('\n'.join(c['scene']['scene_id'] for c in cases))=='2ca1e5ad'
assert fnv('\n'.join(c['scene']['scene_id'] for c in fs))=='2c70012d'
assert fnv(''.join(str(int(c['oracle']['full_feasible'])) for c in cases))=='af9c527d'
assert [fnv(s) for s in rawchecks]==['a5bfb43d','b1923e13','e42067fa','a84848a3']
hists=[{569336:1,571486:2,582049:2,588122:2,600367:1,643208:1,647450:1,672085:1,680843:1,684700:1,693551:2,699522:6,706289:2,715668:2,725315:1,726323:2,740436:1,765953:1,766852:4,799211:2,812393:1,819156:2,828123:2,831050:3,840679:1,844021:1,849204:1,852872:2,859693:3,872443:2,872454:6,872937:2,877120:3,894770:2,1000000:17},{757195:2,828123:1,833836:2,872443:2,894770:4,897502:3,1000000:70},{706289:4,765953:1,766852:3,786697:1,799211:3,800987:1,819156:1,828123:1,831050:4,844021:1,849204:2,852872:4,859693:1,868450:2,872443:2,872454:5,872937:4,884768:2,894770:1,1000000:41},{805225:2,819156:2,828123:1,831050:2,844021:2,852872:4,868450:2,872082:2,872454:6,877120:1,889031:2,894770:2,1000000:56}]
for m,h in zip(methods[5:],hists): print('coverage',m,sum(h.values()),sum(v*n for v,n in h.items())/sum(h.values())/10000)
print('all projection checks passed')
print('strict budget violations (first minima)', [(c['scene']['scene_id'],t,c['scene']['motion']['max_time_s']) for c in cases for t in c['oracle']['first_full_min_times_s'] if t is not None and t>c['scene']['motion']['max_time_s']])
for c in cases:
 if c['scene']['scene_id'] in ['decision_dev_001_n6_f55_o0_r105','decision_dev_001_n6_f55_o0_r140']: print(c['scene']['scene_id'],c['immediately_feasible_first_views'],c['completion_feasible_first_views'],c['scene']['motion']['max_time_s'])
print('stage',d['stage'],d['partition'],d['policy_evaluations'],d['seed'])
