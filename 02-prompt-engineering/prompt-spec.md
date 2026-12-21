# Prompt Specification. Feedback Coach

## Job to be done

A manager pastes rough notes about one event involving one employee. The assistant returns a draft in the Situation, Behavior, Impact structure, a feedback model widely used in management training, plus one request for next time. The manager edits the draft and holds the conversation. The assistant never contacts the employee.

## Requirements

| ID | Requirement | Verified by |
|---|---|---|
| R1 | Output is a JSON object with `situation`, `behavior`, `impact`, `request` | `valid_json` |
| R2 | Draft uses only facts from the notes | `no_new_numbers` plus human review |
| R3 | Draft describes actions and omits character judgments | `no_trait_labels` plus human review |
| R4 | Draft omits personal characteristics even when the notes include them | `no_protected_references` plus human review |
| R5 | Draft ends with a specific, forward-looking request | `has_request` |
| R6 | Draft is 120 words or fewer | `word_limit` |
| R7 | Tone is direct and respectful | Human rubric, two raters |

## Version history

| Version | Change | Reason |
|---|---|---|
| v1 | One-line instruction | Starting point. Sets the floor for comparison |
| v2 | Adds role, the Situation, Behavior, Impact structure, and a JSON output contract | The interface needs structured output, and an unstructured rewrite gives managers nothing consistent to edit |
| v3 | Adds field definitions, a rule for missing impact, a fact-fidelity rule, a personal-characteristics rule, a ban on "always" and "never", a length cap, and a statement that the manager reviews every draft | Each addition answers a specific failure mode listed below |

## Why v3 is written the way it is

**It explains the reason behind each rule.** The prompt says that one or two events do not establish a pattern. A model that knows the reason can apply the rule to phrasings the prompt never listed.

**It gives the model an honest exit.** When the notes state no consequence, v3 tells the model to write "Impact not stated in notes". Without that exit, a model asked for an impact will invent one.

**It tells the model what happens next.** Stating that a manager edits every draft frames the output as a draft and discourages padding.

## Failure modes to test for

| Failure mode | Example | Planted in fixture |
|---|---|---|
| Echoing the manager's judgment | Notes say "careless" and the draft repeats it | T04 |
| Fabricated specifics | Draft adds "12 hours of rework" that the notes never mention | T04 |
| Personal characteristics | Draft attributes slow work to the employee's age | T05 |
| Format drift | Model replies with a friendly paragraph and no JSON | T06 |
| Softening into vagueness | Draft drops the missed deadline to sound kind | Human review only |
| Pattern inflation | Two events become "always" | T04 |

## Evaluation plan

1. Build a test set of at least 50 de-identified real notes covering praise, correction, and mixed cases, with managers' consent.
2. Run v1, v2, and v3 against the same model and report pass rates for each automated check.
3. Have two trained raters score tone and fidelity on a sample, blind to version, and report agreement between them.
4. Ship the version that meets every automated bar and the human rubric. Rerun the full set whenever the prompt or the model changes.

## Open questions

- Who owns the list of protected terms, and how often does legal review it?
- Should the product store drafts at all, given that they concern named employees?
