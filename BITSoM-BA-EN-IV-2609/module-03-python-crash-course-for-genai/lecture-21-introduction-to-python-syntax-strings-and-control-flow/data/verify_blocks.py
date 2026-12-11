"""Execute all lecture Python blocks cumulatively and compare their Output fences."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re
import sys

script = Path(__file__).resolve().parent.parent / 'lecture-script.md'
text = script.read_text(encoding='utf-8')
pattern = re.compile(r'```python\n(.*?)\n```\s*\n\*\*Output\*\*\s*\n```\n(.*?)\n```', re.S)
blocks = pattern.findall(text)
if len(blocks) != text.count('```python\n'):
    sys.exit('A Python block lacks an immediately following Output fence')
namespace = {'__name__': '__main__'}
for index, (code, expected) in enumerate(blocks, 1):
    if len(code.splitlines()) > 10:
        sys.exit(f'Block {index} exceeds 10 lines')
    output = StringIO()
    with redirect_stdout(output):
        exec(compile(code, f'lecture block {index}', 'exec'), namespace)
    actual = output.getvalue()
    expected_output = expected + '\n'
    if actual != expected_output:
        sys.exit(f'Block {index} mismatch\nExpected: {expected_output!r}\nActual: {actual!r}')
print(f'PASS: {len(blocks)} Python blocks executed cumulatively with exact outputs')
