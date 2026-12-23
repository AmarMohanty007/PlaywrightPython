# PythonProject1 — Project Documentation

## 1. Project overview

PythonProject1 is a Python learning and test-automation workspace. It combines standalone teaching examples, practice assignments, pytest lessons, Playwright browser-automation exercises, REST API tests, test data, and generated reports/artifacts. It is not a single production application: the root `main.py` is a small standalone greeting demo, and the examples are intended to be explored and run individually.

The repository progresses broadly from Python fundamentals to intermediate language features, pytest, browser automation, data-driven testing, reporting, and a page-object-model example. Some exercises are tutorial scripts or commented notes rather than automated tests, so running every file or the entire pytest suite should not be assumed to represent one coherent acceptance-test suite.

## 2. Technology and dependencies

The project uses:

- **Python** for lessons, utilities, and tests. A specific minimum Python version is not declared in the repository.
- **pytest** for test discovery, fixtures, markers, and execution.
- **Playwright for Python** and `pytest-playwright` for browser automation and Playwright's API request context.
- **pytest-asyncio** for async test examples.
- **pytest-html** and **Allure** (`allure-pytest`) for reporting.
- **requests** for HTTP examples where used.
- **jsonschema** for response-schema validation.
- **Faker** for generated test data.
- **openpyxl** for Excel-based test data.

Dependencies are listed without pinned versions in `requirements.txt`; that file currently includes both direct libraries and support/transitive packages. This means a fresh install can resolve to versions different from those used to create existing reports.

## 3. Getting started (Windows PowerShell)

