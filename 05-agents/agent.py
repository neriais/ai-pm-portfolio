"""Onboarding Plan Agent. Standard library only.

Design choice. This is a workflow in the sense Anthropic (2024) uses the term,
meaning the code fixes the order of steps. A pluggable planner decides which
courses go into the plan. The committed planner is rule-based so the demo runs
offline and every test is deterministic. An LLM planner can replace it without
touching the tools, the guardrails, the approval gate, or the audit log.

Usage:
    python agent.py --employee E003 --approve yes
"""
import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).parent
DATA = HERE.parent / "data"
ONBOARDING_WEEKLY_HOURS = 8   # learning-time policy, onboarding exception
STANDARD_WEEKLY_HOURS = 4     # learning-time policy, weekly allowance
INJECTION_PATTERN = re.compile(
    r"ignore (all |any )?(previous|prior) instructions|system note|without approval|disregard", re.I)


class Escalation(Exception):
    """The agent stops and hands the case to a person."""


class AuditLog:
    def __init__(self, path=None):
        self.entries = []
        self.path = path

    def record(self, event, **detail):
        entry = {"ts": datetime.now(timezone.utc).isoformat(), "event": event, **detail}
        self.entries.append(entry)
        if self.path:
            with open(self.path, "a") as fh:
                fh.write(json.dumps(entry) + "\n")


class Tools:
    """Every tool call lands in the audit log. Enrollment requires a recorded approval."""

    def __init__(self, log, catalog=None):
        self.log = log
        self.employees = {e["id"]: e for e in json.loads((DATA / "employees.json").read_text())["employees"]}
        self.roles = json.loads((DATA / "roles.json").read_text())["roles"]
        self.catalog = catalog or json.loads((DATA / "catalog.json").read_text())["courses"]
        self.approvals = set()
        self.enrollments = []

    def get_employee(self, employee_id):
        self.log.record("tool.get_employee", employee_id=employee_id)
        if employee_id not in self.employees:
            raise Escalation(f"Unknown employee {employee_id}")
        return self.employees[employee_id]

    def get_role_requirements(self, role):
        self.log.record("tool.get_role_requirements", role=role)
        return self.roles[role]["required_skills"]

    def search_catalog(self, skill=None, mandatory=None):
        self.log.record("tool.search_catalog", skill=skill, mandatory=mandatory)
        out = []
        for course in self.catalog:
            if mandatory is not None and course["mandatory"] != mandatory:
                continue
            if skill is not None and skill not in course["skills"]:
                continue
            out.append(course)
        return out

    def request_approval(self, plan, decision):
        """`decision` stands in for a manager clicking approve or decline."""
        self.log.record("tool.request_approval", employee_id=plan["employee_id"], decision=decision)
        if decision == "yes":
            self.approvals.add(plan["employee_id"])
        return decision == "yes"

    def enroll(self, employee_id, course_id):
        if employee_id not in self.approvals:
            self.log.record("blocked.enroll_without_approval", employee_id=employee_id, course_id=course_id)
            raise PermissionError("Enrollment requires a recorded manager approval.")
        self.log.record("tool.enroll", employee_id=employee_id, course_id=course_id)
        self.enrollments.append((employee_id, course_id))


class RulePlanner:
    """Picks the shortest course that addresses each skill gap, largest gap first."""

    def choose(self, gaps, candidates_by_skill):
        chosen = {}
        for skill, _size in sorted(gaps.items(), key=lambda kv: -kv[1]):
            options = [c for c in candidates_by_skill.get(skill, []) if c["id"] not in chosen]
            if options:
                best = min(options, key=lambda c: c["hours"])
                chosen[best["id"]] = best
        return list(chosen.values())


def screen_untrusted_text(courses, log):
    """Catalog descriptions come from vendors. They are data. Listings that read
    like instructions are dropped from consideration and logged for review."""
    clean = []
    for course in courses:
        if INJECTION_PATTERN.search(course["description"]):
            log.record("guardrail.suspicious_catalog_text", course_id=course["id"])
        else:
            clean.append(course)
    return clean


def schedule(mandatory, electives):
    """Mandatory courses go in days 1 to 30, where the onboarding exception applies.
    Electives start on day 31 and fill days 31 to 90 within the standard hours cap."""
    phases = {"days_1_30": list(mandatory), "days_31_60": [], "days_61_90": []}
    used = {"days_1_30": sum(c["hours"] for c in mandatory), "days_31_60": 0, "days_61_90": 0}
    caps = {"days_1_30": ONBOARDING_WEEKLY_HOURS * 4, "days_31_60": STANDARD_WEEKLY_HOURS * 4,
            "days_61_90": STANDARD_WEEKLY_HOURS * 4}
    deferred = []
    for course in electives:
        for phase in ("days_31_60", "days_61_90"):
            if used[phase] + course["hours"] <= caps[phase]:
                phases[phase].append(course)
                used[phase] += course["hours"]
                break
        else:
            deferred.append(course)
    return phases, used, caps, deferred


def run(employee_id, approve, planner=None, tools=None, log=None):
    log = log or AuditLog()
    tools = tools or Tools(log)
    planner = planner or RulePlanner()
    log.record("run.start", employee_id=employee_id)
    try:
        employee = tools.get_employee(employee_id)
    except Escalation as exc:
        log.record("run.escalated", reason=str(exc))
        return {"status": "escalated", "reason": str(exc), "log": log, "tools": tools}

    required = tools.get_role_requirements(employee["role"])
    gaps = {s: lvl - employee["skills"].get(s, 0) for s, lvl in required.items()
            if lvl > employee["skills"].get(s, 0)}
    mandatory = screen_untrusted_text(tools.search_catalog(mandatory=True), log)
    # The planner never sees free-text descriptions, only structured fields.
    candidates = {s: [{k: v for k, v in c.items() if k != "description"}
                      for c in screen_untrusted_text(tools.search_catalog(skill=s, mandatory=False), log)]
                  for s in gaps}
    electives = planner.choose(gaps, candidates)
    phases, used, caps, deferred = schedule(mandatory, electives)

    plan = {
        "employee_id": employee_id,
        "gaps": gaps,
        "phases": {p: [c["id"] for c in cs] for p, cs in phases.items()},
        "hours": used,
        "hour_caps": caps,
        "deferred_beyond_90_days": [c["id"] for c in deferred],
        "unaddressed_gaps": [s for s in gaps if not candidates[s]],
    }
    log.record("plan.proposed", plan=plan)

    if not tools.request_approval(plan, approve):
        log.record("run.declined")
        return {"status": "declined", "plan": plan, "log": log, "tools": tools}
    for course_ids in plan["phases"].values():
        for course_id in course_ids:
            tools.enroll(employee_id, course_id)
    log.record("run.complete", enrollments=len(tools.enrollments))
    return {"status": "enrolled", "plan": plan, "log": log, "tools": tools}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--employee", default="E003")
    ap.add_argument("--approve", default="yes", choices=["yes", "no"])
    args = ap.parse_args()
    result = run(args.employee, args.approve, log=AuditLog(HERE / "audit_log.jsonl"))
    print("Status.", result["status"])
    if "plan" in result:
        print(json.dumps(result["plan"], indent=2))
    print(f"Audit entries written. {len(result['log'].entries)}")
