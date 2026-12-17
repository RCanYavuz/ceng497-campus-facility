"""Extra FR-08 tests (gap check), written after the 5 TDD cycles.

These are characterization tests: they describe what the code does now and were NOT
written red-first, so they are not part of the TDD evidence in ../evidence/.
Run from the tdd/ folder:  python -m pytest extra_tests -v
"""
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import pytest

from escalation import Issue, NotificationError, due_escalations, run_check

NOW = datetime(2026, 12, 21, 10, 0)


def make_issue(age, hazard=True, status="New", issue_id=1, now=NOW):
    return Issue(id=issue_id, hazard=hazard, status=status, created_at=now - age)


class RecordingNotifier:
    """Fake channel. Fails for the (issue_id, level) pairs listed in `fail_for`."""

    def __init__(self, fail_for=()):
        self.fail_for = set(fail_for)
        self.sent = []

    def send(self, escalation):
        if (escalation.issue_id, escalation.level) in self.fail_for:
            raise NotificationError("channel is down")
        self.sent.append(escalation)


# ---- Who is notified (acceptance criterion of FR-08) ----
def test_level_1_notifies_coordinator_on_duty_and_campus_security():
    notifier = RecordingNotifier()
    run_check([make_issue(timedelta(minutes=30))], NOW, set(), notifier)

    assert [e.recipients for e in notifier.sent] == [("coordinator_on_duty", "campus_security")]


def test_level_2_notifies_only_the_facilities_manager():
    notifier = RecordingNotifier()
    done = {(1, 1)}
    run_check([make_issue(timedelta(minutes=60))], NOW, done, notifier)

    assert [(e.level, e.recipients) for e in notifier.sent] == [(2, ("facilities_manager",))]


# ---- Boundaries ----
def test_exactly_60_minutes_creates_level_2():
    result = due_escalations([make_issue(timedelta(minutes=60))], NOW, {(1, 1)})

    assert [e.level for e in result] == [2]


# ---- Status: only "New" escalates ----
@pytest.mark.parametrize("status", ["Assigned", "In progress", "Resolved", "Closed", "Rejected"])
def test_no_escalation_for_any_status_other_than_new(status):
    result = due_escalations([make_issue(timedelta(minutes=90), status=status)], NOW, set())

    assert result == []


# ---- Failures ----
def test_failed_level_1_does_not_block_level_2_and_is_retried_alone():
    issues = [make_issue(timedelta(minutes=75))]
    done = set()

    first = run_check(issues, NOW, done, RecordingNotifier(fail_for={(1, 1)}))
    assert [e.level for e in first.sent] == [2]
    assert [e.level for e in first.failed] == [1]
    assert done == {(1, 2)}

    retry = RecordingNotifier()
    second = run_check(issues, NOW + timedelta(minutes=1), done, retry)
    assert [e.level for e in second.sent] == [1]
    assert done == {(1, 1), (1, 2)}


def test_a_failure_for_one_issue_does_not_stop_other_issues():
    issues = [
        make_issue(timedelta(minutes=40), issue_id=1),
        make_issue(timedelta(minutes=40), issue_id=2),
    ]
    done = set()
    result = run_check(issues, NOW, done, RecordingNotifier(fail_for={(1, 1)}))

    assert [e.issue_id for e in result.sent] == [2]
    assert [e.issue_id for e in result.failed] == [1]
    assert done == {(2, 1)}


def test_failed_notification_leaves_the_record_set_unchanged():
    done = set()
    run_check([make_issue(timedelta(minutes=30))], NOW, done, RecordingNotifier(fail_for={(1, 1)}))

    assert done == set()


# ---- Time handling (known risk in tdd/README.txt) ----
def test_utc_aware_times_give_the_right_minutes():
    now = datetime(2026, 12, 21, 10, 0, tzinfo=timezone.utc)
    issue = make_issue(timedelta(minutes=30), now=now)

    assert [e.level for e in due_escalations([issue], now, set())] == [1]


def test_mixing_naive_and_aware_times_raises_an_error():
    issue = make_issue(timedelta(minutes=30))  # naive created_at
    aware_now = datetime(2026, 12, 21, 10, 0, tzinfo=timezone.utc)

    with pytest.raises(TypeError):
        due_escalations([issue], aware_now, set())


@pytest.mark.xfail(strict=True, reason=(
    "KNOWN BUG RISK: with the same ZoneInfo on both times, Python subtracts wall-clock "
    "times, so a daylight-saving jump counts 95 minutes where 35 really passed."))
def test_daylight_saving_jump_does_not_change_elapsed_minutes():
    berlin = ZoneInfo("Europe/Berlin")
    created = datetime(2026, 3, 29, 1, 30, tzinfo=berlin)   # CET, before the jump
    now = datetime(2026, 3, 29, 3, 5, tzinfo=berlin)         # CEST, 35 real minutes later
    issue = Issue(id=1, hazard=True, status="New", created_at=created)

    assert [e.level for e in due_escalations([issue], now, set())] == [1]  # not level 2
