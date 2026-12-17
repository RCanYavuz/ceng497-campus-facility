# Notes for the report (drafts to copy; the report is written in another chat)

Date: 17 Dec 2026. Check every number against the repository before copying.

## 1. TDD summary (Phase 2, section on TDD)
We applied test-driven development to FR-08 (escalation of unassigned hazard issues). Five red-green(-refactor) cycles produced 10 pytest tests; the real pytest output of every step is in `tdd/evidence/`. All 10 tests pass on Windows (`py -m pytest -v`) and on a second, independent run (Linux, Python 3.10, pytest 9.2) with the same test names and results. Cycles 1 to 4 cover the rule (30 and 60 minute thresholds, non-hazard and assigned issues, at most one record per level, both levels after a 75 minute outage); cycle 5 covers notification failure and retry at the next check.

## 2. Extra tests and the risk we found
After the five cycles we wrote 13 further tests (`tdd/extra_tests/`). They describe the current behaviour and were not written red-first, so they are not TDD evidence. All 13 pass. They also showed a defect: when both times carry the same time-zone object, Python subtracts wall-clock times, so a daylight-saving jump counted 95 minutes where 35 really passed, and a hazard issue could reach level 2 too early. We fixed it in a sixth TDD cycle: two new tests (`tdd/tests/test_time_zones.py`, spring forward and fall back) failed first (`evidence/c6_red.txt`), then `_minutes_since` was changed to compare aware times in UTC (`evidence/c6_green.txt`). The first five cycles and their evidence were not changed. Total: 12 TDD tests and 13 extra tests, 25 passed (`evidence/final_test_output_cycle6.txt`). The remaining risk is now naive times (no time zone) and a wrong server clock.

## 3. Test plan and traceability (Phase 2, test plan)
`test-plan/TEST-PLAN.md` and `test-plan/TRACEABILITY.md`: all 13 Must requirements (FR-01, 03, 04, 05, 06, 08, 09, 10, 15; NFR-02, 04, 05, 07) have at least one test case (35 test case IDs in total, on the four levels unit, integration, system, acceptance). Today FR-08 is covered by automated tests, FR-15 and part of NFR-04 by a check on the prototype, and NFR-02 by the usability test below. The others are planned for the implementation.

## 4. AI use statement (draft; edit so it is true)
- Claude (Anthropic) drafted the FR-08 tests and code; the team ran and reviewed them.
- Claude drafted the clickable prototype, the test sheet, the test plan, the traceability table, the 14 extra tests and these notes; the team reviewed them.
- Add any other tool only if it was really used (for example Gemini or NotebookLM as a second reader of course notes).
- A dated log of the work Claude did is in `ai-kullanim-kaydi.md`. The team is responsible for the final content.

## 5. Prototype test result (section 7) - fill in after the sessions
Purpose: can a first-time user report an issue without help in at most 3 minutes and 6 page loads (NFR-02)?
Method: 3 outside testers, 2 tasks from `prototype/test-sheet.md`, role recorded only, no names.

| Tester | Role | Task 1 done without help | Time | Screens | Where stuck | Change made |
| --- | --- | --- | --- | --- | --- | --- |
| T1 | | | | | | |
| T2 | | | | | | |
| T3 | | | | | | |

Result: NFR-02 is met if at least 2 of 3 testers finish task 1 without help within 3 minutes and 6 page loads. Note: the prototype is one page with 5 steps (the best path shows 5 screens, leaving one spare), so page loads are approximated by screens shown, going back included.

## 6. Invitation text for testers (Turkish, no personal data)
"Merhaba! Bir kampüs arıza bildirim formunun deneme sürümünü test etmem için 5 dakikanı ayırır mısın? Verilerin gerçek değil, hiçbir şey kaydedilmiyor. Sana iki küçük görev vereceğim; sen yaparken ben izleyeceğim ve yardım etmeyeceğim. Adın veya kişisel bilgin kaydedilmez, yalnızca rolün (öğrenci, akademisyen, idari vb.) not alınır. Telefondan veya bilgisayardan yapabiliriz."
