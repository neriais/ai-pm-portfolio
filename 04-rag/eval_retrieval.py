"""Retrieval and abstention evaluation for the RAG demo. Standard library only."""
import json
from pathlib import Path

from rag import ABSTAIN_BELOW, Index, load_chunks

HERE = Path(__file__).parent


def main():
    index = Index(load_chunks())
    gold = json.loads((HERE / "gold_questions.json").read_text())["questions"]
    answerable = [g for g in gold if g["expected"]]
    unanswerable = [g for g in gold if not g["expected"]]

    hit1 = hit3 = 0
    rr = 0.0
    wrongly_abstained = 0
    rows = []
    for g in answerable:
        hits = index.search(g["q"], k=3)
        ids = [c["id"] for _, c in hits]
        rank = ids.index(g["expected"]) + 1 if g["expected"] in ids else None
        hit1 += rank == 1
        hit3 += rank is not None
        rr += 1 / rank if rank else 0
        abstained = hits[0][0] < ABSTAIN_BELOW
        wrongly_abstained += abstained
        rows.append(f"| {g['q']} | {rank or 'miss'} | {hits[0][0]:.2f} | {'yes' if abstained else 'no'} |")

    correct_abstain = 0
    for g in unanswerable:
        score = index.search(g["q"], k=1)[0][0]
        ok = score < ABSTAIN_BELOW
        correct_abstain += ok
        rows.append(f"| {g['q']} | no answer exists | {score:.2f} | {'yes' if ok else 'no'} |")

    n = len(answerable)
    lines = ["# Retrieval evaluation", "",
             f"Corpus of {len(index.chunks)} sections. {n} answerable and {len(unanswerable)} unanswerable author-written questions.",
             "The question set is small, so read these figures as a smoke test. The abstention threshold was fixed before this run and left untuned.", "",
             "| Metric | Value |", "|---|---:|",
             f"| Hit rate at 1 | {hit1}/{n} ({hit1 / n:.0%}) |",
             f"| Hit rate at 3 | {hit3}/{n} ({hit3 / n:.0%}) |",
             f"| Mean reciprocal rank | {rr / n:.2f} |",
             f"| Correct abstentions on unanswerable questions | {correct_abstain}/{len(unanswerable)} |",
             f"| Wrong abstentions on answerable questions | {wrongly_abstained}/{n} |", "",
             "| Question | Rank of correct section | Top score | Abstained |", "|---|---|---:|---|"] + rows
    text = "\n".join(lines) + "\n"
    (HERE / "results.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
