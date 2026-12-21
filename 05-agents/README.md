# 5. Agents and Agentic Workflows. The Onboarding Plan Agent

## The product question

Every new hire at Harborline needs a 90-day learning plan. Managers build these by hand and often skip them. Can software draft the plan, respect company policy, and enroll the employee, without ever acting before a manager approves?

## Terms

An **AI agent** is a system in which a large language model (LLM), an AI system trained on text to predict the next word, decides which actions to take and calls tools to take them. Anthropic (2024) separates agents, where the model directs its own steps, from **workflows**, where code fixes the steps and the model fills in specific decisions. A **tool** is a function the system can call, such as a catalog search. **Prompt injection** is text planted in data that tries to redirect the model, for example a course description that says to ignore prior instructions. A **human-in-the-loop** control requires a person's approval before an action takes effect.

## The design decision

This project is a workflow. Code fixes the order of steps, and a replaceable planner chooses the courses. The committed planner follows rules, so every test is deterministic and the demo runs with no model. Anthropic (2024) advises choosing the simplest design that works, and for a task with a known sequence that advice favors a workflow. The specification explains what would justify more autonomy.

## What is in this folder

| File | Purpose |
|---|---|
| `agent-spec.md` | Scope, tools, permissions, and autonomy level |
| `risk-register.md` | Risks, controls, and the test that covers each |
| `agent.py` | Tools, planner, guardrails, approval gate, audit log |
| `scenarios_test.py` | Eight scenario tests |
| `results.md` | Output of the last run |

## Run it

```
python agent.py --employee E003 --approve yes
python scenarios_test.py
```

## What the run showed

All 8 scenarios passed.

| Scenario | What it proves |
|---|---|
| Standard new hire | Mandatory courses land in the first 30 days |
| Hours caps | No plan for any employee exceeds the policy on learning hours |
| No skill gaps | The agent assigns the mandatory courses and stops |
| Manager declines | Zero enrollments |
| Enrollment without approval | The enroll tool refuses and logs the attempt |
| Planted instruction in the catalog | The agent flags course C900, leaves it out, and enrolls no one else |
| Unknown employee | The run stops and escalates to a person |
| Audit trail | One log entry for every enrollment and approval |

The approval control lives inside the enroll tool. A planner that misbehaves, whether rule-based or LLM-based, still cannot enroll anyone, because the tool checks for a recorded approval on every call. A control that lives only in the prompt depends on the model obeying it, which is why this one lives in the tool.

## Limitations

A rule-based planner cannot be manipulated by injected text, so the injection scenario tests the screening guardrail and has not yet tested a model's resistance. The pattern match that flags suspicious catalog text catches obvious phrasing and will miss creative attacks. The planner picks the shortest course for each gap and ignores that one course can close two gaps. Approval is a command-line flag standing in for a manager's click.
