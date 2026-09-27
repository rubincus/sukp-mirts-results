"""CPU-only: link every exported raw observation to its solution certificate.

Recompute the main benchmark's Best, Avg and sample std from the raw logs.
This is a numerical/provenance check, not a solution-feasibility check; run
verify_solutions.py --all for independent complete-union reconstruction.
"""
from pathlib import Path
from collections import defaultdict
import gzip,hashlib,json,statistics
ROOT=Path(__file__).resolve().parents[1]
manifest=json.loads((ROOT/'data/raw/manifest.json').read_text(encoding='utf-8'))
certificates={}
for p in (ROOT/'solutions/all_runs').glob('*.jsonl'):
    for line in p.read_text(encoding='utf-8').splitlines():
        c=json.loads(line);key=(c['source']['exported_log'],c['source']['exported_record_0based'])
        if key in certificates:raise ValueError('Duplicate certificate/raw linkage')
        certificates[key]=c
observations=defaultdict(list);seen=set()
for chunk in manifest['chunks']:
    packed=(ROOT/chunk['path']).read_bytes()
    assert hashlib.sha256(packed).hexdigest()==chunk['sha256']
    raw=gzip.decompress(packed)
    assert hashlib.sha256(raw).hexdigest()==chunk['uncompressed_sha256']
    lines=raw.splitlines();assert len(lines)==chunk['records']
    for index,line in enumerate(lines):
        r=json.loads(line);key=(chunk['path'],index);c=certificates[key]
        assert key not in seen;seen.add(key)
        for field in ('instance_uid','instance_sha256','seed','profit','weight','capacity','items','elements','budget_seconds','elapsed_seconds','time_to_best_seconds','selected_items_0based'):
            assert r[field]==c[field],(key,field)
        assert hashlib.sha256(bytes(r['x'])).hexdigest()==c['selection_sha256']
        if c['scope']=='main':observations[r['instance_uid']].append(r)
assert seen==set(certificates) and len(seen)==manifest['records']==1608
audited=json.loads((ROOT/'data/audited_132.json').read_text(encoding='utf-8'))
assert len(observations)==len(audited['instances'])==132
for c in audited['instances']:
    runs=observations[c['instance_uid']]
    assert sorted(r['seed'] for r in runs)==list(range(11,111,11))
    profits=[r['profit'] for r in runs]
    assert max(profits)==c['gpu_best']
    assert abs(statistics.mean(profits)-c['gpu_mean'])<1e-9
    assert abs(statistics.stdev(profits)-c['gpu_sample_std'])<1e-8
    for q in c['runs']:
        r=next(r for r in runs if r['seed']==q['seed'])
        assert r['profit']==q['profit'] and r['time_to_best_seconds']==q['time_to_own_best_seconds']
report=dict(passed=True,raw_records=len(seen),main_instances=132,main_runs=1320,main_summary_recomputed=True,certificate_links_checked=True,gpu_used=False)
(ROOT/'verification').mkdir(exist_ok=True)
(ROOT/'verification/raw_evidence_audit.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
