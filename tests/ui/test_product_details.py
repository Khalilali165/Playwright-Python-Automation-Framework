from pages.product_details_page import ProductDetailsPage


def test_TC025_crane_related_products_relevance(page):
    product_page = ProductDetailsPage(page)

    product_page.open_crane_product()
    product_page.verify_no_unrelated_products()