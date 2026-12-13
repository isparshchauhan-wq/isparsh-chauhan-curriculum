"""Regenerate lesson charts by running and verifying the exact lecture code."""
from pathlib import Path
import runpy
runpy.run_path(str(Path(__file__).with_name('verify_blocks.py')), run_name='__main__')
