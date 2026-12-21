"""Cheap baselines to beat before paying for a fine-tune. Standard library only.

Two baselines run on the validation split.
1. Majority class, the floor any model must clear.
2. Multinomial Naive Bayes on word counts, a classic text classifier that
   trains in milliseconds on a laptop.
"""
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).parent


def load(name):
    rows = [json.loads(l) for l in (HERE / "data" / name).read_text().splitlines()]
    return [(r["messages"][1]["content"], r["messages"][2]["content"]) for r in rows]


def tokens(text):
    words = re.findall(r"[a-z']+", text.lower())
    return words + [f"{a}_{b}" for a, b in zip(words, words[1:])]


class NaiveBayes:
    def fit(self, data):
        self.word_counts = defaultdict(Counter)
        self.class_counts = Counter()
        self.vocab = set()
        for text, label in data:
            self.class_counts[label] += 1
            for tok in tokens(text):
                self.word_counts[label][tok] += 1
                self.vocab.add(tok)
        return self

    def predict(self, text):
        total = sum(self.class_counts.values())
        best, best_score = None, -math.inf
        for label, n in self.class_counts.items():
            denom = sum(self.word_counts[label].values()) + len(self.vocab)
            s = math.log(n / total)
            for tok in tokens(text):
                s += math.log((self.word_counts[label][tok] + 1) / denom)
            if s > best_score:
                best, best_score = label, s
        return best


def main():
    train, val = load("train.jsonl"), load("val.jsonl")
    labels = sorted({y for _, y in train})
    majority = Counter(y for _, y in train).most_common(1)[0][0]
    maj_acc = sum(y == majority for _, y in val) / len(val)

    model = NaiveBayes().fit(train)
    preds = [(model.predict(x), y, x) for x, y in val]
    acc = sum(p == y for p, y, _ in preds) / len(val)

    lines = ["# Baseline report", "",
             "Run on synthetic, template-generated tickets. The figures show that the pipeline works. They do not predict performance on real tickets.", "",
             f"- Validation examples: {len(val)}",
             f"- Majority-class accuracy: {maj_acc:.1%}",
             f"- Naive Bayes accuracy: {acc:.1%}", "",
             "| Label | Validation examples | Recall |", "|---|---:|---:|"]
    for lab in labels:
        n = sum(y == lab for _, y, _ in preds)
        hit = sum(p == y == lab for p, y, _ in preds)
        lines.append(f"| {lab} | {n} | {hit / n:.0%} |" if n else f"| {lab} | 0 | n/a |")
    errors = [(p, y, x) for p, y, x in preds if p != y]
    lines += ["", f"## Errors ({len(errors)})", ""]
    lines += [f"- Predicted `{p}`, labeled `{y}`. \"{x}\"" for p, y, x in errors[:12]] or ["None."]
    text = "\n".join(lines) + "\n"
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "baseline_report.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
