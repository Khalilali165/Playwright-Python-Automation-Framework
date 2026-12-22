# Playwright Python Automation Framework
## Complete Project Documentation

**Project:** Playwright Python Automation Framework
**Target Application:** Practice Software Testing
**Language:** Python
**Automation Tool:** Playwright
**Test Framework:** Pytest
**Design Pattern:** Page Object Model (POM)
**Browser:** Chromium
**Author:** Khalil Ali

---

## 1. Project Overview

The Playwright Python Automation Framework is a reusable UI test automation framework developed using Python, Playwright and Pytest.

The framework follows the Page Object Model (POM) design pattern to separate page interactions, locators and reusable browser operations from test scenarios.

It is designed to support maintainable UI automation, regression testing, test execution, failure diagnostics and reporting.

The framework currently contains automated test coverage for the Practice Software Testing website.

## 2. Project Objectives

The main objectives are:

- Automate important website UI functionalities.
- Develop reusable browser automation components.
- Implement the Page Object Model architecture.
- Centralize browser and test configuration.
- Reduce duplication in automation scripts.
- Capture screenshots and traces for failed tests.
- Generate structured HTML and Allure test reports.
- Organize test cases into separate functional modules.
- Establish a foundation for CI/CD integration.
- Improve test maintainability and debugging efficiency.

## 3. Technology Stack

| Technology | Implementation |
|---|---|
| Python | 3.14.5 in the local environment |
| Pytest | 8.3.5 |
| Playwright | 1.51.0 |
| pytest-playwright | 0.7.1 |
| python-dotenv | 1.0.1 |
| pytest-html | 4.1.1 |
| allure-pytest | 2.13.5 |
| pytest-xdist | 3.6.1 |
| Chromium | Playwright-managed browser |
| Git | Version control |
| GitHub | Repository hosting |
| GitHub Actions | CI workflow configuration |

Exact dependency versions are maintained in `requirements.txt`.

## 4. Framework Architecture

The framework uses a modular architecture.

### 4.1 Architecture Components

**Configuration Layer**

Responsible for loading environment variables and centralized execution settings.

File: `config/settings.py`

**Test Layer**

Contains test scenarios and validation logic organized by application functionality.

Directory: `tests/ui/`

**Page Object Layer**

Contains reusable page-specific locators, interactions and verification methods.

Directory: `pages/`

**Fixture and Lifecycle Layer**

Manages browser configuration, browser contexts, page initialization, tracing and failure evidence.

File: `conftest.py`

**Utility Layer**

Contains reusable supporting functionality such as logging.

Directory: `utilities/`

**Reporting Layer**

Supports HTML reporting, Allure results and failure-related diagnostic artifacts.

## 5. Project Directory Structure

```text
playwright-automation-practicesoftwaretesting/
â”‚
â”œâ”€â”€ .github/
â”‚   â””â”€â”€ workflows/
â”‚       â””â”€â”€ tests.yml
â”‚
â”œâ”€â”€ config/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â””â”€â”€ settings.py
â”‚
â”œâ”€â”€ pages/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â”œâ”€â”€ base_page.py
â”‚   â”œâ”€â”€ categories_page.py
â”‚   â”œâ”€â”€ header_page.py
â”‚   â”œâ”€â”€ practice_header_page.py
â”‚   â”œâ”€â”€ product_comparison_page.py
â”‚   â”œâ”€â”€ product_details_page.py
â”‚   â””â”€â”€ rentals_page.py
â”‚
â”œâ”€â”€ tests/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â”œâ”€â”€ ui/
â”‚   â”‚   â”œâ”€â”€ __init__.py
â”‚   â”‚   â”œâ”€â”€ test_categories.py
â”‚   â”‚   â”œâ”€â”€ test_header.py
â”‚   â”‚   â”œâ”€â”€ test_product_comparison.py
â”‚   â”‚   â”œâ”€â”€ test_product_details.py
â”‚   â”‚   â””â”€â”€ test_rentals.py
â”‚   â”‚
â”‚   â””â”€â”€ unit/
â”‚       â””â”€â”€ __init__.py
â”‚
â”œâ”€â”€ utilities/
â”‚   â”œâ”€â”€ __init__.py
â”‚   â””â”€â”€ logger.py
â”‚
â”œâ”€â”€ docs/
â”‚   â””â”€â”€ PROJECT_DOCUMENTATION.md
â”‚
â”œâ”€â”€ reports/
â”‚   â””â”€â”€ .gitkeep
â”‚
â”œâ”€â”€ test_data/
â”‚   â””â”€â”€ .gitkeep
â”‚
â”œâ”€â”€ .env.example
â”œâ”€â”€ .gitignore
â”œâ”€â”€ conftest.py
â”œâ”€â”€ pytest.ini
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ POM_REFACTOR_NOTES.md
â””â”€â”€ README.md
```

Runtime directories may also be created for screenshots, videos, traces, logs and Allure results.

## 6. Framework Components

