# Memo. Should We Fine-Tune a Model for Ticket Routing?

**To** Head of Learning Operations, Harborline Logistics (fictional)
**From** Product manager, Atlas Coach
**Status** Recommendation

## Purpose

This memo recommends against fine-tuning at this stage and sets out the evidence that would change the recommendation.

## Context

The help desk routes each ticket to one of six queues. Engineering proposed fine-tuning, which means continuing the training of an existing large language model (LLM) on our own labeled tickets. Fine-tuning carries costs beyond the training bill. Someone must label data, retrain when queues change, and re-evaluate after every vendor model update.

Four options can solve a routing problem, listed from cheapest to most expensive to maintain.

| Option | What it requires | When it fits |
|---|---|---|
| Classic classifier | A few hundred labeled tickets | Categories differ in vocabulary |
| Prompt with instructions | Label definitions | Categories are easy to describe in words |
| Prompt with examples | A handful of labeled tickets per category | Edge cases need illustration |
| Fine-tuned model | Hundreds to thousands of labeled tickets, plus upkeep | Cheaper options plateau below the quality bar, or volume makes a smaller tuned model the economical choice |

## Key considerations

**The cheapest option has not been tried on real data.** On synthetic tickets, a Naive Bayes classifier reached 100 percent accuracy. Synthetic tickets flatter every method, so the figure proves only that the test pipeline works.

**Data quality decides the outcome before any model does.** The validator in this folder blocked the first synthetic dataset for duplicates and for leakage between training and validation files. Real ticket exports will carry the same problems, along with inconsistent labels from different agents.

**Tickets contain personal data.** Employees write their names, managers, and circumstances into tickets. Sending that text to a vendor for training requires a privacy review, de-identification, and a contract that controls retention.

**Routing errors fall unevenly.** A misrouted tuition claim can delay a reimbursement that an employee is counting on. Overall accuracy can hide a weak category, so the quality bar must apply to each queue.

## Recommendation

1. Export a sample of real tickets, de-identify it, and have two agents label it independently. Measure how often they agree before training anything.
2. Run `validate_dataset.py` and `baseline.py` on that sample.
3. Test a prompt with label definitions, then a prompt with examples, on the same validation split.
4. Fine-tune only if every cheaper option misses the per-queue quality bar that Learning Operations sets.

## What would change this recommendation

- Per-queue recall below the agreed bar on real tickets after steps 2 and 3.
- Ticket volume high enough that a small fine-tuned model costs less to run than a large general model.
- A latency requirement that only a small model can meet.

## Open items

- Learning Operations to set the per-queue quality bar.
- Privacy office to approve the de-identification method.
- A named owner for retraining if fine-tuning proceeds.
