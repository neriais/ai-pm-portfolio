# 4. Retrieval-Augmented Generation. Policy Q&A

## The product question

Employees ask the learning team the same policy questions every week. Can Atlas Coach answer from the policy library, cite the section it used, and decline when the library has no answer?

## Terms

**Retrieval-augmented generation (RAG)** pairs a search step with a large language model (LLM), an AI system trained on text to predict the next word. The system first retrieves passages relevant to a question and then asks the model to answer from those passages (Lewis et al., 2020). A **chunk** is one retrievable passage. **BM25** is a long-established keyword-ranking function (Robertson & Zaragoza, 2009). **Abstention** means the system declines to answer. A **hallucination** is fluent output that the source material does not support.

## What is in this folder

| File | Purpose |
|---|---|
| `prd.md` | Product requirements document |
| `corpus/` | Six fictional policy documents, 26 sections |
| `rag.py` | Chunking, BM25 retrieval, cited answers, abstention |
| `gold_questions.json` | 15 answerable and 3 unanswerable questions |
| `eval_retrieval.py` | Retrieval and abstention metrics |
| `results.md` | Output of the last run |

## Run it

```
python rag.py "How many paid hours a week can I use for learning?"
python eval_retrieval.py
```

Offline mode quotes the best-matching policy section and names it. The design keeps retrieval, citation, and abstention independent of the model, so a live LLM can take over the wording of the answer without changing how the evidence is chosen.

## What the run showed

| Metric | Result |
|---|---|
| Correct section ranked first | 11 of 15 |
| Correct section in the top three | 13 of 15 |
| Mean reciprocal rank | 0.80 |
| Correct abstentions on unanswerable questions | 2 of 3 |
| Wrong abstentions on answerable questions | 0 of 15 |

**Vocabulary mismatch caused both outright misses.** An employee asked whether they must repay tuition if they "quit". The policy says "resigns". Another asked about stopping work with a mentor, and the policy speaks of "ending a match". Keyword search cannot connect words that share a meaning and no letters. Embedding-based search, which matches on meaning, is the standard remedy, and the PRD lists hybrid retrieval as the next experiment.

**Two near misses came from sections that overlap.** A question about what new hires must finish in the first month ranked the onboarding learning-hours rule above the mandatory course list. Both sections mention new hires and 30 days. Better chunk titles or a reranking step would address this.

**One unanswerable question got an answer.** Asked about vacation days, the system scored a tuition section just above the abstention threshold and would have quoted it. The corpus holds no vacation policy. In a live product that response is a hallucination with a citation attached, the most persuasive kind of wrong answer. I left the threshold untuned so the failure stays visible.

## Limitations

Eighteen questions that I wrote myself make a smoke test. Real evaluation needs questions from real employees, written by people who have not read the policies. This folder measures retrieval only. With a live model, the evaluation must also measure whether each generated answer stays faithful to the retrieved section.
