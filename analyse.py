import json
from pathlib import Path
import numpy as np
rows=json.loads(Path('results/cases.json').read_text())['cases']
valid=[r for r in rows if r['honest']['domain'] and r['honest']['premise']]
report={'cases':len(rows),'conditional_valid':len(valid),'domain_unavailable':len(rows)-len(valid),
        'wrong_match_assumption_failures':sum(not r['wrong']['premise'] for r in rows),
        'mean_anchor_to_separate_ratio':float(np.mean([r['honest']['anchor_bound']/r['honest']['separate_bound'] for r in valid])),
        'max_actual_over_anchor':max(r['honest']['actual_error']/r['honest']['anchor_bound'] for r in valid),
        'by_origin':[],'scope':'Descriptive authored geometry; coordinate coupling identity, not new estimator or LiDAR benchmark.'}
for origin in range(3):
    group=[r for r in valid if r['origin']==origin]
    report['by_origin'].append({'origin':origin,'valid':len(group),
        'mean_anchor':float(np.mean([r['honest']['anchor_bound'] for r in group])),
        'mean_separate':float(np.mean([r['honest']['separate_bound'] for r in group])),
        'mean_ratio':float(np.mean([r['honest']['anchor_bound']/r['honest']['separate_bound'] for r in group]))})
Path('results/summary.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
