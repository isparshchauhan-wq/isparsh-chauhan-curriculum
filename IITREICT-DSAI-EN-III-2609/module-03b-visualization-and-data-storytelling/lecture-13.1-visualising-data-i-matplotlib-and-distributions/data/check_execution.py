"""Run lecture Python blocks in order and compare their printed output."""
from pathlib import Path
import contextlib
import io
import os
import re

root = Path(__file__).resolve().parent.parent
os.chdir(root)
text = (root / 'lecture-script.md').read_text()
pattern = r'```python\n(.*?)\n```\s*\n\*\*Output\*\*\s*\n```text\n(.*?)\n```'
blocks = re.findall(pattern, text, re.S)
assert len(blocks) == len(re.findall(r'```python\n', text)), 'A block has no captured output'
namespace = {}
for number, (source, expected) in enumerate(blocks, 1):
    assert len(source.splitlines()) <= 10, f'Block {number} exceeds 10 lines'
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        exec(compile(source, f'lecture block {number}', 'exec'), namespace)
    actual = output.getvalue().rstrip() or '(No text output; chart saved.)'
    if actual != expected:
        raise AssertionError(f'Block {number}: expected {expected!r}; got {actual!r}')
    print(f'Block {number}: output matches')
print(f'PASS: {len(blocks)} blocks executed in sequence')
