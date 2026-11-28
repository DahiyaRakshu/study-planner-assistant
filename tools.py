"""Offline tools for planning a student's revision schedule."""
from datetime import date

from langchain_core.tools import tool


@tool
def days_until_exam(exam_date: str) -> str:
    """Calculate whole days from today until an exam date written as YYYY-MM-DD."""
    try:
        target = date.fromisoformat(exam_date.strip())
    except (ValueError, AttributeError):
        return "I couldn't read that date. Please use YYYY-MM-DD, for example 2026-12-10."

    days = (target - date.today()).days
    if days < 0:
        return f"That date was {-days} day(s) ago. Please provide a future exam date."
    if days == 0:
        return "The exam date is today."
    return f"There are {days} day(s) until {target.isoformat()}."


@tool
def split_revision_hours(total_hours: float, subjects: str) -> str:
    """Divide available revision hours evenly among a comma-separated list of subjects."""
    try:
        hours = float(total_hours)
    except (TypeError, ValueError):
        return "Please give the available hours as a number greater than zero."
    if not 0 < hours <= 300:
        return "Please give a total greater than 0 and no more than 300 hours."
    if not isinstance(subjects, str):
        return "Please list subjects as comma-separated names."

    names = [name.strip() for name in subjects.split(",") if name.strip()]
    if not names:
        return "Please provide at least one subject, separated by commas."
    if len(names) > 20:
        return "Please use no more than 20 subjects at a time."

    per_subject = hours / len(names)
    plan = "; ".join(f"{name}: {per_subject:.1f} hours" for name in names)
    return f"Even split of {hours:g} hours across {len(names)} subjects: {plan}."


TOOLS = [days_until_exam, split_revision_hours]
