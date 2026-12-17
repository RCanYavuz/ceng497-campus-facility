# CENG 497 - Campus Facility Issue Reporting System

Course project (Phase 1 and Phase 2). This repository holds the code and test parts that go with the report: a clickable prototype, the test-driven code for FR-08, the test plan and the AI-use log.

## What is in this repository

| Path | What it is |
| --- | --- |
| `prototype/index.html` | Clickable prototype of the report-an-issue flow: 5 steps, fake data, no login. Open it in a browser, no install needed. |
| `prototype/test-sheet.md` | Test sheet (Turkish) for the usability test with 3 outside testers (NFR-02). |
| `prototype/USER-HELP.md` | One-page user help for the 5 steps (draft for report section 4). |
| `prototype/pre-test-ai.md` | Script-based walk-through of the prototype by an AI. It is not an outside test and is not NFR-02 evidence. |
| `tdd/` | Test-driven development of FR-08 (escalate an unassigned hazard issue). |
| `tdd/src/escalation.py` | The rule code: 30 min to level 1, 60 min to level 2, one record per level, retry after a failed notification, times compared in UTC. |
| `tdd/tests/` | The 12 TDD tests, one file per group of cycles (see below). |
| `tdd/extra_tests/` | 13 extra tests written after the code (characterization tests; not TDD evidence). |
| `tdd/evidence/` | Real pytest output of every red, green and refactor step, and the final runs. |
| `tdd/README.txt` | Short run guide and the rule in words (written before cycle 6). |
| `tdd/CALISTIRMA-OZETI.md` | Summary of running the tests on another machine and comparing with the evidence (Turkish). |
| `tdd/DEVIR.md` | Handover note for the code part (Turkish). |
| `test-plan/TEST-PLAN.md` | Test levels (unit, integration, system, acceptance) and the list of test cases TC-01 to TC-36. |
| `test-plan/TRACEABILITY.md` | Each Must requirement with its test cases, level and result. |
| `test-plan/REPORT-NOTES.md` | Draft texts for the report (TDD summary, AI-use statement, tester invitation). |
| `ai-kullanim-kaydi.md` | Dated log of everything an AI tool wrote or did (Turkish), for the AI-use note in the report. |
| `handover.md`, `karar-listesi.md`, `CENG497_Yapilanlar.md` | Team notes for the report side (not part of the code). |

## The TDD cycles (`tdd/`)

| Cycle | Tests | Evidence |
| --- | --- | --- |
| 1 to 4 | `tests/test_escalation.py` (8 tests: levels, thresholds, no repeat, catch-up) | `c1` to `c4` red/green/refactor |
| 5 | `tests/test_run_check.py` (2 tests: failed notification is retried) | `c5_*` |
| 6 | `tests/test_time_zones.py` (2 tests: daylight-saving changes do not change the elapsed minutes) | `c6_red.txt`, `c6_green.txt` |

Final outputs: `final_test_output.txt` (first 10 tests) and `final_test_output_cycle6.txt` (all 25).

## How to run

Needs Python 3.10 or newer.

```
cd tdd
pip install pytest
python -m pytest -v                 # the 12 TDD tests
python -m pytest extra_tests -v     # the 13 extra tests
python -m pytest tests extra_tests  # all 25
```

The prototype needs no command: open `prototype/index.html` in a browser.

## Notes

- Notifications in the tests use a fake notifier; real e-mail sending is not tested.
- Remaining risks: times without a time zone and a wrong server clock are not tested.
- The files in `tdd/evidence/` are the output of real runs; do not edit them by hand.
