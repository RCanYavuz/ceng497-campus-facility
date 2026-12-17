# Test plan: Campus Facility Issue Reporting System

Draft of 17 Dec 2026. Scope: all **Must** requirements of the Phase 1 report (13). Should and Could requirements are listed at the end.

## 1. Approach
| Level | Tool | Used for |
| --- | --- | --- |
| Unit (automated) | Python + pytest | Rules and logic (escalation, status workflow, access rules, report counts) |
| Integration / API (automated, planned) | pytest against the running test server | Saving, roles, HTTPS, sessions, restart |
| Prototype check | Click-through of `prototype/index.html`; the scripted check below | Screen content (FR-15, NFR-04 notice, field messages) |
| Usability test | `prototype/test-sheet.md`, 3 outside testers | NFR-02 |
| Manual | Checklist | Backup log, restart check |

Test data: fake users (one per role: reporter, coordinator, technician, administrator), 20 test reports, 50 test issues for filters. No real people, no real e-mail addresses.

## 2. Entry and exit criteria
- Entry: requirement has an acceptance criterion; test data exists.
- Exit: every Must requirement has at least one test that passed, or an open defect with an owner.

## 3. Test cases for Must requirements
Status: **Done** = exists and passes now; **Prototype** = can be checked on the prototype now; **Planned** = needs Phase 2 implementation.

| TC | Req | Test | Expected result (from acceptance criterion) | Type | Status |
| --- | --- | --- | --- | --- | --- |
| TC-01 | FR-01 | Submit a report with building, room, category, description | Saved with a unique ID within 2 s | API | Planned |
| TC-02 | FR-01 | Submit with one field missing (repeat for each of the 4 fields) | Rejected; the message names the missing field | Unit + prototype | Prototype (messages), Planned (server) |
| TC-03 | FR-03 | Submit a report marked as danger | Hazard label shown; it is at the top of the coordinator queue | Unit | Planned |
| TC-04 | FR-04 | Change a status, then refresh the reporter's list | New status and time shown | API | Planned |
| TC-05 | FR-04 | Reporter A opens the report of reporter B | Refused | API | Planned |
| TC-06 | FR-05 | Coordinator assigns a New issue | Status Assigned; in the technician's list within 1 min | API | Planned |
| TC-07 | FR-05 | Reporter, technician and administrator try to assign | Refused | API | Planned |
| TC-08 | FR-06 | Technician moves Assigned → In progress → Resolved | Accepted; user and time stored on each change | Unit | Planned |
| TC-09 | FR-06 | Try every other transition (for example New → Resolved) | Rejected | Unit | Planned |
| TC-10 to TC-17 | FR-08 | 8 tests in `tdd/tests/test_escalation.py` (30 min level 1; just before 30; non-hazard; assigned; no repeat; 60 min level 2; just before 60; 75 min both levels) | Rule of the decision table holds | Unit | **Done** |
| TC-18 | FR-08 | `test_failed_notification_is_retried_at_the_next_check` | Failed notice not recorded, retried at next check | Unit | **Done** |
| TC-19 | FR-08 | `test_successful_notification_is_sent_only_once` | One notice per level and issue | Unit | **Done** |
| TC-20 | FR-09 | Open-issue counts by building and category on the test data set | Equal to a manual count | Unit | Planned |
| TC-21 | FR-09 | Average repair time per month | Resolved time minus Created time, in hours | Unit | Planned |
| TC-22 | FR-10 | Each of 4 roles against each function in the access table | Allowed pairs succeed, all others refused | API | Planned |
| TC-23 | FR-15 | Open the first screen of the report form | Emergency notice visible | Prototype | **Prototype** (checked by script) |
| TC-24 | FR-15 | Move through all form screens before submitting | Notice stays visible, cannot be hidden | Prototype | **Prototype** (checked by script) |
| TC-25 | NFR-02 | Usability test, task 1 of the test sheet, 3 outside testers | At least 2 of 3 finish in ≤ 3 min and ≤ 6 page loads without help | Usability | Prototype (to run) |
| TC-26 | NFR-04 | Reporter, technician, coordinator, administrator view identity and photo | Only reporter, assigned technician and coordinator see them | API | Planned |
| TC-27 | NFR-04 | Open an administrator report | No name, e-mail or photo | API | Planned |
| TC-28 | NFR-04 | Open the photo step of the form | Warning not to photograph people is shown | Prototype | **Prototype** (checked by script) |
| TC-29 | NFR-05 | Inspect the database | No plain-text password; salted hashes only | API | Planned |
| TC-30 | NFR-05 | Request the site over HTTP | Redirected to HTTPS | API | Planned |
| TC-31 | NFR-05 | Stay idle 31 minutes | New login required | API | Planned |
| TC-32 | NFR-07 | Force a restart with 20 confirmed reports | All 20 present | Manual | Planned |
| TC-33 | NFR-07 | Read the backup log after several days | One entry per day | Manual | Planned |

## 4. Known gaps in the tests that exist now
1. FR-08 tests use a fake notifier. Real e-mail delivery and the "Escalated" label on the issue page are not tested.
2. FR-08 tests use naive datetimes; time zone and daylight-saving changes are not tested (named in `tdd/README.txt`).
3. The audit-log entries that FR-08 requires are not produced or tested yet (FR-14 is Should).
4. TC-23, TC-24, TC-28 were checked on the prototype only; the real system needs its own tests.
5. NFR-02 counts page loads; the prototype is one page with 6 steps, so the page-load limit is only approximated.

## 5. Other requirements (not Must)
FR-02, FR-07, FR-11, FR-12, FR-14, FR-16, FR-17, NFR-01, NFR-06, NFR-08, NFR-09 (Should) and FR-13, NFR-03 (Could) get tests after the Must tests, in priority order. The acceptance criterion of each is the expected result.

## 6. Risks
- Few Must tests can run before Phase 2 code exists; most are Planned.
- Three testers is a small sample; a result only shows whether the limit looks reachable.
