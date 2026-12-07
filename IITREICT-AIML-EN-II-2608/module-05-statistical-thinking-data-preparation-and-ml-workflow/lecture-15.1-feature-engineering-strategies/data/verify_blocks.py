from pathlib import Path
import contextlib
import io
import os
import re

root = Path(__file__).resolve().parent.parent
text = (root / 'lecture-script.md').read_text()
pattern = re.compile(r'```python\n(.*?)\n```\s*\*\*Output\*\*\s*```\n(.*?)\n```', re.S)
blocks = pattern.findall(text)
assert blocks and len(blocks) == text.count('```python'), 'Python block missing recorded output'
os.chdir(root)
namespace = {}
for index, (source, expected) in enumerate(blocks, 1):
    assert len(source.splitlines()) <= 10, f'Block {index} exceeds 10 lines'
    capture = io.StringIO()
    with contextlib.redirect_stdout(capture):
        exec(compile(source, f'<teaching block {index}>', 'exec'), namespace)
    actual = capture.getvalue().rstrip('\n')
    assert actual == expected, f'Block {index}:\nExpected:\n{expected}\nActual:\n{actual}'
print(f'PASS: {len(blocks)} Python blocks executed in sequence; outputs match exactly.')
