"""Run every demo and test in the repository. Standard library only, Python 3.10 or later."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
STEPS = [
    ("01-llm-foundations", ["cost_model.py"]),
    ("02-prompt-engineering", ["evaluate.py"]),
    ("03-fine-tuning", ["make_dataset.py"]),
    ("03-fine-tuning", ["validate_dataset.py"]),
    ("03-fine-tuning", ["baseline.py"]),
    ("04-rag", ["eval_retrieval.py"]),
    ("05-agents", ["scenarios_test.py"]),
]

failed = []
for folder, cmd in STEPS:
    proc = subprocess.run([sys.executable, *cmd], cwd=ROOT / folder, capture_output=True, text=True)
    status = "ok" if proc.returncode == 0 else "FAILED"
    print(f"[{status}] {folder}/{cmd[0]}")
    if proc.returncode != 0:
        failed.append(f"{folder}/{cmd[0]}")
        print(proc.stdout[-800:], proc.stderr[-800:])
print("\nAll steps passed." if not failed else f"\nFailed steps. {failed}")
sys.exit(1 if failed else 0)
