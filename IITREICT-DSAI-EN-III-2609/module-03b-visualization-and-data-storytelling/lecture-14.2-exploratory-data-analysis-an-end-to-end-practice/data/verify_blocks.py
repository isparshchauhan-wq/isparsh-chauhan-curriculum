"""Execute all lesson Python fences cumulatively and compare their outputs."""
from pathlib import Path
import contextlib
import io
import re
import sys

root = Path(__file__).resolve().parent.parent
import os
os.chdir(root)
text = (root / 'lecture-script.md').read_text()
pattern = r'```python\n(.*?)\n```\s*\*\*Output\*\*\s*```text\n(.*?)\n```'
pairs = re.findall(pattern, text, flags=re.S)
count = len(re.findall(r'```python\n', text))
if len(pairs) != count or not count:
    raise SystemExit(f'Unmatched Python blocks: {len(pairs)} of {count}')
namespace = {}
for index, (code, expected) in enumerate(pairs, 1):
    if len(code.splitlines()) > 10:
        raise SystemExit(f'Block {index} exceeds 10 lines')
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        exec(compile(code, f'lecture block {index}', 'exec'), namespace)
    actual = output.getvalue()
    expected_output = expected + '\n'
    if actual != expected_output:
        print(f'Block {index} output mismatch\nExpected: {expected_output!r}\nActual: {actual!r}', file=sys.stderr)
        sys.exit(1)
print(f'PASS: {count} cumulative Python blocks and exact outputs')
