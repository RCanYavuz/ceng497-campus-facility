# Test plan: Campus Facility Issue Reporting System

Draft of 17 Dec 2026. Scope: all **Must** requirements of the Phase 1 report (13). Levels follow the Phase 2 brief: unit, integration, system, acceptance. Should and Could requirements are listed at the end.

## 1. Test levels and what each checks
| Level | What it checks in our system | Tool / evidence |
| --- | --- | --- |
| Unit | One rule or function alone: escalation rule, status transitions, validation of the 4 form fields, hazard flag and queue order, report counts and repair time | Python + pytest; `tdd/` |
| Integration | Modules together through the API and the database: saving a report, roles and access, assignment, passwords, privacy of identity and photo | pytest against the running test server (planned) |
| System | The whole system through its screens and environment: emergency notice and warnings on the form, HTTPS redirect, session timeout, restart, daily backup | Click-through of `prototype/index.html` now; test server later |
| Acceptance | The system does what the users need: the main flow end to end for the four roles, and the usability test with outside users (NFR-02) | `prototype/test-sheet.md`, 3 outside testers; TC-35 |

Test data: fake users (one per role: reporter, coordinator, technician, administrator), 20 test reports, 50 test issues for filters. No real people, no real e-mail addresses.

## 2. Entry and exit criteria
- Entry: requirement has an acceptance criterion; test data exists.
- Exit: every Must requirement has at least one test that passed, or an open defect with an owner.

## 3. Test cases for Must requirements
Status: **Done** = exists and passes now; **Prototype** = can be checked on the prototype now; **Planned** = needs Phase 2 implementation.

| TC | Req | Test | Expected result (from acceptance criterion) | Level | Status |
| --- | --- | --- | --- | --- | --- |
| TC-01 | FR-01 | Submit a report with building, room, category, description | Saved with a unique ID within 2 s | Integration | Planned |
| TC-02 | FR-01 | Submit with one field missing (repeat for each of the 4 fields) | Rejected; the message names the missing field | Unit (server), System (prototype) | Prototype (messages), Planned (server) |
| TC-03 | FR-03 | Submit a report marked as danger | Hazard label shown; it is at the top of the coordinator queue | Unit | Planned |
| TC-04 | FR-04 | Change a status, then refresh the reporter's list | New status and time shown | Integration | Planned |
| TC-05 | FR-04 | Reporter A opens the report of reporter B | Refused | Integration | Planned |
| TC-06 | FR-05 | Coordinator assigns a New issue | Status Assigned; in the technician's list within 1 min | Integration | Planned |
| TC-07 | FR-05 | Reporter, technician and administrator try to assign | Refused | Integration | Planned |
| TC-08 | FR-06 | Technician moves Assigned → In progress → Resolved | Accepted; user and time stored on each change | Unit | Planned |
| TC-09 | FR-06 | Try every other transition (for example New → Resolved) | Rejected | Unit | Planned |
| TC-10 to TC-17 | FR-08 | 8 tests in `tdd/tests/test_escalation.py` (30 min level 1; just before 30; non-hazard; assigned; no repeat; 60 min level 2; just before 60; 75 min both levels) | Rule of the decision table holds | Unit | **Done** |
| TC-18 | FR-08 | `test_failed_notification_is_retried_at_the_next_check` | Failed notice not recorded, retried at next check | Unit | **Done** |
| TC-36 | FR-08 | 2 tests in `tdd/tests/test_time_zones.py` (cycle 6): a spring-forward and a fall-back daylight-saving change do not change the elapsed minutes | Escalation level follows real elapsed time | Unit | **Done** (red then green, `tdd/evidence/c6_*`) |
| TC-34 | FR-08 | 13 extra tests in `tdd/extra_tests/test_escalation_extra.py` (recipients per level, exactly 60 min, every non-New status, level 1 fails but level 2 goes out, one failing issue does not stop others, records unchanged on failure, UTC, naive/aware mix) | Gap check; not TDD evidence | Unit | **Done** (13 pass) |
| TC-19 | FR-08 | `test_successful_notification_is_sent_only_once` | One notice per level and issue | Unit | **Done** |
| TC-20 | FR-09 | Open-issue counts by building and category on the test data set | Equal to a manual count | Unit | Planned |
| TC-21 | FR-09 | Average repair time per month | Resolved time minus Created time, in hours | Unit | Planned |
| TC-22 | FR-10 | Each of 4 roles against each function in the access table | Allowed pairs succeed, all others refused | Integration | Planned |
| TC-23 | FR-15 | Open the first screen of the report form | Emergency notice visible | System | **Prototype** (checked by script) |
| TC-24 | FR-15 | Move through all form screens before submitting | Notice stays visible, cannot be hidden | System | **Prototype** (checked by script) |
| TC-25 | NFR-02 | Usability test, task 1 of the test sheet, 3 outside testers | At least 2 of 3 finish in ≤ 3 min and ≤ 6 page loads without help | Acceptance | Prototype (to run) |
| TC-26 | NFR-04 | Reporter, technician, coordinator, administrator view identity and photo | Only reporter, assigned technician and coordinator see them | Integration | Planned |
| TC-27 | NFR-04 | Open an administrator report | No name, e-mail or photo | Integration | Planned |
| TC-28 | NFR-04 | Open the photo step of the form | Warning not to photograph people is shown | System | **Prototype** (checked by script) |
| TC-29 | NFR-05 | Inspect the database | No plain-text password; salted hashes only | Integration | Planned |
| TC-30 | NFR-05 | Request the site over HTTP | Redirected to HTTPS | System | Planned |
| TC-31 | NFR-05 | Stay idle 31 minutes | New login required | System | Planned |
| TC-32 | NFR-07 | Force a restart with 20 confirmed reports | All 20 present | System | Planned |
| TC-33 | NFR-07 | Read the backup log after several days | One entry per day | System | Planned |
| TC-35 | FR-01, FR-04, FR-05, FR-06 | Main flow end to end with one user per role: reporter files an issue, coordinator assigns it, technician sets In progress and Resolved, reporter sees each status | Each step succeeds; the reporter's list shows the final status and time | Acceptance | Planned |

## 4. Known gaps in the tests that exist now
1. FR-08 tests use a fake notifier. Real e-mail delivery and the "Escalated" label on the issue page are not tested.
2. Time zones: the first 10 TDD tests use naive datetimes. The daylight-saving defect (95 minutes counted where 35 passed) was found by an extra test and fixed in TDD cycle 6 (TC-36): aware times are now compared in UTC. Still untested: naive times in a real zone and a wrong server clock.
3. The audit-log entries that FR-08 requires are not produced or tested yet (FR-14 is Should).
4. TC-23, TC-24, TC-28 were checked on the prototype only; the real system needs its own tests.
5. NFR-02 counts page loads; the prototype is one page with 5 steps (best path = 5 screens, one spare under the limit of 6), so the page-load limit is only approximated.

## 5. Other requirements (not Must)
FR-02, FR-07, FR-11, FR-12, FR-14, FR-16, FR-17, NFR-01, NFR-06, NFR-08, NFR-09 (Should) and FR-13, NFR-03 (Could) get tests after the Must tests, in priority order. The acceptance criterion of each is the expected result.

## 6. Risks
- Few Must tests can run before Phase 2 code exists; most are Planned.
- Three testers is a small sample; a result only shows whether the limit looks reachable.
