---
description: Implement a UI user story end to end (UX design → code → UI testing)
argument-hint: <user story, e.g. "As a student, I want to search courses by title so that...">
---

# Implement UI user story

User story:

$ARGUMENTS

If the user story above is empty, ask the user for it and stop.

Follow these steps in order. Do not skip a step.

## Step 1: UX design

Invoke the `ux-designer` subagent with the full user story above. Ask it for a UI layout, component list, interaction flow and implementation checklist that fit this Flask app's existing templates and views.

Wait for its result. It must end with "Ready for coding". Show the user a short summary of the design before moving on.

## Step 2: Implementation

Implement the design yourself, following the `ux-designer` checklist item by item and the conventions in CLAUDE.md:

- Register routes in `src/app.py` with `app.add_url_rule`; put view functions in `src/views.py`.
- Keep data in `src/models.py`.
- Templates go in `src/templates/` and should extend `layout.html`.
- Add or update unit tests in `tests/test_app.py` for the new behaviour.
- Run `python -m unittest discover -s tests` from the repo root and fix failures until all tests pass.

## Step 3: UI testing

Invoke the `ui-testing` subagent. Tell it which feature to verify, the URL(s) and the user interactions to check (from the design's interaction flow), and a feature name for the screenshot file.

- If it ends with "UI Testing Passed", go to Step 4.
- If it ends with "UI Testing Failed", fix the items in its checklist, rerun the unit tests, and invoke `ui-testing` again. Stop after 3 failed rounds and report what still fails.

## Step 4: Final report

Give the user:

- The user story implemented
- Files changed
- Unit test results
- UI testing result and screenshot path(s) in `test-output/`
- Any open issues
