"""Pre-upload checks for a fine-tuning dataset. Standard library only.

Exits non-zero when a blocking problem appears, so it can gate a pipeline.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
LABELS = {"enrollment_help", "tuition_reimbursement", "compliance_deadline",
          "content_request", "technical_issue", "manager_reporting"}
# Crude screen for personal data that should never reach a training file.
PII_PATTERNS = {"email": r"[\w.+-]+@[\w-]+\.[\w.]+", "phone": r"\b\d{3}[-.\s]\d{3}[-.\s]\d{4}\b",
                "employee_id": r"\bE\d{3,}\b"}


def load(path):
    rows, errors = [], []
    for i, line in enumerate(Path(path).read_text().splitlines(), 1):
        try:
            row = json.loads(line)
            roles = [m["role"] for m in row["messages"]]
            assert roles == ["system", "user", "assistant"], f"unexpected roles {roles}"
            assert row["messages"][2]["content"] in LABELS, "label outside the label set"
            rows.append(row)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{path} line {i}: {exc}")
    return rows, errors


def norm(row):
    return re.sub(r"\W+", " ", row["messages"][1]["content"].lower()).strip()


def main():
    train, e1 = load(HERE / "data" / "train.jsonl")
    val, e2 = load(HERE / "data" / "val.jsonl")
    blocking = e1 + e2
    report = ["# Dataset validation", ""]

    dup = len(train) - len({norm(r) for r in train})
    leak = len({norm(r) for r in train} & {norm(r) for r in val})
    if dup:
        blocking.append(f"{dup} duplicate training examples")
    if leak:
        blocking.append(f"{leak} validation examples also appear in training (leakage)")

    pii_hits = Counter()
    for row in train + val:
        for name, pat in PII_PATTERNS.items():
            if re.search(pat, row["messages"][1]["content"]):
                pii_hits[name] += 1
    if pii_hits:
        blocking.append(f"possible personal data found: {dict(pii_hits)}")

    counts = Counter(r["messages"][2]["content"] for r in train)
    ratio = max(counts.values()) / min(counts.values())
    lengths = sorted(len(r["messages"][1]["content"].split()) for r in train)

    report += [f"- Training examples: {len(train)}", f"- Validation examples: {len(val)}",
               f"- Duplicates in training: {dup}", f"- Train and validation overlap: {leak}",
               f"- Possible personal data hits: {sum(pii_hits.values())}",
               f"- Largest to smallest class ratio: {ratio:.2f}",
               f"- Ticket length in words (min, median, max): {lengths[0]}, {lengths[len(lengths)//2]}, {lengths[-1]}",
               "", "| Label | Training examples |", "|---|---:|"]
    report += [f"| {k} | {v} |" for k, v in sorted(counts.items())]
    report += ["", "## Verdict", ""]
    report += [f"- BLOCKING. {b}" for b in blocking] or ["No blocking problems found."]
    if ratio > 1.5:
        report.append(f"- Warning. Class imbalance ratio of {ratio:.2f} exceeds 1.5.")

    text = "\n".join(report) + "\n"
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "validation_report.md").write_text(text)
    print(text)
    sys.exit(1 if blocking else 0)


if __name__ == "__main__":
    main()
