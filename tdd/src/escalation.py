from dataclasses import dataclass
from datetime import datetime, timezone

# (level, minutes unassigned, who is notified)
LEVELS = (
    (1, 30, ("coordinator_on_duty", "campus_security")),
    (2, 60, ("facilities_manager",)),
)


@dataclass(frozen=True)
class Issue:
    id: int
    hazard: bool
    status: str
    created_at: datetime


@dataclass(frozen=True)
class Escalation:
    issue_id: int
    level: int
    recipients: tuple


def _is_open_hazard(issue):
    return issue.hazard and issue.status == "New"


def _in_utc(moment):
    # Aware times are compared in UTC, so a daylight-saving change cannot add or
    # remove an hour. Naive times are left as they are.
    return moment.astimezone(timezone.utc) if moment.tzinfo is not None else moment


def _minutes_since(created_at, now):
    return (_in_utc(now) - _in_utc(created_at)).total_seconds() / 60


def due_escalations(issues, now, already_done):
    result = []
    for issue in issues:
        if not _is_open_hazard(issue):
            continue
        minutes = _minutes_since(issue.created_at, now)
        for level, threshold, recipients in LEVELS:
            if minutes >= threshold and (issue.id, level) not in already_done:
                result.append(Escalation(issue.id, level, recipients))
    return result


class NotificationError(Exception):
    """Raised by a notifier when a message could not be delivered."""


@dataclass
class CheckResult:
    sent: list
    failed: list


def _try_send(escalation, notifier):
    try:
        notifier.send(escalation)
    except NotificationError:
        return False
    return True


def run_check(issues, now, already_done, notifier):
    sent, failed = [], []
    for escalation in due_escalations(issues, now, already_done):
        if _try_send(escalation, notifier):
            already_done.add((escalation.issue_id, escalation.level))
            sent.append(escalation)
        else:
            failed.append(escalation)  # not recorded, so the next check tries again
    return CheckResult(sent=sent, failed=failed)
