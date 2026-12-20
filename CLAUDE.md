# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

A small Flask (3.1) app that lists courses and shows a detail page per course. It is a starter template: several pieces are deliberately incomplete or inconsistent (see "Known gaps" below).

## Commands

A virtualenv already exists at `venv/` (Python 3.11).

```bash
source venv/bin/activate
uv pip install -r requirements.txt          # or: pip install -r requirements.txt

python src/app.py                            # dev server on http://127.0.0.1:5000 (debug=True)

python -m unittest discover -s tests         # all tests
python -m unittest tests.test_app.AppTestCase.test_index   # single test
```

Tests use `unittest` (pytest is not installed). `tests/test_app.py` inserts `src/` into `sys.path` itself, so run tests from the repo root.

## Architecture

- **Flat imports from `src/`**: `src/app.py` does `from views import ...`, not a package import. Code must be run with `src/` on the path (running `python src/app.py` does this automatically; tests patch `sys.path`). There is no `__init__.py` or app factory.
- **Routing** is registered in `src/app.py` via `app.add_url_rule` (endpoints `index` and `course`, the latter at `/course/<course_id>`); the view functions live in `src/views.py` and are plain functions with no decorators. Add new routes the same way.
- **Data** lives in `src/models.py` as an in-memory `courses` list of `Course` objects (title, description, instructor, duration). There is no database. Course IDs in URLs are 1-based strings and are not currently mapped to this list.
- **Templates** (`src/templates/`): `layout.html` is the intended base template with a `content` block. `course.html` uses `{% extends 'layout.html' %}`, while `index.html` uses `{% include 'layout.html' %}` and hardcodes three course links.

## Known gaps in the template

- `GET /course/<id>` returns 500: `views.course` passes only `course_id`, but `course.html` expects a `course` object (including `course.topics`, which `Course` doesn't define). `test_course` fails for this reason; `test_index` passes.
- `models.courses` is never used by the views; `index.html` doesn't iterate over it.
- `course.html` and `index.html` wrap their content in full `<html>` documents in addition to using `layout.html`, producing nested document markup.
- The README mentions a `.env` file, but none exists and `python-dotenv` is not loaded anywhere.


## Add unit test 
- Whenever you add ny changes add units tests and run and make sure the ests passes 
  
### Verify Changes with Playwright (MANDATORY)

**After implementing any new feature, you MUST:**

1. Start the Flask application (if not already running - `python src/app.py`)
2. Use the Playwright MCP tool to connect to the application at `http://127.0.0.1:5000`
3. Navigate to and interact with the new feature to verify it works correctly
4. Take a screenshot of the working feature
5. Save the screenshot in the `test-output/` folder with a descriptive filename (e.g., `feature-name-verification-YYYY-MM-DD.png`)

This step ensures that all features are visually verified and provides documentation of the working state of the application.
