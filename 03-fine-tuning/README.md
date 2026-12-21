# 3. Fine-Tuning. The Ticket Routing Decision

## The product question

The Harborline learning help desk sorts incoming tickets into six queues by hand. An engineer proposes fine-tuning a model to do the sorting. Should the team spend the money?

## Terms

**Fine-tuning** continues the training of an existing large language model (LLM) on examples from one task so the model performs that task more reliably. An LLM is an AI system trained on text to predict the next word. A **baseline** is a simple method that sets the score any costlier method must beat. **Data leakage** occurs when examples used to test a model also appear in its training data, which inflates the test score.

## What is in this folder

| File | Purpose |
|---|---|
| `fine-tune-decision-memo.md` | The recommendation and the evidence for it |
| `make_dataset.py` | Generates synthetic tickets in chat-format JSONL |
| `validate_dataset.py` | Blocks malformed, duplicated, leaking, or sensitive data |
| `baseline.py` | Majority-class and Naive Bayes baselines |
| `data/`, `results/` | Generated files from the last run |

## Run it

```
python make_dataset.py
python validate_dataset.py
python baseline.py
```

## What the run showed

**The validator earned its place on the first run.** My first version of the generator removed duplicates by exact text. The validator compares tickets after stripping punctuation, and it blocked the dataset with 16 near-duplicates inside the training file and 10 validation tickets that also appeared in training. I fixed the generator to use the validator's rule. The current data passes with 329 training and 83 validation examples.

**A free baseline saturated the task.** Naive Bayes, a word-counting classifier from the pre-LLM era, scored 100 percent on the validation split against 13 percent for always guessing the most common label. On this data, fine-tuning has nothing left to improve.

Template-generated tickets are far easier to separate than real ones, so the perfect score describes my templates and says little about real help-desk traffic. The decision logic still holds. A team should run the cheap baseline on real tickets first and reserve fine-tuning for a gap that the baseline, a better prompt, and a few examples in the prompt all fail to close.

## Limitations

The data is synthetic and the labels are clean, two conditions that real help-desk data will not meet. The personal-data screen uses three regular expressions and will miss names and free-text identifiers. No fine-tuning job ran, so this folder demonstrates the decision and the preparation, with the training step left out by design.
