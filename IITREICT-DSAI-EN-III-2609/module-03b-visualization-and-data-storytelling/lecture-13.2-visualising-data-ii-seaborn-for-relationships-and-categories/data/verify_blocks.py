"""Run from the lecture directory with its prepared Python environment."""
from pathlib import Path
import contextlib
import io
import re

script = Path("lecture-script.md").read_text()
pattern = r"```python\n(.*?)\n```\s+\*\*Output\*\*\s+```text\n(.*?)\n```"
blocks = re.findall(pattern, script, re.S)
assert len(blocks) == len(re.findall(r"```python\n", script))
namespace = {}
for number, (code, expected) in enumerate(blocks, 1):
    assert len(code.splitlines()) <= 10, number
    captured = io.StringIO()
    with contextlib.redirect_stdout(captured):
        exec(compile(code, f"lecture block {number}", "exec"), namespace)
    actual = captured.getvalue().rstrip() or "(No text output.)"
    if actual != expected:
        raise AssertionError(f"Block {number}: expected {expected!r}, got {actual!r}")
    print(f"Block {number}: output matched")
images = re.findall(r'<img src="(images/[^"]+)"', script)
assert 4 <= len(set(images)) <= 6
for image in images:
    assert Path(image).is_file(), image
print(f"Charts: {len(set(images))} distinct files present")