### 6.1 Configuration â€“ settings.py

The settings module loads configuration from the local `.env` file using `python-dotenv`.

Available configuration variables:

| Variable | Purpose | Default |
|---|---|---|
| BASE_URL | Application base URL | https://example.com/ |
| HEADLESS | Browser headless mode | true |
| DEFAULT_TIMEOUT | Default action timeout | 10000 ms |
| NAVIGATION_TIMEOUT | Navigation timeout | 30000 ms |
| TEST_USERNAME | Test account username | Empty |
| TEST_PASSWORD | Test account password | Empty |

The actual test environment should be configured through `.env`.

### 6.2 Base Page â€“ base_page.py

The BasePage class provides reusable Playwright operations.

Its responsibilities include:

- Finding page elements.
- Clicking elements.
- Filling input fields.
- Pressing keyboard keys.
- Reading element text.
- Checking element visibility.
- Validating URLs and page titles.
- Checking enabled and disabled states.
- Validating input values and attributes.
- Capturing screenshots.

The BasePage reduces repeated browser interaction code across page objects.

### 6.3 Page Objects

The framework includes the following page modules:

| Page Object | Responsibility |
|---|---|
| HeaderPage | Header, logo, navigation and language controls |
| CategoriesPage | Product categories, category navigation and pagination |
| ProductComparisonPage | Product comparison-related controls and diagnostics |
| ProductDetailsPage | Product detail and related-product verification |
| RentalsPage | Rental listings, rental details and duration-based pricing |
| PracticeHeaderPage | Retained legacy header page module |

The active test modules use their corresponding page objects to perform browser interactions and validation.

### 6.4 Pytest Fixtures â€“ conftest.py

The central `conftest.py` file manages test setup and teardown.

Key responsibilities:

- Creating required artifact directories.
- Configuring automation logging.
- Setting browser launch arguments.
- Providing the base URL fixture.
- Creating browser contexts.
- Configuring viewport dimensions.
- Enabling video recording.
- Starting Playwright tracing.
- Configuring default and navigation timeouts.
- Capturing screenshots when test execution fails.
- Saving traces for failed test calls.
- Attaching available diagnostic evidence to Allure.

The browser context uses a viewport of 1440 Ã— 900.

### 6.5 Logging â€“ logger.py

The utility logger provides reusable application-level logging functionality.

It supports:

- Logger creation.
- INFO-level logging.
- UTF-8 log file output.
- Automation log storage.

Log output is configured under the `logs` directory.

## 7. Pytest Configuration

The `pytest.ini` file defines the test discovery and execution configuration.

Current settings include:

- Test directory: `tests`
- Test filename pattern: `test_*.py`
- Test class pattern: `Test*`
- Test function pattern: `test_*`
- Strict marker validation.
- Failure-retained browser video recording.

Configured markers:

| Marker | Purpose |
|---|---|
| ui | UI automation tests |
| smoke | Critical smoke tests |
| regression | Regression tests |
| slow | Longer-running tests |

## 8. Automated Test Coverage

The current framework contains five active UI test modules.

### 8.1 Header Module

File: `tests/ui/test_header.py`

Coverage includes:

- TC001 â€“ TOOLSHOP logo visibility.
- TC002 â€“ Logo navigation to home.
- TC003 â€“ Home link navigation.
- TC004 â€“ Categories dropdown options.
- TC006 â€“ Contact page navigation.
- TC007 â€“ Sign-in page navigation.
- TC008 â€“ Default English language.
- TC009 â€“ Language dropdown options.
- TC010 â€“ Website language switching.

### 8.2 Categories Module

File: `tests/ui/test_categories.py`

Coverage includes:

- TC005 â€“ Hand Tools category navigation.
- TC011 â€“ Hand Tools relevant products.
- TC012 â€“ Hand Tools pagination (page 2 and page 3).
- TC013 â€“ Power Tools relevant products.
- TC014 â€“ Other category relevant products.
- TC015 â€“ Other category pagination.
- TC016 â€“ Special Tools category products.

### 8.3 Product Comparison Module

File: `tests/ui/test_product_comparison.py`

Coverage includes:

- TC022 â€“ Compare button visibility and enabled-state verification.

**Coverage limitation:** The current test verifies the availability of the compare button. It does not establish that the complete product comparison workflow works correctly.

### 8.4 Product Details Module

File: `tests/ui/test_product_details.py`

Coverage includes:

- TC025 â€“ Crane related-product relevance verification.
- Validation that unrelated Cordless Drill products are not displayed in the tested related-products area.

### 8.5 Rentals Module

File: `tests/ui/test_rentals.py`

Coverage includes:

- TC017 â€“ Rental category product listing.
- TC018 â€“ Excavator rental product details.
- TC021 â€“ Duration slider and rental price update.

### 8.6 Test Collection Summary

The latest Pytest collection command identified:

| Module | Collected executions |
|---|---:|
| Header | 9 |
| Categories | 8 |
| Product Comparison | 1 |
| Product Details | 1 |
| Rentals | 3 |
| **Total** | **22** |

