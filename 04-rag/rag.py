"""Minimal retrieval-augmented generation (RAG) pipeline. Standard library only.

Retrieval uses BM25, a keyword-ranking function (Robertson & Zaragoza, 2009).
The answer step is extractive in offline mode. It quotes the best-matching
section and cites it. A live LLM can replace the answer step through
shared/llm.py while retrieval, citation, and abstention stay the same.
"""
import math
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
STOP = set("a an the is are was were be been do does did i my me we our you your to of in on for and or if it "
           "this that with at by from as can will have has had get how what when which who much many".split())
K1, B = 1.5, 0.75
ABSTAIN_BELOW = 3.0  # set before the evaluation ran and left untuned. See README.
ABSTAIN_TEXT = "I could not find this in the policy library. Please contact the Learning team."


def tokenize(text):
    return [stem(w) for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]


def stem(w):
    for suf in ("ing", "ed", "es", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            return w[: -len(suf)]
    return w


def load_chunks():
    """One chunk per '## ' section, so every citation points at a named section."""
    chunks = []
    for path in sorted((HERE / "corpus").glob("*.md")):
        title, body = None, []
        for line in path.read_text().splitlines():
            if line.startswith("## "):
                if title:
                    chunks.append({"id": f"{path.stem}#{title}", "text": " ".join(body).strip()})
                title, body = line[3:].strip(), []
            elif title and line.strip():
                body.append(line.strip())
        if title:
            chunks.append({"id": f"{path.stem}#{title}", "text": " ".join(body).strip()})
    return chunks


class Index:
    def __init__(self, chunks):
        self.chunks = chunks
        # Section titles are indexed with the body so heading words can match.
        self.docs = [tokenize(c["id"].split("#")[1] + " " + c["text"]) for c in chunks]
        self.avg_len = sum(map(len, self.docs)) / len(self.docs)
        df = Counter(t for d in self.docs for t in set(d))
        n = len(self.docs)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def search(self, query, k=3):
        q = tokenize(query)
        scored = []
        for chunk, doc in zip(self.chunks, self.docs):
            tf = Counter(doc)
            s = sum(self.idf.get(t, 0) * tf[t] * (K1 + 1) /
                    (tf[t] + K1 * (1 - B + B * len(doc) / self.avg_len)) for t in q)
            scored.append((s, chunk))
        scored.sort(key=lambda x: -x[0])
        return scored[:k]


def answer(index, question):
    hits = index.search(question)
    top_score, top = hits[0]
    if top_score < ABSTAIN_BELOW:
        return {"answer": ABSTAIN_TEXT, "citation": None, "score": round(top_score, 2)}
    return {"answer": top["text"], "citation": top["id"], "score": round(top_score, 2)}


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "How many paid hours a week can I use for learning?"
    result = answer(Index(load_chunks()), question)
    print("Q.", question)
    print("A.", result["answer"])
    print("Source.", result["citation"], "| score", result["score"])
