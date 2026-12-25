"""Make the repository root importable when pytest is launched via its console script."""
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
root = str(PROJECT_ROOT)
if root not in sys.path:
    sys.path.insert(0, root)
