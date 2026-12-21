# Product Requirements Document. Atlas Coach Policy Q&A

**Status** Draft. **Owner** Product manager, Atlas Coach. **Company** Harborline Logistics (fictional).

## Problem

The learning team answers recurring questions about tuition, certifications, mandatory training, and learning time. Employees on warehouse shifts wait longest because they cannot call during office hours. The policies exist in writing, and employees struggle to find the right section.

## Users

| User | Need |
|---|---|
| Employee | A correct answer in plain language, with the policy section to show a manager |
| Manager | The same answer the employee received |
| Learning team | Fewer repeat questions, and a record of what the library fails to answer |

## Goals

1. Answer policy questions from the approved library only.
2. Cite the section behind every answer.
3. Decline and route to the learning team when the library offers no support.

## Non-goals

- Deciding individual eligibility or approving claims. The assistant explains policy. People decide cases.
- Answering from general knowledge when the library is silent.
- Covering HR policies outside learning in the first release.

## Approach

The product uses retrieval-augmented generation (RAG). A search step retrieves relevant policy sections, and a large language model (LLM), an AI system trained on text to predict the next word, writes the answer from those sections alone.

| Design choice | Decision | Reason |
|---|---|---|
| Chunking | One chunk per policy section | Each citation points to a section a person can read in full |
| Retrieval, release 1 | BM25 keyword ranking | Transparent, cheap, and easy to debug |
| Retrieval, next experiment | Hybrid of keyword and embedding search | The evaluation showed misses from synonyms such as "quit" and "resigns" |
| Abstention | Decline below a retrieval score threshold | A wrong answer with a citation does more harm than no answer |
| Freshness | Reindex when a policy owner publishes a change | Stale policy answers are wrong answers |

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| F1 | Every answer names its source section | Must |
| F2 | The assistant declines when retrieval confidence is low and offers the learning team's contact route | Must |
| F3 | Answers state that the learning team makes final decisions on individual cases | Must |
| F4 | The learning team can review declined and low-rated questions weekly | Must |
| F5 | Policy owners can see which sections the assistant cites most | Should |
| F6 | Answers are available in Spanish | Should |

## Success metrics

Targets below are proposals for the steering group to set. Current values come from `results.md` on synthetic data.

| Metric | Current on synthetic set | Proposed launch bar |
|---|---|---|
| Correct section ranked first | 11 of 15 | Set after testing on real questions |
| Correct section in top three | 13 of 15 | Set after testing on real questions |
| Abstention on unanswerable questions | 2 of 3 | Every miss reviewed before launch |
| Answer faithful to cited section | Not yet measured | Requires live model and human raters |
| Share of questions resolved without a ticket | Not yet measured | Requires pilot |

## Risks and mitigations

| Risk | Mitigation |
|---|---|
| Confident wrong answer costs an employee money | Abstention threshold, mandatory citation, and statement F3 |
| Policy changes and the index lags | Reindex on publish, and show the policy's effective date with each answer |
| Employees with less formal phrasing get worse retrieval | Test with questions collected from shift workers, and compare hit rates across groups of askers |
| Sensitive personal details typed into questions | Do not log question text with identity. Publish a short notice on what the assistant stores |

## Rollout

1. Run the evaluation on real questions collected by the learning team.
2. Pilot at one warehouse and one office with a feedback button on every answer.
3. Review declined questions weekly and feed gaps back to policy owners.
4. Expand after the pilot meets the bars the steering group sets.

## Open questions

- Who signs off that an answer set is accurate enough to launch?
- Does the company want the assistant to cover policies that vary by state or country?
