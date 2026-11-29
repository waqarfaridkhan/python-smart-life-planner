<p align="center">
  <img src="assets/smart-life-planner-banner.svg" alt="Smart Life Planner — Pakistan Trip Planner and Monthly Budget Manager" width="100%">
</p>

<h1 align="center">Smart Life Planner</h1>
<p align="center"><strong>Plan smarter trips. Manage money with clarity.</strong></p>
<p align="center">
  <img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white">
  <img alt="Pytest" src="https://img.shields.io/badge/Tests-Pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="ReportLab" src="https://img.shields.io/badge/PDF-ReportLab-087F78">
  <img alt="License" src="https://img.shields.io/badge/Status-Academic%20Project-E7BD72">
</p>

<p align="center">
  <a href="https://waqarfaridkhan.github.io/python-smart-life-planner/demo.html"><img src="assets/live-demo-button.svg" alt="Open live website" width="300"></a>
</p>

<p align="center"><a href="https://github.com/Waqarfaridkhan/python-smart-life-planner">Source repository</a> · <a href="#automated-testing">Test results</a> · <a href="#github-submission">Submission guide</a></p>

Smart Life Planner is a Python application with two integrated modules: a Pakistan Trip Planner and a Monthly Budget Manager. It estimates complete trip costs, evaluates affordability, calculates alternatives, tracks planned and actual expenses, persists records in JSON, and creates professional PDF reports after confirmation. An optional browser interface is included in `web/`; it uses browser `localStorage` and runs separately from the compulsory Python application.

## Contents

