# AI Product Management Portfolio

Six small projects, one for each core competency of an AI product manager, built around a single fictional product. Each project pairs the documents a product manager owns with a short program that runs on any laptop.

## The product

Atlas Coach is an AI learning assistant for Harborline Logistics, an invented company with 5,000 employees across warehouses and offices. The assistant helps managers write feedback, answers questions about learning policy, routes help-desk tickets, and drafts onboarding plans for new hires. Harborline, its employees, its policies, and its course catalog are synthetic. I wrote all of them for this repository.

Corporate learning is a useful test bed for AI product decisions because the stakes are concrete. A wrong policy answer costs an employee a reimbursement. A careless feedback draft can put a personal characteristic into a performance record. An agent that enrolls people without approval spends their time and the company's money.

## The six projects

| Competency | Project | Product documents | Runnable demo | What the run showed |
|---|---|---|---|---|
| 1. LLM foundations | [Model selection and unit economics](01-llm-foundations) | Model selection memo | Cost model over three features and two model tiers | Policy Q&A drives about two thirds of spend because retrieved text inflates input tokens |
| 2. Prompt engineering | [Feedback Coach prompt](02-prompt-engineering) | Prompt specification with three versions and a changelog | Evaluation harness with six automated checks | The harness caught every planted defect in 6 of 6 fixtures |
| 3. Fine-tuning | [Ticket routing decision](03-fine-tuning) | Fine-tune decision memo | Dataset generator, validator, and a baseline classifier | The validator blocked a leaking dataset, and a free baseline saturated the synthetic task |
| 4. Retrieval-augmented generation | [Policy Q&A](04-rag) | Product requirements document | Keyword retrieval with citations, abstention, and an evaluation | Correct section ranked first for 11 of 15 questions, with two vocabulary misses and one false answer |
| 5. Agents | [Onboarding Plan Agent](05-agents) | Agent specification and risk register | Tool-using workflow with an approval gate and audit log | 8 of 8 safety and behavior scenarios passed, including a planted prompt injection |
| 6. Prototyping | [Manager skills-gap view](06-prototyping) | Prototype brief and usability test plan | Single-file clickable prototype | Ready for moderated testing. No user sessions have run |

## Run it

The code needs Python 3.10 or later and nothing else. No packages, no API key, no network.

```
python run_all.py
```

Each script rewrites the `results.md` file in its folder, so the numbers quoted in this repository come from the committed code and you can regenerate them.

## What is real here and what is not

- Every dataset is synthetic. The results show that each pipeline works. They do not predict performance with real employees or real documents.
- No committed result came from a live model. The repository includes an optional adapter in `shared/llm.py` for readers who want to connect one, and that adapter has not been exercised against a live endpoint in this build.
- Prices in the cost model are illustrative inputs that I chose. They are not vendor prices.
- The prototype has not been tested with users.

Large language models (LLMs) are AI systems trained on text to predict the next word, which lets them draft, summarize, and classify language. Each project README defines the other technical terms it uses.

## The thread across all six

Every project treats responsible use as a product requirement with a test attached. The prompt harness checks for references to personal characteristics. The dataset validator screens for personal data before anything leaves the building. The retrieval system declines to answer when it finds no support in the policy library. The agent cannot enroll anyone until a manager approves, and it writes every action to an audit log. The documents in each folder name what remains untested.

## Credits

The six-competency structure follows a list of AI product management skills that Bart Jaworski shared on LinkedIn in December 2026, drawing on resources compiled by Paweł Huryn. The projects, code, and documents are my own.

Sources appear in [REFERENCES.md](REFERENCES.md).

Neria Sebastien, Ed.D.
