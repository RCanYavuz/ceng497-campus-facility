# Traceability table (Must requirements → tests)

Every Must requirement has at least one test. Details of each test are in `TEST-PLAN.md`.

| Requirement | Priority | Test cases | Test level | Result or planned evidence |
| --- | --- | --- | --- | --- |
| FR-01 Create an issue with 4 fields | Must | TC-01, TC-02, TC-35 | Integration, Unit, System, Acceptance | Prototype: field names in error messages checked by script (passed). Server tests planned |
| FR-03 Mark an issue as danger | Must | TC-03 | Unit | Planned (pytest) |
| FR-04 Reporter sees own status and history | Must | TC-04, TC-05, TC-35 | Integration, Acceptance | Planned (API tests, end-to-end run) |
| FR-05 Coordinator assigns issues | Must | TC-06, TC-07, TC-35 | Integration, Acceptance | Planned |
| FR-06 Technician sets status | Must | TC-08, TC-09, TC-35 | Unit, Acceptance | Planned (pytest) |
| FR-08 Escalate unassigned hazard issue | Must | TC-10 to TC-19, TC-34, TC-36 | Unit | **Passed:** 12 TDD tests and 13 extra tests, 25 of 25 (`tdd/evidence/final_test_output_cycle6.txt`); the first 10 also in `final_test_output.txt`. E-mail delivery not tested |
| FR-09 Administrator report | Must | TC-20, TC-21 | Unit | Planned (test data set, manual count) |
| FR-10 Login and roles | Must | TC-22 | Integration | Planned (4 roles x access table) |
| FR-15 Emergency notice on the form | Must | TC-23, TC-24 | System | **Passed on prototype** (scripted check, steps 1 to 4). Repeat in a real browser |
| NFR-02 First-time user in 3 min and 6 page loads | Must | TC-25 | Acceptance | Planned: 3 outside testers. AI pre-test (not evidence): best path 5 screens |
| NFR-04 Privacy of identity and photo | Must | TC-26, TC-27, TC-28 | Integration, System | Photo warning **passed on prototype**; access tests planned |
| NFR-05 Passwords, HTTPS, session timeout | Must | TC-29, TC-30, TC-31 | Integration, System | Planned |
| NFR-07 No lost reports, daily backup | Must | TC-32, TC-33 | System | Planned (restart with 20 reports, backup log) |

## FR-08 detail: decision table row → test
| Decision table row | Test |
| --- | --- |
| Not hazard → nothing | `test_non_hazard_issue_is_never_escalated` |
| Hazard, not New → nothing | `test_assigned_hazard_issue_is_not_escalated` |
| New, under 30 → nothing | `test_no_escalation_just_before_30_minutes` |
| New, 30 to under 60, no records → level 1 | `test_hazard_issue_unassigned_for_30_minutes_escalates_to_level_1` |
| New, 30 to under 60, level 1 exists → nothing | `test_level_1_is_not_repeated_when_it_was_already_done` |
| New, 60 or more, level 1 exists → level 2 | `test_level_2_goes_to_the_facilities_manager_after_60_minutes` |
| New, 60 or more, no records → both levels | `test_both_levels_are_created_when_the_check_was_down_for_75_minutes` |
| Boundary just before 60 | `test_no_level_2_just_before_60_minutes` |
| Notification fails → no record, retry | `test_failed_notification_is_retried_at_the_next_check` |
| Notification succeeds → sent once | `test_successful_notification_is_sent_only_once` |

Summary: 13 Must requirements, 36 test case IDs; every Must requirement has at least one test. FR-08 passes with automated tests, FR-15 and the photo warning of NFR-04 pass on the prototype, NFR-02 is ready to run; the rest is planned for the implementation.