- [Project objectives](#project-objectives)
- [Features](#features)
- [Use case diagrams](#use-case-diagrams)
- [Application workflows](#application-workflows)
- [Trip calculation rules](#trip-calculation-rules-and-assumptions)
- [Architecture](#architecture-and-python-concepts)
- [Installation and execution](#installation-and-execution)
- [Automated testing](#automated-testing)
- [Test-case catalogue](#test-case-catalogue)
- [PDF reports](#pdf-reports)
- [Optional browser UI](#optional-browser-ui)
- [Project structure](#project-structure)
- [Developer configuration](#developer-configuration)
- [GitHub submission](#github-submission)

## Project objectives

The application addresses two everyday planning needs:

1. Help users estimate the full cost of domestic travel in Pakistan and understand whether a trip fits their available budget.
2. Help users plan monthly household or personal spending, record transactions, monitor overspending, and calculate savings.

All destination prices are illustrative PKR estimates, not live market quotations or guaranteed supplier prices.

## Features

### Pakistan Trip Planner

- Inputs for available budget, travellers, destination, departure city, days, nights, travel category, transport, accommodation and destination preference.
- Destination data for Murree, Nathiagali, Swat, Kalam, Hunza, Skardu, Naran, Lahore and Islamabad.
- Cost breakdown for transport, accommodation, food, activities, miscellaneous expenses and emergency allowance.
- Required-room calculation based on room capacity.
- Per-person cost, remaining budget or shortage, and feasibility classification.
- Alternatives based on budget increase, traveller count, duration, destination and preference adjustments.
- Draft modification, review, confirmation and cancellation.
- Day-wise itinerary generation.

### Monthly Budget Manager

- Home & Kitchen and Personal Finance budget types.
- Planned allocations and custom categories.
- Add, update and delete actual expenses.
- Category-wise and overall planned-versus-actual comparisons.
- Remaining balance, savings, savings percentage and overspending calculations.
- Save and load monthly budget records.

### Data, reporting and reliability

- JSON persistence for destinations, trips, budgets, report references and developer configuration.
- Input validation and safe handling of missing or malformed data.
- ReportLab PDF generation after confirmation.
- Unique report filenames, page numbers and developer details in PDF footers.
- Pytest unit tests with fixtures, parametrization and temporary directories.

## Use case diagrams

The following diagrams describe the implemented Python application. The user is the primary actor; the static demo provides a separate browser workflow.

### System overview

![System use case diagram](assets/use-case-overview.png)

### Pakistan Trip Planner

![Trip planner use case diagram](assets/use-case-trip.png)

### Monthly Budget Manager

![Monthly budget use case diagram](assets/use-case-budget.png)

The infographic diagrams are rendered as high-resolution PNG images for consistent GitHub display. Editable SVG originals are included in `assets/`.

## Application workflows

![Trip decision workflow](assets/trip-workflow.png)

![Monthly finance workflow](assets/budget-workflow.png)

### Trip workflow

1. Open **Pakistan Trip Planner** from the main menu.
2. Enter trip details and create a draft.
3. Review the cost breakdown and itinerary.
4. If the trip is over budget, inspect calculated alternatives and select an affordable candidate.
5. Modify, review, confirm or cancel the draft.
6. Confirm the final plan to save it and generate its PDF report.

### Monthly budget workflow

1. Open **Monthly Budget Manager**.
2. Create a month and choose Home & Kitchen or Personal Finance.
3. Set planned allocations or add custom categories.
4. Record, update or delete actual expenses.
5. Review totals, balances, savings and overspending.
6. Confirm the budget to save it and generate its PDF report.

## Trip calculation rules and assumptions

| Item | Calculation / assumption |
|---|---|
| Transportation | Destination transport estimate per traveller × traveller count; adjusted by selected transport preference. |
| Required rooms | Ceiling of travellers ÷ room capacity. |
| Accommodation | Cost per room per night × required rooms × nights. |
| Food | Cost per person per day × travellers × days. |
| Activities and miscellaneous | Destination estimates scaled by travellers and duration. |
| Emergency allowance | 10% of the trip subtotal. |
| Total trip cost | Sum of all cost components, including emergency allowance. |
| Cost per person | Total estimated cost ÷ travellers. |
| Balance | Available budget − total estimated cost. |

Days and nights are separate inputs. A zero-night trip has zero accommodation cost. The application supports up to 50 travellers and 30 days; nights must be between zero and days. The destination cost data are in `data/destinations.json`; the price multipliers are in `services/trip_calculator.py`. Travel category factors are 0.8, 1.0 and 1.5; transport factors are 1, 1.5 and 3; accommodation factors are 0.7, 1 and 2. Transport is halved when the departure city matches the destination. The itinerary is a planning template, not a verified timetable. Route availability and real-time prices are not checked.

Feasibility is classified as **Within Budget**, **Exactly Within Budget**, or **Over Budget**. An alternative is only presented as affordable after its complete recalculated cost is checked against the available budget. The optimizer evaluates supported single-strategy changes; it does not guarantee that every possible combination of changes will be found.

## Architecture and Python concepts

![Application architecture](assets/architecture.png)

The project separates data models, business services, validation, persistence, PDF generation and the command-line interface.

| Component | Responsibility |
|---|---|
| `Destination` | Destination metadata and estimated costs. |
| `Trip` | Validated trip input model. |
| `TripPlanner` | Draft lifecycle, evaluation, modification, confirmation and itinerary. |
| `TripCostCalculator` | Reusable trip-cost calculations. |
| `TripFeasibilityChecker` | Budget status classification. |
| `TripOptimizer` | Recalculates and ranks affordable alternatives. |
| `Expense` | Validated expense record. |
| `Budget` | Monthly budget, allocations and expense data. |
| `MonthlyBudgetManager` | Category and expense management, grouping and summaries. |
| `ReportGenerator` / `PDFReportGenerator` | Report summaries and ReportLab PDF output. |
| `DataManager` | JSON loading and saving. |
| `SmartLifePlanner` | Main application menu and user interaction. |

The implementation demonstrates variables and data types, conditions, loops, reusable functions, string handling, lists, dictionaries, sets, tuples, comprehensions, file operations, exception handling and object-oriented programming. Python `collections.Counter` aggregates actual expenses by category, `defaultdict` groups expense records, and `deque` stores a limited recent-activity history.

## Installation and execution

**Requirements:** Python 3.10 or later.

```bash
git clone https://github.com/Waqarfaridkhan/python-smart-life-planner.git
cd python-smart-life-planner
python -m pip install -r requirements.txt
python main.py
```

The application is menu-driven and continues until the user selects Exit. To run it locally without cloning, open the project folder in VS Code and execute the same installation and run commands in its terminal.

## Automated testing

![79 collected, 79 passed, 0 failed](assets/test-summary.png)

Testing uses **pytest** and exercises application logic rather than reproducing calculations inside the tests.

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

The latest extracted Premium Edition was verified locally on 29 November 2026: **79 passed, 0 failed**. Re-run the command in your own environment before submission; results can vary if code or dependencies have changed.

### Test-case catalogue

The following catalogue maps the implemented test modules to the behaviours they verify.

| Test module | Test cases / behaviours |
|---|---|
| `test_trip_planner.py` | Confirm and cancel trip drafts; reject invalid traveller counts, days, nights and budgets; reject unknown destinations. |
| `test_trip_calculator.py` | Verify transport, rooms, accommodation, food and total-cost calculations; verify zero-night accommodation is zero. |
| `test_feasibility_checker.py` | Verify exact-budget, PKR 1 below, PKR 1 above and over-budget classifications. |
| `test_trip_optimizer.py` | Verify affordable alternatives are generated and no-match results are returned when no candidate is affordable. |
| `test_budget_manager.py` | Verify expense recording, category totals, custom categories, duplicate IDs and invalid budget amounts. |
| `test_validators.py` | Verify invalid monetary values and developer email validation. |
| `test_case_insensitive.py` | Verify mixed-case destination, trip preference, transport, accommodation, budget type and category inputs. |
| `test_data_manager.py` | Verify JSON persistence and handling of empty, malformed and structurally invalid JSON content. |
| `test_validation_file_boundaries.py` | Verify missing/blank developer fields, invalid developer configuration, invalid traveller values, missing/corrupt configuration, report-directory creation, malformed saved trips, invalid saved-trip values and saved-trip round trips. |
| `test_pdf_generator.py` | Generate trip and monthly budget PDFs using temporary test data. |

#### Important test scenarios

- **Trip input boundaries:** empty, alphabetic, zero, negative and out-of-range values; invalid nights; unknown destinations.
- **Trip financial boundaries:** exact budget, PKR 1 below and above, zero nights, room capacity and no affordable optimization result.
- **Trip lifecycle:** modification, confirmation, cancellation and preservation of the previous draft when saved data is invalid.
- **Monthly budget:** valid and invalid budgets, category creation, custom categories, expense records and duplicate IDs.
- **Files and configuration:** missing, empty and malformed JSON; missing developer fields; invalid email; missing reports directory; corrupted trip records.
- **PDF generation:** trip and budget report generation from test fixtures and temporary directories.

Run a focused test group with:

```bash
python -m pytest -v tests/test_validation_file_boundaries.py
python -m pytest -v tests/test_trip_planner.py tests/test_trip_calculator.py tests/test_feasibility_checker.py tests/test_trip_optimizer.py
python -m pytest -v tests/test_budget_manager.py tests/test_pdf_generator.py
```

Tests use fixtures and `tmp_path` to isolate test data from normal user records. The test suite does not constitute exhaustive verification of every conceivable combination of all assignment edge cases; the catalogue describes the scenarios currently automated in the repository.


### Exact collected test cases

Counts are parametrized test instances, not a claim of exhaustive requirement coverage.

| Test module | Collected |
|---|---:|
| `tests/test_budget_manager.py` | 6 |
| `tests/test_case_insensitive.py` | 7 |
| `tests/test_data_manager.py` | 4 |
| `tests/test_feasibility_checker.py` | 4 |
| `tests/test_pdf_generator.py` | 2 |
| `tests/test_trip_calculator.py` | 2 |
| `tests/test_trip_optimizer.py` | 2 |
| `tests/test_trip_planner.py` | 8 |
| `tests/test_validation_file_boundaries.py` | 38 |
| `tests/test_validators.py` | 6 |
| **Total** | **79** |

<details>
<summary>Expand all 79 Pytest test IDs</summary>

```text
tests/test_budget_manager.py::test_expenses
tests/test_budget_manager.py::test_custom
tests/test_budget_manager.py::test_ids
tests/test_budget_manager.py::test_invalid_budget[0]
tests/test_budget_manager.py::test_invalid_budget[-1]
tests/test_budget_manager.py::test_invalid_budget[abc]
tests/test_case_insensitive.py::test_trip_case[murree-budget-bus-guesthouse-mountains]
tests/test_case_insensitive.py::test_trip_case[MURREE-BUDGET-BUS-GUESTHOUSE-MOUNTAINS]
tests/test_case_insensitive.py::test_trip_case[ Murree - BuDgEt - bUs - GuestHouse - Mountains ]
tests/test_case_insensitive.py::test_budget_type_case[home & kitchen]
tests/test_case_insensitive.py::test_budget_type_case[HOME & KITCHEN]
tests/test_case_insensitive.py::test_budget_type_case[ Home & Kitchen ]
tests/test_case_insensitive.py::test_category_case
tests/test_data_manager.py::test_storage
tests/test_data_manager.py::test_corruption[]
tests/test_data_manager.py::test_corruption[{broken]
tests/test_data_manager.py::test_corruption[{}]
tests/test_feasibility_checker.py::test_boundary[37949-Over Budget]
tests/test_feasibility_checker.py::test_boundary[37950-Exactly Within Budget]
tests/test_feasibility_checker.py::test_boundary[37951-Within Budget]
tests/test_feasibility_checker.py::test_boundary[34500-Over Budget]
tests/test_pdf_generator.py::test_trip_pdf
tests/test_pdf_generator.py::test_budget_pdf
tests/test_trip_calculator.py::test_costs
tests/test_trip_calculator.py::test_zero_nights
tests/test_trip_optimizer.py::test_alternatives
tests/test_trip_optimizer.py::test_no_match
tests/test_trip_planner.py::test_confirm_cancel
tests/test_trip_planner.py::test_invalid[kw0]
tests/test_trip_planner.py::test_invalid[kw1]
tests/test_trip_planner.py::test_invalid[kw2]
tests/test_trip_planner.py::test_invalid[kw3]
tests/test_trip_planner.py::test_invalid[kw4]
tests/test_trip_planner.py::test_invalid[kw5]
tests/test_trip_planner.py::test_destination
tests/test_validation_file_boundaries.py::test_invalid_developer_field[None-developer_name]
tests/test_validation_file_boundaries.py::test_invalid_developer_field[None-github_username]
tests/test_validation_file_boundaries.py::test_invalid_developer_field[None-email]
tests/test_validation_file_boundaries.py::test_invalid_developer_field[-developer_name]
tests/test_validation_file_boundaries.py::test_invalid_developer_field[-github_username]
tests/test_validation_file_boundaries.py::test_invalid_developer_field[-email]
tests/test_validation_file_boundaries.py::test_invalid_developer_field[   -developer_name]
tests/test_validation_file_boundaries.py::test_invalid_developer_field[   -github_username]
tests/test_validation_file_boundaries.py::test_invalid_developer_field[   -email]
tests/test_validation_file_boundaries.py::test_missing_developer_field[developer_name]
tests/test_validation_file_boundaries.py::test_missing_developer_field[github_username]
tests/test_validation_file_boundaries.py::test_missing_developer_field[email]
tests/test_validation_file_boundaries.py::test_valid_developer_configuration
tests/test_validation_file_boundaries.py::test_invalid_traveller_integer[]
tests/test_validation_file_boundaries.py::test_invalid_traveller_integer[abc]
tests/test_validation_file_boundaries.py::test_invalid_traveller_integer[-1]
tests/test_validation_file_boundaries.py::test_invalid_traveller_integer[0]
tests/test_validation_file_boundaries.py::test_invalid_traveller_integer[51]
tests/test_validation_file_boundaries.py::test_invalid_traveller_integer[1.5]
tests/test_validation_file_boundaries.py::test_missing_or_invalid_config_blocks_pdf[None]
tests/test_validation_file_boundaries.py::test_missing_or_invalid_config_blocks_pdf[]
tests/test_validation_file_boundaries.py::test_missing_or_invalid_config_blocks_pdf[{}]
tests/test_validation_file_boundaries.py::test_missing_or_invalid_config_blocks_pdf[{broken]
tests/test_validation_file_boundaries.py::test_missing_reports_directory_created
tests/test_validation_file_boundaries.py::test_corrupt_saved_trip_does_not_replace_draft[None]
tests/test_validation_file_boundaries.py::test_corrupt_saved_trip_does_not_replace_draft[record1]
tests/test_validation_file_boundaries.py::test_corrupt_saved_trip_does_not_replace_draft[record2]
tests/test_validation_file_boundaries.py::test_corrupt_saved_trip_does_not_replace_draft[record3]
tests/test_validation_file_boundaries.py::test_corrupt_saved_trip_does_not_replace_draft[record4]
tests/test_validation_file_boundaries.py::test_corrupt_saved_trip_does_not_replace_draft[bad]
tests/test_validation_file_boundaries.py::test_invalid_complete_saved_trip[changes0]
tests/test_validation_file_boundaries.py::test_invalid_complete_saved_trip[changes1]
tests/test_validation_file_boundaries.py::test_invalid_complete_saved_trip[changes2]
tests/test_validation_file_boundaries.py::test_invalid_complete_saved_trip[changes3]
tests/test_validation_file_boundaries.py::test_saved_trip_roundtrip
tests/test_validation_file_boundaries.py::test_corrupt_trip_file[]
tests/test_validation_file_boundaries.py::test_corrupt_trip_file[{broken]
tests/test_validation_file_boundaries.py::test_corrupt_trip_file[{}]
tests/test_validators.py::test_money[]
tests/test_validators.py::test_money[abc]
tests/test_validators.py::test_money[-1]
tests/test_validators.py::test_money[NaN]
tests/test_validators.py::test_money[Infinity]
tests/test_validators.py::test_email
```

</details>

[Actual test run and collection log](docs/pytest-results.txt).

## PDF reports

Final PDFs are generated only after the user confirms a trip plan or monthly budget. The reports include report IDs, dates, PKR financial tables, relevant trip or monthly-budget details, page numbering and developer information in the footer on every page. The PDF generator uses ReportLab and creates unique filenames to avoid overwriting earlier reports.

Sample report files and preview images are available in `examples/`:

- `examples/sample_trip.pdf` and `examples/sample_trip.png`
- `examples/sample_budget.pdf` and `examples/sample_budget.png`

### Sample report previews

| Trip report | Monthly budget report |
|---|---|
| ![Trip PDF preview](examples/sample_trip.png) | ![Monthly PDF preview](examples/sample_budget.png) |

## Optional browser UI

A browser interface is included in `web/`. It is an optional, standalone HTML/CSS/JavaScript interface that stores its browser-side data in `localStorage`; it is not a live API client for the Python application. The compulsory Python terminal application, JSON persistence, ReportLab reports and Pytest suite remain separate.

To start the optional interface:

```bash
cd web
python -m http.server 8000
```

Open <http://localhost:8000> in a browser. Browser data is stored locally in that browser profile. Export a backup before clearing browser data or changing devices. See `web/README.md` for interface-specific instructions.

## Project structure

```text
python-smart-life-planner/
├── assets/
│   └── SVG banner, button and diagrams
├── docs/
│   └── pytest-results.txt
├── demo.html
├── config/
│   └── developer.json
├── data/
│   ├── destinations.json
│   ├── trips.json
│   ├── budgets.json
│   └── reports.json
├── examples/
│   ├── sample_trip.pdf
│   ├── sample_trip.png
│   ├── sample_budget.pdf
│   └── sample_budget.png
├── models/
├── services/
├── utils/
├── pdf/
├── reports/
├── tests/
├── web/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Developer configuration

Update `config/developer.json` with the student's own details before generating reports. The current project configuration is:

```json
{
  "developer_name": "Waqar Farid",
  "github_username": "Waqarfaridkhan",
  "email": "waqarfaridkhan01@gmail.com"
}
```

Only include an email address that the developer is comfortable publishing. Never store passwords, API keys or private credentials in this file or in the public repository.

## GitHub submission

Create a **public** GitHub repository named `python-smart-life-planner`. Review `.gitignore` before pushing. Do not publish private financial records or unnecessary generated personal reports. Keep the sample destination data, source code, tests, configuration template, `requirements.txt`, README and SVG asset.

Suggested meaningful commit sequence:

```bash
git add models/ data/destinations.json
git commit -m "Add core data models and destination dataset"

git add services/ utils/
git commit -m "Implement trip planning and budget services"

git add pdf/ main.py requirements.txt config/
git commit -m "Add application menus and PDF reporting"

git add tests/
git commit -m "Add automated unit and boundary tests"

git add README.md assets/ docs/ web/ demo.html .gitignore examples/ reports/.gitkeep
git commit -m "Document project and add optional browser UI"
```

For a new empty repository, first run `git init` in the project root. After staging and committing, use:

```bash
git branch -M main
git remote add origin https://github.com/Waqarfaridkhan/python-smart-life-planner.git
git push -u origin main
```

For an existing repository, replace the README and add the new assets and docs, then commit those changes instead of initializing another repository. Do not fabricate earlier development history.

### Enable the live website

1. Ensure `demo.html` is in the repository root and `web/style.css` and `web/app.js` are present.
2. In GitHub Settings → Pages, choose Deploy from a branch, `main`, `/ (root)`, then Save.
3. After deployment succeeds, open [the live demo](https://waqarfaridkhan.github.io/python-smart-life-planner/demo.html). If the new repository has a different name, update the links in this README.
4. Submit the public repository URL on LMS; provide the demo link as supplementary evidence if allowed.

### Submission checklist

- [ ] Confirm both Python modules run locally.
- [ ] Re-run the tests and review any uncovered assignment cases.
- [ ] Verify both ReportLab PDFs and developer footers.
- [ ] Verify the browser demo and all README images render.
- [ ] Confirm the repository is public and contains no personal financial data.
- [ ] Push meaningful commits and submit the repository URL on LMS.

Then push the commits to the public repository and submit the repository URL through the LMS. Creating the remote repository, pushing commits and LMS submission must be completed by the student in their own GitHub/LMS account.

## Developer

**Waqar Farid**  
GitHub: [@Waqarfaridkhan](https://github.com/Waqarfaridkhan)  
Email: [waqarfaridkhan01@gmail.com](mailto:waqarfaridkhan01@gmail.com)

