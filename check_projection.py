from pathlib import Path
import json
assert Path('site/cases.json').read_bytes()==Path('results/cases.json').read_bytes()
s=json.loads(Path('results/summary.json').read_text())
assert s['cases']==576 and s['conditional_valid']==552 and s['domain_unavailable']==24
html=Path('site/index.html').read_text()
assert '552 / 576' in html and 'id="ui-content"' in html and "document.getElementById('app-style')" in html
print('Saved-case projection and opening counts agree.')
