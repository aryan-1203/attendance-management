"""People who stay on the employee master but are omitted from the attendance register and reports."""
from __future__ import annotations

from app.models import Employee

# Matched on the person's full name, ignoring case and extra spaces.
HIDDEN_FROM_ATTENDANCE_AND_REPORTS = frozenset({
    "kanishk agarwal",
    "saurabh khodke",
    "anirudh dhakar",
    "rahul pandey",
    "rammuni diwan",
    "harendra singh matiyali",
    "sakshi kulshreshtha",
    "pratham maheshwari",
    "mangesh madhavrao bodake",
    "poonam shinde",
    "rohit baheti",
    "kamakshi dange",
    "prerna singh",
    "aryan shrivastava",
    "shraddha rajeshirke",
    "chandrani chakraborti",
    "shikha singh",
    "supriya yadav",
})


def normalize_name(name: str | None) -> str:
    return " ".join((name or "").casefold().split())


def is_hidden_name(name: str | None) -> bool:
    return normalize_name(name) in HIDDEN_FROM_ATTENDANCE_AND_REPORTS


def is_hidden_employee(emp: Employee | None) -> bool:
    return bool(emp) and is_hidden_name(emp.full_name)


def visible_employees(employees: list[Employee]) -> list[Employee]:
    return [e for e in employees if not is_hidden_employee(e)]
