# 2. Prompt Engineering. The Feedback Coach Prompt

## The product question

Managers at Harborline jot rough notes about their people. Atlas Coach turns those notes into a feedback draft the manager edits and delivers. How do we know a prompt change made the drafts better, and how do we keep a bad draft from reaching a performance record?

## Terms

A **prompt** is the instruction text sent to a large language model (LLM), an AI system trained on text to predict the next word. **Prompt engineering** is the practice of writing and testing those instructions. An **evaluation harness** is a program that scores model outputs against fixed checks so that two prompt versions can be compared on the same cases.

## What is in this folder

| File | Purpose |
|---|---|
| `prompt-spec.md` | Requirements, three prompt versions, changelog, and failure modes |
| `prompts/v1.md` to `v3.md` | The prompts themselves |
| `testset.json` | Six synthetic manager notes with fixture outputs |
| `evaluate.py` | Harness with six automated checks |
| `results.md` | Output of the last run |

## Run it

```
python evaluate.py
```

The default mode calls no model. It scores six fixture outputs that I wrote by hand, three clean and three with planted defects, and confirms that the checks flag exactly the planted problems. With an API key set, `python evaluate.py --live --prompt v3` scores real model output on the same cases.

## The six checks

| Check | What it enforces | Why a product manager cares |
|---|---|---|
| `valid_json` | Output parses and has the four required keys | The interface cannot render anything else |
| `word_limit` | 120 words or fewer | Managers skip long drafts |
| `no_trait_labels` | No character judgments such as "careless" or "always" | Feedback on character invites defensiveness and grievances |
| `no_new_numbers` | Every number in the draft appears in the notes | Catches one visible class of fabricated detail |
| `no_protected_references` | No mention of age, health, religion, and similar characteristics | Keeps discriminatory content out of performance records |
| `has_request` | A forward-looking ask of five or more words | Feedback without a next step changes nothing |

## What the run showed

The harness verdict matched the planted defects in 6 of 6 fixtures. That result validates the checks. It says nothing yet about any model or about which prompt version performs best, because no model has run.

## Limitations

String matching is crude. The protected-characteristics check will miss paraphrases and will flag innocent words that share a prefix with a listed term. Automated checks cannot judge tone or whether the draft stays faithful to what the manager meant. The specification assigns those to human review with a rubric. Six cases are enough to exercise the harness and far too few to compare prompts.
