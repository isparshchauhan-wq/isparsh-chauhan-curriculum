"""Run from any directory: python data/verify_blocks.py; requires pandas."""
from pathlib import Path
import contextlib
import io
import os
import re

root = Path(__file__).resolve().parent.parent
os.chdir(root)
text = (root / 'lecture-script.md').read_text(encoding='utf-8')
pattern = r'```python\n(.*?)\n```\n\n\*\*Output\*\*\n\n```\n(.*?)\n```'
blocks = re.findall(pattern, text, flags=re.S)
assert blocks and len(blocks) == len(re.findall(r'^```python\s*$', text, re.M)), 'unpaired Python block'
namespace = {}
for number, (code, expected) in enumerate(blocks, 1):
    assert len(code.splitlines()) <= 10, f'block {number} exceeds 10 lines'
    actual = io.StringIO()
    with contextlib.redirect_stdout(actual):
        exec(compile(code, f'<block {number}>', 'exec'), namespace)
    assert actual.getvalue().rstrip('\n') == expected, f'block {number}: {actual.getvalue()!r} != {expected!r}'
    print(f'block {number}: output matches')
print(f'PASS: {len(blocks)} cumulative Python blocks')
