from itertools import combinations
import csv
import json
from collections import Counter
from pathlib import Path

base = Path(__file__).parent
sources = json.loads((base / 'fields.json').read_text(encoding='utf-8'))
with (base / 'argus-source-macros.csv').open(encoding='utf-8-sig', newline='') as stream:
    rows = list(csv.reader(stream))[1:]
expected = [[s['name'], key, macro, role, 'https://argustrack.net/docs/blog/' + s['slug'] + '-tracking.html']
            for s in sources for key, macro, role in s['fields']]
if expected != rows or len(set(s['slug'] for s in sources)) != len(sources):
    raise ValueError('Check duplicate sources or differences between the exports')
print(len(sources), 'sources,', len(rows), 'rows', Counter(row[3] for row in rows))
print(len({row[2] for row in rows if row[3] == 'External ID'}), 'distinct external ID placeholders')
print(Counter(tuple(sorted({role for key, macro, role in s['fields']})) for s in sources))

complete = []
for source in sources:
    fields = {role: macro for _, macro, role in source['fields']}
    if fields.get('External ID') and fields.get('Cost'):
        complete.append((fields['External ID'], fields['Cost']))
pairs = Counter((a == b, x == y) for (a, x), (b, y) in combinations(complete, 2))
print(sum(pairs.values()), 'pairs with both fields,',
      pairs[True, True] + pairs[True, False], 'matching ID placeholders,',
      pairs[True, False], 'matching ID but different cost placeholders')
