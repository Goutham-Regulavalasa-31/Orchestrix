import subprocess
import sys
from pathlib import Path

tests_dir = Path("tests")
test_files = list(tests_dir.rglob("test_*.py")) if tests_dir.exists() else []

if not test_files:
    print("No Python test files found. Skipping pytest for now.")
    sys.exit(0)

result = subprocess.run([sys.executable, "-m", "pytest"])
sys.exit(result.returncode)
