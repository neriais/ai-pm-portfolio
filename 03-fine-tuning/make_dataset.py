"""Generate a synthetic intent-classification dataset. Standard library only.

Output: data/train.jsonl and data/val.jsonl in chat-format JSONL, a format that
several fine-tuning services accept. Confirm the exact schema against the
vendor's current documentation before uploading anything.

The tickets are template-generated. They illustrate the pipeline. They say
nothing about how real employees write.
"""
import json
import random
import re
from pathlib import Path

HERE = Path(__file__).parent
SEED = 7
SYSTEM = "Classify the learning help-desk ticket into exactly one intent label."

OPENERS = ["Hi,", "Hello team,", "Quick question.", "Hey,", "Good morning,", "", "", "Sorry to bother you,"]
CLOSERS = ["Thanks.", "Thank you!", "Appreciate the help.", "", "", "Please advise.", "Need this soon."]
COURSES = ["SQL for Analysts", "the safety course", "First-Time Manager Program", "Negotiation Basics",
           "the data privacy module", "Product Deep Dive", "the feedback workshop"]

TEMPLATES = {
    "enrollment_help": [
        "how do I sign up for {course}", "I can't find the enroll button for {course}",
        "can you add me to {course}", "is there still a seat in {course} next month",
        "I want to register for {course} but it says waitlist", "please move me to the later session of {course}",
    ],
    "tuition_reimbursement": [
        "how do I claim back the fee for my evening degree", "what is the limit on tuition assistance this year",
        "I paid for a certification exam, how do I get reimbursed", "does the company cover my part-time masters",
        "where do I upload my receipt for the course fee", "my reimbursement claim has been pending for weeks",
    ],
    "compliance_deadline": [
        "when is {course} due", "I got a reminder that my mandatory training is overdue",
        "can I get an extension on the annual compliance modules", "what happens if I miss the deadline for {course}",
        "my dashboard says overdue but I finished {course} last week", "which mandatory courses do new hires need in the first month",
    ],
    "content_request": [
        "do we have anything on forklift certification", "can you add a course on spreadsheet modelling",
        "my team needs training on the new scanner system", "is there a Spanish version of {course}",
        "we need a short module on handling customer complaints", "any plans for a course on generative AI basics",
    ],
    "technical_issue": [
        "the video in {course} will not load", "I keep getting logged out of the learning portal",
        "my progress in {course} reset to zero", "the quiz froze and I lost my answers",
        "the portal shows an error when I open {course}", "I cannot reset my learning portal password",
    ],
    "manager_reporting": [
        "can I see who on my team has finished {course}", "I need a completion report for my site",
        "how do I export my team's training hours", "which of my direct reports are overdue on mandatory training",
        "can you send me the monthly learning dashboard for my department", "how do I assign {course} to my whole team",
    ],
}

# Deliberately ambiguous tickets. Each one borrows vocabulary from another intent.
HARD = [
    ("enrollment_help", "I can't enroll in {course}, the page shows an error"),
    ("technical_issue", "the enroll button for {course} does nothing when I click it"),
    ("compliance_deadline", "I need to sign up for {course} before the deadline, when is it due"),
    ("manager_reporting", "my team is overdue on {course}, can I get the list"),
    ("tuition_reimbursement", "is the fee for {course} covered or do I pay and claim it back"),
    ("content_request", "is there a course my team can enroll in for scanner training"),
    ("compliance_deadline", "the portal says {course} is overdue but the video would not load"),
    ("enrollment_help", "how do I assign myself to {course}"),
]


def make_example(rng, label, template):
    body = template.format(course=rng.choice(COURSES))
    parts = [rng.choice(OPENERS), body[0].upper() + body[1:] + rng.choice([".", "?", ""]), rng.choice(CLOSERS)]
    text = " ".join(p for p in parts if p)
    return {"messages": [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": text},
        {"role": "assistant", "content": label},
    ]}


def norm(ex):
    """Same normalization the validator uses, so near-duplicates cannot straddle the split."""
    return re.sub(r"\W+", " ", ex["messages"][1]["content"].lower()).strip()


def main():
    rng = random.Random(SEED)
    seen, examples = set(), []
    for label, templates in TEMPLATES.items():
        for _ in range(60):
            ex = make_example(rng, label, rng.choice(templates))
            key = norm(ex)
            if key not in seen:
                seen.add(key)
                examples.append(ex)
    for _ in range(90):
        label, template = rng.choice(HARD)
        ex = make_example(rng, label, template)
        key = norm(ex)
        if key not in seen:
            seen.add(key)
            examples.append(ex)
    rng.shuffle(examples)
    cut = int(len(examples) * 0.8)
    out = HERE / "data"
    out.mkdir(exist_ok=True)
    for name, rows in (("train.jsonl", examples[:cut]), ("val.jsonl", examples[cut:])):
        (out / name).write_text("\n".join(json.dumps(r) for r in rows) + "\n")
        print(f"{name}: {len(rows)} examples")


if __name__ == "__main__":
    main()
