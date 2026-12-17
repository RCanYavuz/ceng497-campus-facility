# Traceability table (Must requirements → tests)

Every Must requirement has at least one test. Details of each test are in `TEST-PLAN.md`.

| Req | Priority | Requirement (short) | Tests | Covered now |
| --- | --- | --- | --- | --- |
| FR-01 | Must | Create an issue with 4 fields | TC-01, TC-02 | Partly (prototype messages) |
| FR-03 | Must | Mark an issue as danger | TC-03 | No |
| FR-04 | Must | Reporter sees own status and history | TC-04, TC-05 | No |
| FR-05 | Must | Coordinator assigns issues | TC-06, TC-07 | No |
| FR-06 | Must | Technician sets status | TC-08, TC-09 | No |
| FR-08 | Must | Escalate unassigned hazard issue | TC-10 to TC-19 (10 pytest tests) | **Yes** (rule and retry; not e-mail, not time zones) |
| FR-09 | Must | Administrator report | TC-20, TC-21 | No |
| FR-10 | Must | Login and roles | TC-22 | No |
| FR-15 | Must | Emergency notice on the form | TC-23, TC-24 | **Yes** (prototype) |
| NFR-02 | Must | First-time user ≤ 3 min, ≤ 6 page loads | TC-25 | To run (3 testers) |
| NFR-04 | Must | Privacy of identity and photo | TC-26, TC-27, TC-28 | Partly (form warning on prototype) |
| NFR-05 | Must | Passwords, HTTPS, session timeout | TC-29, TC-30, TC-31 | No |
| NFR-07 | Must | No lost reports, daily backup | TC-32, TC-33 | No |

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

Summary: 13 Must requirements, 33 test cases, 13 of 13 requirements have at least one test; 1 requirement (FR-08) is covered by automated tests, 1 (FR-15) by prototype check, 1 (NFR-02) is ready to run.
