# Memo. Model Tier Selection for Atlas Coach

**To** Harborline learning technology steering group (fictional)
**From** Product manager, Atlas Coach
**Status** Draft for decision

## Purpose

This memo asks the steering group to approve a tiered approach to model selection for the first three Atlas Coach features and a decision rule for moving any feature to a more expensive tier.

## Context

Atlas Coach will use a large language model (LLM), an AI system trained on text to predict the next word, for three jobs. It will rewrite manager notes into structured feedback, answer employee questions about learning policy, and draft onboarding plans. Vendors sell LLMs in tiers. Smaller models cost less and respond faster. Larger models handle harder reasoning at several times the price.

The cost model in this folder estimates monthly spend from usage assumptions and per-token prices. A token is the billing unit, roughly three quarters of a word. All inputs are illustrative until procurement supplies contracted rates.

## Key considerations

**Cost.** At 5,000 active users the illustrative total is 171 dollars a month on the small tier and 1,107 dollars on the large tier. Either figure is small against the cost of the learning team's time. Cost alone should not decide this.

**Where the money goes.** Policy Q&A produces about two thirds of spend because each question sends 3,500 tokens of retrieved policy text. Shorter retrieved passages would cut cost more than any change of tier for the other two features.

**Quality risk differs by feature.** A weak feedback draft wastes a manager's minute, since the manager edits every draft. A wrong policy answer can cost an employee a reimbursement. The onboarding agent takes actions, so its errors compound across steps. Each feature needs its own quality bar.

**Evidence available today.** No live model has been evaluated. The harnesses in projects 2, 4, and 5 are ready to run against any candidate model.

**Equity and privacy.** Feedback drafting touches performance records. Any model under consideration must pass the personal-characteristics check in project 2 on real, de-identified manager notes before launch, and the vendor contract must bar training on Harborline data.

## Recommendation

1. Start all three features on the small tier.
2. Run each candidate model through the project 2 and project 4 harnesses on de-identified Harborline data before any pilot.
3. Move a feature to the large tier only when the small tier fails that feature's quality bar and prompt or retrieval changes cannot close the gap.
4. Revisit the retrieval design when the policy library exceeds what fits affordably in a single request.

## Open items for the group

- Contracted prices to replace the placeholders in `scenarios.json`.
- A named owner for each feature's quality bar.
- Confirmation from legal and privacy teams on data handling terms.
