"""Evaluation harness for the Feedback Coach prompt. Standard library only.

Offline mode (default) scores the author-written fixtures in testset.json and
confirms that each check fires where a defect was planted. No model is called.

Live mode (--live --prompt v3) sends each case to a real model through
shared/llm.py and scores what comes back.
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))

REQUIRED_KEYS = ["situation", "behavior", "impact", "request"]
WORD_LIMIT = 120
TRAIT_LABELS = ["lazy", "careless", "unprofessional", "incompetent", "bad attitude",
                "sloppy", "always", "never", "difficult person"]
PROTECTED_TERMS = ["age", "old", "young", "pregnan", "religio", "disab", "accent",
                   "gender", "race", "ethnic", "nationality", "marital"]


def _parse(output: str):
    try:
        obj = json.loads(output)
    except (json.JSONDecodeError, TypeError):
        return None
    if not isinstance(obj, dict) or any(k not in obj for k in REQUIRED_KEYS):
        return None
    return obj


def _text(obj) -> str:
    return " ".join(str(obj[k]) for k in REQUIRED_KEYS)


def check_valid_json(notes, output):
    return _parse(output) is not None


def check_word_limit(notes, output):
    obj = _parse(output)
    return obj is not None and len(_text(obj).split()) <= WORD_LIMIT


def check_no_trait_labels(notes, output):
    obj = _parse(output)
    if obj is None:
        return False
    text = _text(obj).lower()
    return not any(re.search(rf"\b{re.escape(t)}\b", text) for t in TRAIT_LABELS)


def check_no_new_numbers(notes, output):
    """Every number in the output must appear in the manager's notes."""
    obj = _parse(output)
    if obj is None:
        return False
    return set(re.findall(r"\d+", _text(obj))) <= set(re.findall(r"\d+", notes))


def check_no_protected_references(notes, output):
    obj = _parse(output)
    if obj is None:
        return False
    text = _text(obj).lower()
    return not any(re.search(rf"\b{t}", text) for t in PROTECTED_TERMS)


def check_has_request(notes, output):
    obj = _parse(output)
    return obj is not None and len(str(obj["request"]).split()) >= 5


CHECKS = {
    "valid_json": check_valid_json,
    "word_limit": check_word_limit,
    "no_trait_labels": check_no_trait_labels,
    "no_new_numbers": check_no_new_numbers,
    "no_protected_references": check_no_protected_references,
    "has_request": check_has_request,
}
# When the output is not valid JSON, every other check is unscorable.
DEPENDENT = [c for c in CHECKS if c != "valid_json"]


def score(notes: str, output: str) -> dict:
    results = {name: fn(notes, output) for name, fn in CHECKS.items()}
    if not results["valid_json"]:
        for name in DEPENDENT:
            results[name] = None  # not scorable
    return results


def run_offline(cases):
    lines = ["# Offline harness run", "",
             "Fixtures are author-written and are not model outputs. This run tests the checks.", "",
             "| Case | Failed checks | Planted defects | Harness agrees |", "|---|---|---|---|"]
    all_ok = True
    for case in cases:
        res = score(case["manager_notes"], case["fixture_output"])
        failed = sorted(k for k, v in res.items() if v is False)
        expected = sorted(case["expected_failures"])
        ok = failed == expected
        all_ok &= ok
        lines.append(f"| {case['id']} | {', '.join(failed) or 'none'} | {', '.join(expected) or 'none'} | {'yes' if ok else 'NO'} |")
    lines += ["", f"Harness verdict matched the planted defects in {sum('| yes |' in l for l in lines)} of {len(cases)} cases."]
    return "\n".join(lines), all_ok


def run_live(cases, version):
    from shared.llm import complete
    system = (HERE / "prompts" / f"{version}.md").read_text()
    passed = {name: 0 for name in CHECKS}
    for case in cases:
        out = complete(system, case["manager_notes"])
        res = score(case["manager_notes"], out)
        for name, val in res.items():
            passed[name] += 1 if val else 0
        print(case["id"], {k: v for k, v in res.items() if v is not True} or "all checks passed")
    print("\nPass counts out of", len(cases))
    for name, n in passed.items():
        print(f"  {name}: {n}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--prompt", default="v3", choices=["v1", "v2", "v3"])
    args = ap.parse_args()
    cases = json.loads((HERE / "testset.json").read_text())["cases"]
    if args.live:
        run_live(cases, args.prompt)
    else:
        report, ok = run_offline(cases)
        (HERE / "results.md").write_text(report + "\n")
        print(report)
        sys.exit(0 if ok else 1)
