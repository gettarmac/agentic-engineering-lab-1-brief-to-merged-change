"""The depot's day.

The depot is in Brisbane, which keeps UTC+10 all year. Timestamps are stored
in UTC, but every report, invoice and question from the counter is about the
depot's own day, so any date a person sees or types goes through here.
"""
from datetime import date, datetime, timedelta, timezone

DEPOT_TZ = timezone(timedelta(hours=10), "AEST")


def parse_timestamp(text):
    """A stored timestamp, e.g. "2026-03-01T14:30:00Z", as an aware datetime."""
    return datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def depot_date(text):
    """The depot's calendar day for a stored UTC timestamp."""
    return parse_timestamp(text).astimezone(DEPOT_TZ).date()


def today():
    """The depot's calendar day right now."""
    return datetime.now(DEPOT_TZ).date()


def parse_day(text):
    """A day typed by a person, e.g. "2026-03-02"."""
    return date.fromisoformat(text)


def days_between(start, end):
    return (end - start).days
