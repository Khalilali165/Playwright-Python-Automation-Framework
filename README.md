# Practice Software Testing — Playwright UI Automation

Python + Playwright + Pytest framework for the Practice Software Testing Toolshop demo. Tests and Page Objects are organized by the application module.

## Project structure

```text
config/
  settings.py
pages/
  base_page.py
  header_page.py
  categories_page.py
  rentals_page.py
  product_details_page.py
  product_comparison_page.py
tests/ui/
  test_header.py
  test_categories.py
  test_rentals.py
  test_product_details.py
  test_product_comparison.py
conftest.py
pytest.ini
requirements.txt
.env.example
```

## Setup (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
Copy-Item .env.example .env
```

Edit `.env` only when configuration is needed. Do not commit or share `.env`; it is excluded by `.gitignore`. The `.env.example` contains non-secret defaults only.

## Run tests

```powershell
pytest tests/ui/test_header.py -v -s
pytest tests/ui/test_categories.py -v -s
pytest tests/ui/test_rentals.py -v -s
pytest tests/ui/test_product_details.py -v -s
pytest tests/ui/test_product_comparison.py -v -s
pytest tests/ui -v -s
```

Run an individual case by ID, for example:

```powershell
pytest tests/ui/test_product_details.py -k TC023 -v -s
```

## Test-case module mapping

| Test cases | Module | Test file |
|---|---|---|
| TC-001–TC-010 | Header / Navigation | `tests/ui/test_header.py` |
| TC-011–TC-016 | Categories | `tests/ui/test_categories.py` |
| TC-017–TC-018, TC-021 | Rentals | `tests/ui/test_rentals.py` |
| TC-019–TC-020, TC-023–TC-025 | Product Details | `tests/ui/test_product_details.py` |
| TC-022 | Product Comparison | `tests/ui/test_product_comparison.py` |

## Reports and evidence

The shared pytest fixtures save failure screenshots and traces in `screenshots/` and `traces/`, and videos in `videos/` when configured. Generated evidence is intentionally not bundled in this source ZIP; create fresh evidence by running the tests.

HTML report example:

```powershell
pytest tests/ui -v --html=reports/test-report.html --self-contained-html
```

Allure results:

```powershell
pytest tests/ui -v --alluredir=allure-results
allure serve allure-results
```

## QA notes

- A pytest `FAILED` result may mean the application defect was detected; it does not automatically mean the automation code is defective.
- TC-023 and TC-024 currently contain assertions that flag the observed unrelated Cordless Drill items.
- TC-025 asserts that related product cards exist; the recorded UI screenshot showed an empty Related products section.
- TC-016 and TC-022 preserve the existing test intent. TC-022 remains a strict expected failure (`xfail`) as originally configured.
- Re-run tests against the live demo before treating any historical result as current. Application data and behavior can change.
