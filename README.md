# Playwright Python Automation Framework

A reusable UI Test Automation Framework built with **Python, Playwright and Pytest**, following the **Page Object Model (POM)** design pattern.

The framework is developed for practical UI automation testing of [Practice Software Testing](https://practicesoftwaretesting.com/). It provides reusable page objects, centralized configuration, browser fixtures, test evidence collection and reporting support.

## Features

- Python-based browser automation using Playwright.
- Pytest test execution and fixture management.
- Page Object Model (POM) architecture.
- Chromium browser automation.
- Reusable page classes, locators and browser actions.
- Centralized environment-based configuration.
- `.env` support for test configuration and credentials.
- Automatic screenshots on test failures.
- Browser video recording.
- Playwright trace capture for failed tests.
- HTML test reporting.
- Allure reporting integration.
- Automation logging.
- Organized UI test suites.
- GitHub Actions workflow configuration.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Playwright | Browser automation |
| Pytest | Test execution and management |
| pytest-playwright | Playwright and Pytest integration |
| Chromium | Browser testing |
| python-dotenv | Environment variable management |
| pytest-html | HTML test reports |
| Allure Pytest | Test reporting integration |
| pytest-xdist | Parallel test execution support |
| Git & GitHub | Version control |
| GitHub Actions | CI workflow configuration |

## Project Structure

```text
playwright-automation-practicesoftwaretesting/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── config/
│   ├── __init__.py
│   └── settings.py
│
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   ├── categories_page.py
│   ├── header_page.py
│   ├── practice_header_page.py
│   ├── product_comparison_page.py
│   ├── product_details_page.py
│   └── rentals_page.py
│
├── tests/
│   ├── __init__.py
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── test_categories.py
│   │   ├── test_header.py
│   │   ├── test_product_comparison.py
│   │   ├── test_product_details.py
│   │   └── test_rentals.py
│   │
│   └── unit/
│       └── __init__.py
│
├── utilities/
│   ├── __init__.py
│   └── logger.py
│
├── reports/
│   └── .gitkeep
│
├── test_data/
│   └── .gitkeep
│
├── .env.example
├── .gitignore
├── conftest.py
├── pytest.ini
├── requirements.txt
├── POM_REFACTOR_NOTES.md
└── README.md
```

Runtime directories such as screenshots, videos, traces, logs and Allure results are created or populated during test execution.

## Prerequisites

- Python 3.12 or later.
- pip.
- Git.
- VS Code (recommended).
- Chromium browser installed through Playwright.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Khalilali165/Playwright-Python-Automation-Framework.git
```

### 2. Navigate to the project

```bash
cd Playwright-Python-Automation-Framework
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Install Chromium

```bash
python -m playwright install chromium
```

### 7. Configure environment variables

Create a local `.env` file using `.env.example` as a reference.

Configure the required settings:

```env
BASE_URL=https://practicesoftwaretesting.com/
HEADLESS=true
DEFAULT_TIMEOUT=10000
NAVIGATION_TIMEOUT=30000
TEST_USERNAME=
TEST_PASSWORD=
```

Use authorized test credentials where required. Keep real credentials in the local `.env` file and never commit them to GitHub.

## Running Tests

### Run all UI tests

```bash
python -m pytest tests/ui/ -v --browser chromium
```

### Run a specific test module

```bash
python -m pytest tests/ui/test_header.py -v --browser chromium
```

### Run tests in headed mode

```bash
python -m pytest tests/ui/ -v --browser chromium --headed
```

### Generate an HTML report

```bash
python -m pytest tests/ui/ -v --browser chromium --html=reports/test-report.html --self-contained-html
```

### Generate HTML and Allure results

```bash
python -m pytest tests/ui/ -v --browser chromium --html=reports/test-report.html --self-contained-html --alluredir=allure-results
```

### Collect tests without executing them

```bash
python -m pytest tests/ui/ --collect-only -v
```

## Test Coverage

The current UI test suite covers the following areas:

| Module | Coverage |
|---|---|
| Header | Logo, home navigation, categories dropdown, contact, sign-in and language selection |
| Categories | Category navigation, product relevance and pagination |
| Product Comparison | Compare button availability |
| Product Details | Related product relevance |
| Rentals | Rental product listing, product details and duration-based price updates |

### Verified Test Collection

The latest collection check identified **22 test executions** across five UI test modules.

### Latest Recorded Execution

| Result | Count |
|---|---:|
| Passed | 17 |
| Failed | 5 |
| Total | 22 |
| Pass rate | 77.27% |

These results represent the latest recorded execution, not a fully passing regression suite. The five failures still require investigation.

## Test Evidence and Reporting

The framework supports collecting:

- HTML test reports.
- Failure screenshots.
- Browser video recordings.
- Playwright execution traces.
- Automation logs.
- Allure test results.

Review generated evidence before sharing it publicly. Screenshots, videos, traces and logs can contain credentials, session information or personal data.

## Framework Architecture

### Page Object Model

The framework separates page interactions from test scenarios.

- **Pages:** Maintain page-specific locators, interactions and reusable verification methods.
- **Tests:** Execute test scenarios and validate expected behavior.
- **Base Page:** Provides reusable Playwright actions and assertion helpers.
- **Configuration:** Centralizes environment variables and execution settings.
- **Fixtures:** Manage browser, context, page and test lifecycle.
- **Utilities:** Provide reusable logging functionality.

### Configuration Management

The `config/settings.py` module loads environment variables from `.env` and provides centralized settings for:

- Base URL.
- Headless browser execution.
- Default timeout.
- Navigation timeout.
- Test username.
- Test password.

### Failure Diagnostics

The framework uses Pytest fixtures and hooks to capture diagnostic evidence when tests fail, including screenshots and Playwright traces.

## Security Guidelines

- Never commit `.env` files.
- Never publish real passwords, API keys or access tokens.
- Keep `.env.example` limited to placeholder values.
- Use authorized testing environments and accounts.
- Review generated reports and evidence before publishing.
- Avoid committing unnecessary runtime artifacts, caches or sensitive files.

## Repository

**GitHub:** https://github.com/Khalilali165/Playwright-Python-Automation-Framework

## Author

**Khalil Ali**

QA & Automation Testing | Python | Playwright | Pytest | Software Quality Assurance

---

This project is maintained as a reusable UI automation framework for practical testing, regression testing, test diagnostics and continuous improvement.