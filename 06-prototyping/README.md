# 6. AI Prototyping. The Manager Skills-Gap View

## The product question

Before engineering builds anything, will managers understand a skills-gap view of their team, and will they trust a suggested learning plan enough to act on it?

A prototype answers that question for the price of an afternoon. This one is a single HTML file with synthetic data and no backend.

## Terms

A **prototype** is a rough working model built to test an idea with users. A **large language model (LLM)** is an AI system trained on text to predict the next word. This prototype calls no model. The "Ask Atlas" panel returns scripted text and says so on screen, a technique product teams use to test reactions to an AI feature before the feature exists.

## What is in this folder

| File | Purpose |
|---|---|
| `prototype-brief.md` | Hypotheses, test plan, and interview script |
| `index.html` | The clickable prototype |

## Run it

Open `index.html` in any browser. With GitHub Pages enabled on the repository, the prototype also runs from the web.

## What the prototype does

- Shows a team of six synthetic employees with their gap against role requirements.
- Opens a detail view for each person with skills, gaps, and a suggested plan drawn from the same catalog project 5 uses.
- Shows planned hours next to the policy cap.
- Answers three scripted questions in the "Ask Atlas" panel, each with a named policy source.
- Labels itself as a prototype with synthetic data on every screen.

## What I built it with

I wrote the file by hand in plain HTML, CSS, and JavaScript so that it has no dependencies and anyone can read the source. AI app builders can produce a comparable prototype from a written brief in minutes, and `prototype-brief.md` is written so it can serve as that brief.

## Status

No user has tested this prototype. The brief sets out five sessions with managers and the evidence that would confirm or reject each hypothesis.

## Limitations

A view that scores people invites misuse. The prototype shows gaps against role requirements for development planning, and the brief includes an interview question on whether managers read the view as a performance ranking. If they do, the design needs to change before anything ships.
