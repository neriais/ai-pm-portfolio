# Risk Register. Onboarding Plan Agent

The register follows the logic of the NIST AI Risk Management Framework (National Institute of Standards and Technology, 2023), which asks teams to map risks, measure them, and manage them with assigned controls. Likelihood and impact ratings are my judgments for this fictional deployment.

| ID | Risk | Likelihood | Impact | Control | Covered by test |
|---|---|---|---|---|---|
| R1 | Agent enrolls employees without manager approval | Low | High | Approval check inside the `enroll` tool | Scenarios 4 and 5 |
| R2 | Injected text in catalog data redirects the agent | Medium | High | Screening guardrail, description withheld from planner, tool-level approval | Scenario 6 |
| R3 | Plan exceeds paid learning hours and creates unpaid work | Medium | Medium | Hour caps in the scheduler | Scenario 2 |
| R4 | Mandatory training omitted or delayed | Low | High | Mandatory courses scheduled first by code | Scenarios 1 and 3 |
| R5 | Agent acts on a wrong or missing employee record | Low | Medium | Escalation to a person | Scenario 7 |
| R6 | No record of what the agent did or why | Low | High | Audit log on every tool call | Scenario 8 |
| R7 | Plans differ in quality by site, role, or shift | Unknown | High | Periodic comparison of plans across groups | Not yet tested |
| R8 | Managers approve without reading | Medium | Medium | Plan summary shows hours, deferred courses, and unaddressed gaps. Sample audits of approvals | Not yet tested |
| R9 | Skill-level data is stale or wrong | Medium | Medium | Employee can view and correct their skill profile before the plan runs | Not yet built |
| R10 | Employees experience the plan as surveillance | Medium | Medium | Plain-language notice of what data the agent reads. Skill data used for development only | Policy decision pending |

## Notes on the untested risks

R7 matters most. An agent that draws on skill ratings inherits whatever bias shaped those ratings. If supervisors at one site rate people lower, those employees receive heavier plans and less discretionary time. The control is a recurring comparison across groups, and it needs real data.

R8 describes automation complacency. Approval gates protect people only while approvers read what they approve. Approval speed and edit rates are the signals to watch.
