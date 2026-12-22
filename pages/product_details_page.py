import re
from playwright.sync_api import expect


class ProductDetailsPage:

    def __init__(self, page):
        self.page = page

    def open_crane_product(self):
        self.page.goto("https://practicesoftwaretesting.com/")

        self.page.locator('[data-test="nav-categories"]').click()
        self.page.locator('[data-test="nav-rentals"]').click()

        crane_image = self.page.get_by_role("img", name="Crane")
        expect(crane_image).to_be_visible()
        crane_image.click()

        expect(
            self.page.get_by_role("heading", name="Crane", exact=True)
        ).to_be_visible()

    def verify_no_unrelated_products(self):
        related_products = self.page.locator(
            "app-root"
        ).get_by_role(
            "heading",
            name=re.compile(r"^Cordless Drill")
        )

        expect(related_products).to_have_count(0)