TC012 is parametrized for two page numbers, so its two executions are counted separately.

## 9. Test Execution

### 9.1 Run All UI Tests

```bash
python -m pytest tests/ui/ -v --browser chromium
```

### 9.2 Run a Specific Module

```bash
python -m pytest tests/ui/test_header.py -v --browser chromium
```

### 9.3 Run in Headed Mode

```bash
python -m pytest tests/ui/ -v --browser chromium --headed
```

### 9.4 Collect Tests Without Execution

```bash
python -m pytest tests/ui/ --collect-only -v
```

### 9.5 Generate HTML Report

```bash
python -m pytest tests/ui/ -v --browser chromium --html=reports/test-report.html --self-contained-html
```

### 9.6 Generate HTML and Allure Results

```bash
python -m pytest tests/ui/ -v --browser chromium --html=reports/test-report.html --self-contained-html --alluredir=allure-results
```

## 10. Test Reporting and Evidence

The framework supports multiple forms of test evidence.

| Artifact | Purpose |
|---|---|
| HTML Report | Human-readable test execution summary |
| Screenshot | Visual evidence of test failure |
| Video | Browser execution recording |
| Trace | Detailed Playwright execution diagnostics |
| Automation Log | Execution and debugging information |
| Allure Results | Structured reporting data |

Evidence should be reviewed before sharing or committing to a public repository.

## 11. Latest Recorded Execution Results

The latest recorded full UI test execution produced:

| Result | Count |
|---|---:|
| Passed | 17 |
| Failed | 5 |
| Total | 22 |
| Pass Rate | 77.27% |

The test collection verification separately confirmed that all 22 test executions were discoverable.

**Important:** The five failed tests have not yet been investigated or classified. This result should not be interpreted as a fully passing regression suite.

## 12. Environment Configuration

The framework uses `.env` for local environment-specific settings.

Example:

```env
BASE_URL=https://practicesoftwaretesting.com/
HEADLESS=true
DEFAULT_TIMEOUT=10000
NAVIGATION_TIMEOUT=30000
TEST_USERNAME=
TEST_PASSWORD=
```

The `.env.example` file should contain placeholders only.

Never commit real credentials or sensitive environment configuration.

## 13. CI/CD Integration

The repository includes a GitHub Actions workflow:

`.github/workflows/tests.yml`

The workflow is configured to run on:

- Push events.
- Pull requests.
- Manual workflow dispatch.

The configured workflow includes:

1. Repository checkout.
2. Python setup.
3. Dependency installation.
4. Playwright Chromium installation.
5. Report directory creation.
6. UI test execution.
7. Test report and evidence artifact upload.

**CI configuration:** GitHub Actions is configured to run the UI test suite against Practice Software Testing (https://practicesoftwaretesting.com/). CI execution results should be verified through the GitHub Actions tab.

## 14. Security Best Practices

Security is important for automation repositories.

The following practices should be maintained:

- Exclude `.env` from Git tracking.
- Never publish real credentials or tokens.
- Keep `.env.example` free of secrets.
- Use authorized test accounts.
- Avoid storing unnecessary browser data.
- Review HTML reports before publication.
- Check screenshots, videos and traces for sensitive information.
- Avoid exposing session cookies and authentication tokens.
- Review Git history if sensitive information was previously committed.

## 15. Known Limitations

The current framework has the following known limitations or areas requiring further verification:

1. Five test failures remain unresolved.
2. Product comparison workflow is not fully validated.
3. The CI workflow currently has a target URL mismatch.
4. TC019 and TC020 do not currently appear as active collected test executions.
5. `practice_header_page.py` is retained as a legacy module.
6. The current test suite does not establish complete application-wide functional coverage.
7. Local Python and CI Python versions differ.

These limitations should be addressed through future development and testing.

## 16. Future Improvements

Potential improvements include:

- Investigating and resolving existing failed tests.
- Expanding functional test coverage.
- Implementing complete product comparison validation.
- Reviewing and correcting CI environment configuration.
- Adding more negative and boundary-value test scenarios.
- Improving test data management.
- Adding better test tagging and selective execution.
- Reviewing locator stability and synchronization.
- Improving parallel execution.
- Integrating reliable CI reporting.
- Adding cross-browser testing where required.
- Improving diagnostic evidence management.

## 17. Conclusion

The Playwright Python Automation Framework provides a modular foundation for UI automation testing using Python, Playwright and Pytest.

Its Page Object Model structure, reusable fixtures, centralized configuration and reporting support make it suitable for continued development and regression automation.

The framework is intended to evolve through improved test coverage, failure analysis, stronger CI integration and continuous maintenance.

---

**Project Author:** Khalil Ali
**GitHub Repository:** https://github.com/Khalilali165/Playwright-Python-Automation-Framework
**Focus:** QA Automation | Python | Playwright | Pytest | Software Quality AssuranceGet-Content .github/workflows/tests.yml
