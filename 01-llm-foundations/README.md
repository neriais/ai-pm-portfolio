# 1. LLM Foundations. Model Selection and Unit Economics

## The product question

Atlas Coach has three planned features. Which model tier should each one use, and what will the product cost per employee each month?

A product manager does not need to derive a loss function to answer that. The answer depends on four concepts and some arithmetic.

## The four concepts

A **large language model (LLM)** is an AI system trained on text to predict the next word. Current LLMs use the transformer architecture, which processes all the words in a passage together and learns which words bear on which others (Vaswani et al., 2017).

A **token** is the unit an LLM reads and writes, roughly three quarters of an English word. Vendors bill by the token, with separate rates for input and output.

The **context window** is the maximum number of tokens a model can consider in one request, counting the instructions, any documents supplied, and the response.

A **hallucination** is fluent output that the source material does not support. Larger models reduce some error types and remove none of them, which is why projects 2 through 5 each carry their own evaluation.

## What is in this folder

| File | Purpose |
|---|---|
| `model-selection-memo.md` | Decision memo for leadership |
| `scenarios.json` | Usage and price assumptions, all editable |
| `cost_model.py` | Computes monthly cost by feature, tier, and user count |
| `results.md` | Output of the last run |

## Run it

```
python cost_model.py
```

## What the run showed

With the illustrative inputs in `scenarios.json`, the full feature set costs 171 dollars a month on the small tier and 1,107 dollars on the large tier at 5,000 active users, a ratio of about 6.5 to 1. Policy Q&A accounts for roughly two thirds of spend on either tier. Each question carries 3,500 input tokens of retrieved policy text, so input volume drives the bill even though the answers are short.

Output length is the main uncertainty in the estimate. Responses that run 50 percent longer raise the total by 16 to 18 percent.

The policy corpus from project 4 comes to about 1,400 tokens, under one percent of a 200,000-token context window. A library this small could ride along in every request with no retrieval step. Retrieval earns its place once the library grows past what fits or costs too much to resend, and the memo treats that as a threshold to monitor.

## Limitations

The prices are placeholders. The token estimate uses a four-characters-per-token rule that varies by model and language. The model omits prompt caching discounts, batch pricing, engineering time, and evaluation cost, each of which can change the ranking of options.
