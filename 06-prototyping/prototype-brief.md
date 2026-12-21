# Prototype Brief. Manager Skills-Gap View

## Decision this prototype informs

Whether to invest engineering time in a manager-facing skills view for Atlas Coach, and what that view must show for managers to act on it.

## Hypotheses

| ID | Hypothesis | Evidence that supports it | Evidence that rejects it |
|---|---|---|---|
| H1 | Managers can identify the team member with the largest development need within one minute | Four of five managers do so unprompted | Managers ask what the numbers mean |
| H2 | Managers trust a suggested plan more when it shows hours against the policy cap | Managers mention the cap when explaining their decision | Managers ignore the hours line |
| H3 | Managers want to edit a plan before approving it | Managers look for an edit control | Managers approve as shown |
| H4 | Managers read the view as a development tool | Managers describe next steps for the employee | Managers describe it as a ranking or rating |

## What to build

A single screen with three areas.

1. A team table listing each employee, role, start date, and total gap.
2. A detail panel for the selected employee with current and required levels per skill, a suggested 90-day plan, and total hours against the cap.
3. An assistant panel with three preset questions that return scripted answers and policy citations.

Constraints for the build are short. Use synthetic data only. Label the screen as a prototype. Label the assistant's answers as scripted. Keep everything in one file with no backend.

## Test plan

| Item | Detail |
|---|---|
| Participants | Five people managers, at least two from warehouse sites |
| Format | 30-minute moderated session, screen shared |
| Recording | Notes only, unless the participant consents to recording |
| Consent | Explain that the data is invented and that the session tests the design, never the participant |

## Session script

1. "This shows a team you have just taken over. Talk me through what you see."
2. "Who would you speak with first, and why?"
3. "Open that person. What would you do next?"
4. "Would you approve this plan as it stands? What would you change?"
5. "Try a question in the assistant panel. How much would you rely on that answer?"
6. "If your own manager saw this view of your team, how would you feel about it?"
7. "What is missing?"

Question 6 tests H4. A manager who answers with worry about being judged has told us the view reads as a rating.

## What happens after the sessions

Tally each hypothesis as supported, rejected, or unclear across the five sessions. Two or more rejections of H4 send the design back for rework before any build. Findings go to the steering group with direct participant quotes, used with permission.

## Responsible use notes

- Skill levels in a real deployment come from manager ratings and self-assessments, both of which carry bias. The product should show where each rating came from.
- Employees should see their own profile and be able to contest it.
- The view supports development conversations. Using it for pay, promotion, or discipline needs a separate review.