From the project root, create and activate a virtual environment, install dependencies, and install the Chromium browser binary used by the lessons:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m playwright install chromium
```

If PowerShell blocks activation, either adjust the current user's execution policy as appropriate for the machine, or invoke the environment's Python directly, for example `.\.venv\Scripts\python.exe -m pytest`.

The root demo can be run independently:

```powershell
python main.py
```

Most tests should be run from the repository root so that the root `pytest.ini` is discovered and project-relative test-data paths resolve as expected. Examples:

```powershell
pytest Day17
pytest Day18
pytest Day35_Playwright
pytest APITesting
```

The root pytest configuration requests **headed Chromium** and retains browser video and tracing on failure. A desktop/GUI session is therefore normally needed. To run a specific test in a browser lesson, pass its file path, such as `pytest Day19_Playwright/test_playwright.py`.

For a headless run, override the configured pytest addopts for that invocation, for example:

```powershell
pytest Day35_Playwright -o addopts="--browser=chromium --tracing=retain-on-failure --video=retain-on-failure"
```

This replaces the configured `addopts` value for that run; add any desired report options explicitly. Browser tests may also require network access and can be affected by changes to the public websites they exercise.

## 4. Pytest configuration and outputs

### Root `pytest.ini`

The root configuration:

- Adds `--headed` and selects `--browser=chromium`.
- Retains Playwright video and tracing on failure.
- Writes a self-contained HTML report to `report.html` and tees captured output to the terminal.
- Writes Allure result files to `reports/allure-results`.
- Uses pytest's `importlib` import mode.
- Registers the `asyncio`, `sanity`, and `regression` markers.
- Sets pytest-asyncio's default fixture loop scope to function.

The screenshot option appears commented out in the config. A local `Day18/pytest.ini` also exists with marker configuration for that lesson; when running pytest from a nested directory, pytest's config discovery may choose a different configuration, so prefer running from the root unless intentionally studying the local configuration.

Marker examples are documented in the Day 18 lessons; for example, use `pytest Day18 -m sanity` or `pytest Day18 -m regression` to select tests carrying those markers. The parallel-execution lesson demonstrates xdist-style usage, but `pytest-xdist` is not in the root requirements; install it separately if that lesson is being run with parallel workers.

### Generated and checked-in outputs

- `report.html` and lesson-specific reports are HTML test reports.
- `reports/allure-results/` contains Allure result data. It is not itself a rendered Allure report.
- `screenshots/` contains screenshots, including a sample Day 34 screenshot.
- `trace.zip` and lesson-local test result folders contain Playwright trace/test artifacts.
- `.pytest_cache/`, `__pycache__/`, and `.venv/` are runtime/environment state rather than lesson source.

Artifacts can become stale as tests and dependencies change. Regenerate them by rerunning the relevant tests rather than treating them as authoritative current results.

## 5. Repository map

### Root files

- `main.py` — minimal standalone greeting example; it is not a test runner or application entry point.
- `requirements.txt` — Python dependency list (currently unpinned).
- `pytest.ini` — root pytest, browser, reporting, and marker defaults.
- `PROJECT_DOCUMENTATION.md` — this project guide.
- `COMMENTS_SUMMARY.md` — a progress note about commented/documented files. It is not a full project inventory and may not reflect the current lesson range.
- `report.html`, `trace.zip` — generated or captured test artifacts.

### Python fundamentals and assignments

- `100_Days_Python_Coding/` — contains a Day 1 exercise.
- `Day1_Python_Series/` — introductory variables/demo material and an assignment.
- `Day2/` — data types, operators, string concatenation, input, and age calculation.
- `Day3/` — conditional statements and formatted output.
- `Day4/` — loops, `range`, `break`/`continue`, match statements, and solutions.
- `Day5/` — strings and string methods.
- `Day6/` — more string methods, string solutions, and mutability versus immutability.
- `Day7/` — list examples.
- `Day8/` — tuple and set examples plus assignments.
- `Day9/` — dictionary examples and assignments.
- `Python_Assignments/` — introductory assignment scripts for Hello World, variables, data types, input/output, operators, and OOP.
- `Python_Assigments/` — a separate folder with that spelling; currently contains a string-reversal exercise. Check both spellings when locating assignments.

### Intermediate Python lessons

- `Day10/` — functions, function arguments, and variable scope.
- `Day11/` — object-oriented programming examples.
- `Day12/` — inheritance and polymorphism.
- `Day13/` — modules, packages, operations, and a client example.
- `Day14/` — abstraction and encapsulation.
- `Day15/` — file handling and file operations, with a client example.
- `Day16/` — exception handling.

Many files in these folders are lessons intended for direct reading or execution. They do not necessarily define pytest tests.

### pytest lessons

- `Day17/` — introductory pytest tests and fixture examples, including fixtures that return values, have scopes, and yield/teardown.
- `Day18/` — grouping/markers, ordering, skipping, and parallel-execution concepts, with a local pytest config.

### Playwright lessons

The numbered `Day19_Playwright/` through `Day35_Playwright/` folders are progressive browser automation examples. In broad terms, they cover:

- **Day 19:** browser and page basics, synchronous and asynchronous examples, and a sample application flow.
- **Days 20–21:** CSS and XPath locators, including dynamic XPath techniques.
- **Day 22:** input boxes, checkboxes, radio buttons, and related controls.
- **Days 23–24:** single- and multi-select dropdowns, sorting, autosuggest, Bootstrap dropdowns, and Playwright methods.
- **Days 25–26:** static, dynamic, and paginated tables.
- **Day 27:** date-picker interactions.
- **Day 28:** dialogs and frames/iframes.
- **Day 29:** mouse actions and drag-and-drop.
- **Day 30:** uploads, downloads, and keyboard events.
- **Day 31:** browser contexts, authentication popups, tabs, and popups.
- **Day 32:** flaky-test examples, screenshots, tracing, and video recording.
- **Day 33:** data-driven tests and JSON/CSV/Excel data readers (`data_reader_util.py`).
- **Day 34:** pytest hooks/reporting and screenshot attachment on failure (`conftest.py`). One sample title assertion is intentionally incorrect as a teaching example, so that test may fail by design.
- **Day 35:** a page-object-model cart flow split across `loginpage.py`, `homepage.py`, and `cartpage.py`, with `test_add_product_to_cart.py` coordinating the flow.

These summaries describe the topics indicated by the lesson contents and filenames; individual exercises may use particular public demo sites and may need adaptation if those sites change.

### API testing and exploratory browser scripts

- `APITesting/` — request/response tests and examples for a booking API, including create/update/delete CRUD flow, cookie/header checks, JSON-schema validation, JSON/Faker-generated requests, and several browser/site checks. The API examples use external services and thus require network connectivity.
- `aitesting/` — Playwright scripts for inspecting a page and searching for a product, plus a screenshot artifact. The folder name does not imply an AI SDK or service integration; the inspected scripts are browser automation.

### Test data

- `testdata/data.json`, `testdata/data.csv`, `testdata/data.xlsx` — sample data used by data-driven examples.
- `testdata/*_request_body.json` — JSON request payloads for POST, PUT, PATCH, and token/authentication examples.

Several tests use paths relative to the current working directory. Running from the project root is therefore recommended. Avoid putting real credentials or private data into these sample files.

## 6. Important implementation characteristics and cautions

1. **Mixed project content:** the repository contains learning scripts, tests, sample data, and generated output. `pytest` over the whole tree can collect examples that are incomplete, intentionally failing, order-dependent, network-dependent, or not intended to run together. Start with a specific lesson or test file.
2. **External dependencies:** API and browser tests may contact public endpoints/sites. Remote downtime, rate limits, content changes, geolocation, and connectivity can cause failures unrelated to Python code.
3. **Browser setup:** install the Playwright browser binary after installing Python dependencies. The root configuration is headed; CI/headless environments need an explicit override and may need other adjustments.
4. **Shared API-test state:** the booking CRUD end-to-end example stores booking ID/token in module-level state shared between test functions. Its tests are order/state dependent; running a later mutation test alone may not have the setup state it expects.
5. **Parallel test support:** the parallel lesson relies on pytest-xdist-style execution, which is not declared in `requirements.txt`.
6. **Data paths:** keep the working directory at the repository root when using lesson data files unless the example's paths have been adjusted.
7. **Names and spelling:** preserve existing capitalization and the `Python_Assigments` spelling when navigating; Windows file systems are usually case-insensitive, but conventions may matter on other platforms.
8. **No production deployment contract:** no application server, package/build metadata, or release/deployment workflow is established by the inspected project files. Treat this repository as a learning/test workspace.

## 7. Suggested ways to use the workspace

- Work through Python basics in sequence from `Day1_Python_Series/` and `Day2/`–`Day9/`.
- Read and run intermediate examples from `Day10/`–`Day16/`.
- Explore pytest fixtures and markers in `Day17/` and `Day18/`.
- Run one Playwright lesson at a time, starting with a browser/locator example and progressing toward data-driven testing and the Day 35 page-object example.
- Run individual API examples from `APITesting/` only when the relevant external endpoint is available.
- Use `testdata/` for the corresponding data-driven lessons; do not treat the example data as production credentials or customer data.
- Review reports and traces only as output from the matching test run, noting their timestamps and the possibility that checked-in artifacts are stale.

## 8. Scope and maintenance note

This document describes the project structure and behavior as represented by the files currently in the workspace. It does not claim that every test passes, that external websites are stable, or that generated reports are current. Update this guide when lesson folders, dependencies, pytest defaults, test data conventions, or reporting workflows change.
