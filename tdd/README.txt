CENG 497 Phase 2 - TDD for FR-08 "Escalate unassigned hazard issue"
Language: Python 3.10+ ; test tool: pytest

Run (from this folder):
  pip install pytest
  python -m pytest -v

Files:
  src/escalation.py          rule code (due_escalations, run_check)
  tests/test_escalation.py   cycles 1-4 (rule logic)
  tests/test_run_check.py    cycle 5 (notification failure and retry)
  evidence/                  pytest output of every red / green / refactor step

Rule (FR-08): a hazard issue still "New" after 30 min -> level 1 (coordinator on
duty + campus security); after 60 min -> level 2 (facilities manager). At most one
record per level and issue. A failed notification is not recorded and is retried
at the next check (every minute).

Remaining risk: all times are naive datetimes in one local zone; a wrong clock or a
time-zone / daylight-saving change in the real system could shift an escalation.
Not covered by these tests.

AI use: the tests and code were drafted with Claude and reviewed by the team.
