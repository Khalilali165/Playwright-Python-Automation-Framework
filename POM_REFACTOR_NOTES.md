# POM Pattern Refactor Notes

The active UI test modules have been standardized to the project's established Page Object Model pattern.

## Standard
- `tests/ui/test_*.py` contains test-case orchestration only: instantiate the relevant Page Object, call navigation/action methods, then call verification methods.
- `pages/*_page.py` owns page URLs, navigation, locators, interactions, and assertions.
- Existing test case IDs, expected product data, and known TC-022 xfail classification are preserved.

## Refactored modules
- Header: navigation to the Hand Tools page moved into `HeaderPage`.
- Categories: Other and Special Tools navigation moved into `CategoriesPage`.
- Product Details: product URLs and navigation moved into `ProductDetailsPage`.
- Product Comparison: product URL and navigation moved into `ProductComparisonPage`.
- Rentals: category/product navigation and TC-021 slider assertions moved into `RentalsPage`.

## Verification
- All Python source files passed Python syntax compilation.
- Live browser tests were not executed as part of this refactor.
- The uploaded `.env` file was intentionally excluded from the output archive to avoid redistributing potentially private environment values. Keep your local `.env`; `.env.example` remains included.
- `pages/practice_header_page.py` was retained as an unused legacy module because no active test imports `PracticeHeaderPage`. The active test suite uses `HeaderPage`.
