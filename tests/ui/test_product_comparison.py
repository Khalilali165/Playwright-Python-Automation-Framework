from pages.product_comparison_page import ProductComparisonPage


def test_TC022_compare_button_functionality(page):
    comparison = ProductComparisonPage(page)

    comparison.open_bulldozer_product()
    comparison.verify_compare_button_available()