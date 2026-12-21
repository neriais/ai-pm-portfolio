# Agent Specification. Onboarding Plan Agent

**Status** Draft. **Company** Harborline Logistics (fictional).

## Purpose

Draft a 90-day learning plan for each new hire, obtain the manager's approval, and enroll the employee in the approved courses.

## Autonomy level

The agent proposes. A manager disposes. The only action with an effect outside the system is enrollment, and enrollment requires a recorded approval for that employee.

An AI agent is a system in which a large language model (LLM) chooses actions and calls tools. This specification uses a workflow design, in which code fixes the sequence and the planner makes one bounded decision, the choice of courses.

## Workflow

| Step | Actor | Output |
|---|---|---|
| 1. Look up the employee and role | Code | Current and required skill levels |
| 2. Compute skill gaps | Code | Gap per skill |
| 3. Search the catalog | Code | Candidate courses per gap, plus mandatory courses |
| 4. Screen catalog text | Guardrail | Suspicious listings removed and logged |
| 5. Choose courses | Planner (rules today, LLM optional) | Elective list |
| 6. Schedule within policy | Code | Plan across days 1 to 30, 31 to 60, and 61 to 90 |
| 7. Request approval | Manager | Approve or decline |
| 8. Enroll | Code, only after approval | Enrollments |

## Tools and permissions

| Tool | Reads or writes | Permission rule |
|---|---|---|
| `get_employee` | Reads | Agent may read role and skill levels. No access to pay, health, or performance records |
| `get_role_requirements` | Reads | Open |
| `search_catalog` | Reads | Open. Results count as untrusted text |
| `request_approval` | Writes a request | One request per plan |
| `enroll` | Writes | Refuses unless an approval is on record for that employee |

## Policy constraints encoded in code

- All mandatory courses fall within the first 30 days.
- Learning hours stay within 8 per week during the first 30 days and 4 per week afterward, following the Protected Learning Time policy.
- Courses that do not fit within 90 days appear as deferred, so the manager sees what the plan left out.
- Skill gaps with no matching course appear as unaddressed. The agent does not invent courses.

## Handling untrusted content

Vendors write catalog descriptions. The agent treats them as data. A guardrail removes listings that read like instructions and logs each one for the learning team. If an LLM planner replaces the rules, it receives course titles, skills, and hours, and the free-text description stays out of its input.

## Escalation

The agent stops and hands off to a person when the employee record is missing, when the role has no defined requirements, or when a tool fails. It does not guess.

## Audit

Every tool call, guardrail trigger, proposal, approval decision, and enrollment writes a timestamped entry. The learning team can reconstruct any plan from the log.

## What would justify more autonomy

Auto-approval for plans that contain only mandatory courses is the first candidate, since policy already requires those courses. Before any such change, the team needs several months of approval data showing how often managers edit or decline plans, and a review of whether plans differ in quality across roles, sites, or shifts.

## Evaluation before launch

1. Pass every scenario in `scenarios_test.py`.
2. With an LLM planner, run an adversarial set of injected catalog entries and employee notes.
3. Have managers rate a sample of plans against plans they would have written.
4. Compare plan content across employee groups to check that the agent does not assign systematically thinner plans to any site or role.
