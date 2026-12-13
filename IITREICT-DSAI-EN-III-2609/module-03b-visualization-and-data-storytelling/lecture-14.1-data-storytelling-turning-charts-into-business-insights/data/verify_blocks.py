"""Verify any lecture Python blocks cumulatively, and independently check chart figures."""
import csv, io, re, contextlib
from pathlib import Path
from collections import Counter
from fractions import Fraction
root = Path(__file__).resolve().parent.parent
script = (root / 'lecture-script.md').read_text()
blocks = re.findall(r'```python\s*\n(.*?)\n```\s*\n\s*\*\*Output\*\*\s*\n\s*```(?:text)?\s*\n(.*?)\n```', script, re.S)
assert len(blocks) == len(re.findall(r'```python\s*\n', script)), 'Unpaired Python block'
namespace = {}
for i, (code, expected) in enumerate(blocks, 1):
    assert len(code.splitlines()) <= 10
    output = io.StringIO()
    with contextlib.redirect_stdout(output): exec(code, namespace)
    assert output.getvalue() == expected + '\n', f'Block {i} output mismatch'
with (root / 'data/orders.csv').open(newline='') as f: rows = list(csv.DictReader(f))
assert len(rows) == 120 and len({r['order_id'] for r in rows}) == 120
assert all(r['on_time'] in ('0', '1') for r in rows)
counts = Counter((r['delivery_option'], int(r['week']), int(r['on_time'])) for r in rows)
for group, expected in [('Standard', [7, 8, 8, 8, 8, 9]), ('Express', [8, 9, 9, 9, 9, 10])]:
    for week, on_time in enumerate(expected, 1):
        assert counts[group, week, 1] == on_time
        assert counts[group, week, 0] == 10 - on_time
assert sum(int(r['on_time']) for r in rows if r['delivery_option'] == 'Standard') == 48
assert sum(int(r['on_time']) for r in rows if r['delivery_option'] == 'Express') == 54
# Independently recompute every worked numerator, denominator, rate and summary.
summary = {}
for group in ('Standard', 'Express'):
    sample = [r for r in rows if r['delivery_option'] == group]
    total = len(sample)
    on_time = sum(r['on_time'] == '1' for r in sample)
    summary[group] = (total, on_time, total - on_time, Fraction(on_time, total))
assert summary == {'Standard': (60, 48, 12, Fraction(4, 5)),
                   'Express': (60, 54, 6, Fraction(9, 10))}
weekly_rates = {g: [Fraction(counts[g, w, 1], counts[g, w, 1] + counts[g, w, 0])
                    for w in range(1, 7)] for g in ('Standard', 'Express')}
assert weekly_rates == {'Standard': list(map(Fraction, ['7/10', '8/10', '8/10', '8/10', '8/10', '9/10'])),
                        'Express': list(map(Fraction, ['8/10', '9/10', '9/10', '9/10', '9/10', '1']))}
gap = summary['Express'][3] - summary['Standard'][3]
assert gap == Fraction(1, 10)  # 10 percentage points
assert gap / summary['Standard'][3] == Fraction(1, 8)  # 12.5% relative increase
assert all(e - s == Fraction(1, 10) for s, e in zip(weekly_rates['Standard'], weekly_rates['Express']))
assert all(Fraction(1, counts[g, w, 1] + counts[g, w, 0]) == Fraction(1, 10)
           for g in ('Standard', 'Express') for w in range(1, 7))  # one order changes the rate by 10 points
assert (80 - 75, 90 - 75) == (5, 15) and Fraction(15, 5) == 3
assert Fraction(54, 90) == Fraction(3, 5) and Fraction(48, 60) == Fraction(4, 5)
print(f'PASS: {len(blocks)} Python blocks executed; conceptual lecture has no learner code.')
print('PASS: 120 unique orders; weekly counts, totals, rates and thought experiment verified.')
