"""Aggregate comparable runs only. Missing observations never count as zero."""
import json
from pathlib import Path
from statistics import mean
import sys

source = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('metrics.json')
rows = json.loads(source.read_text('utf-8-sig'))
keys = list(rows[0]['metrics'])
seen = set()
for r in rows:
    uid = r['case'], r['group'], r['run']
    if uid in seen or uid[1] not in ('A','B','C') or set(r['metrics']) != set(keys):
        sys.exit('duplicate run or inconsistent columns')
    seen.add(uid)
    for k, v in r['metrics'].items():
        if v is not None and (type(v) not in (int,float) or not 0 <= v < float('inf')
                              or (k in ('completed','test_pass_rate','bug_correct','cross_platform_handoff','retention') and v > 1)):
            sys.exit('invalid metric ' + k)
for case in sorted({r['case'] for r in rows}):
    for group in 'ABC':
        data = [r['metrics'] for r in rows if (r['case'],r['group']) == (case,group)]
        print(case, group)
        for key in keys:
            values = [d[key] for d in data if d[key] is not None]
            print(key, len(values), mean(values) if values else 'NA')
