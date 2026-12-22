from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class RentalsPage(BasePage):
    BASE_URL = "https://practicesoftwaretesting.com/"
    EXCAVATOR_URL = (
        "https://practicesoftwaretesting.com/product/"
        "01MA42N3JJJN8FQ8N87PH7E6PB"
    )
    TC021_PRODUCT_URL = (
        "https://practicesoftwaretesting.com/product/"
        "01MA42N3JMGT70YRW1GW3QQ3AC"
    )

    def __init__(self, page: Page):
        super().__init__(page)
        self.categories_button = page.get_by_role(
            "button", name="Categories"
        )
        self.product_name = page.locator(
            "[data-test='product-name']"
        )

    def open_home(self):
        self.goto(self.BASE_URL)

    def open_categories_dropdown(self):
        self.categories_button.click()

    def open_rentals_category(self):
        self.page.get_by_role(
            "link", name="Rentals", exact=True
        ).click()

    def open_excavator_product(self):
        self.page.get_by_text(
            "Excavator", exact=True
        ).click()

    def open_bulldozer_product(self):
        self.goto(self.TC021_PRODUCT_URL)

    def verify_rentals_products(self):
        """TC-017: Verify all expected rental products are displayed."""
        expect(self.page).to_have_url(
            "https://practicesoftwaretesting.com/rentals"
        )
        expect(
            self.page.locator("h1[data-test='page-title']")
        ).to_have_text("Rentals")

        expect(self.page.locator(".card")).to_have_count(3)

        expected_products = ["Excavator", "Bulldozer", "Crane"]
        actual_products = [
            name.strip()
            for name in self.page.locator(
                ".card-title"
            ).all_text_contents()
            if name.strip()
        ]

        print("\nTC-017 EXPECTED:", expected_products)
        print("TC-017 ACTUAL:", actual_products)

        assert actual_products == expected_products, (
            f"Rentals products mismatch. "
            f"Expected: {expected_products}; Actual: {actual_products}"
        )
        print("\nTC-017 VERIFIED: All rental products displayed correctly.")

    def verify_excavator_details(self):
        """TC-018: Verify Excavator rental product details."""
        expect(self.page).to_have_url(self.EXCAVATOR_URL)
        expect(self.product_name).to_have_text("Excavator")
        expect(
            self.page.locator("[data-test='unit-price']")
        ).to_have_text("136.50")
        expect(
            self.page.get_by_text("per hour", exact=True)
        ).to_be_visible()
        expect(
            self.page.get_by_text("Duration", exact=False)
        ).to_be_visible()
        expect(self.page.locator("#duration")).to_be_visible()
        print("\nTC-018 VERIFIED: Excavator rental details")

    def verify_duration_price_update(self):
        """TC-021: Verify duration change recalculates the rental total."""
        slider = self.page.locator(
            "ngx-slider .ngx-slider-pointer-min"
        )
        duration = self.page.locator("#duration")
        total_price = self.page.locator("#total-price")

        expect(self.product_name).to_have_text("Bulldozer")
        expect(
            self.page.locator("[data-test='unit-price']")
        ).to_have_text("147.50")
        expect(slider).to_be_visible()
        expect(slider).to_have_attribute("aria-valuenow", "1")
        expect(duration).to_have_text("1")
        expect(total_price).to_have_text("147.50")

        initial_total = float(total_price.inner_text())

        slider.focus()
        slider.press("ArrowRight")

        expect(slider).to_have_attribute("aria-valuenow", "2")
        expect(duration).to_have_text("2")
        expect(total_price).to_have_text("295.00")

        updated_total = float(total_price.inner_text())
        assert updated_total == initial_total * 2, (
            f"Incorrect rental total. Expected {initial_total * 2:.2f}, "
            f"actual {updated_total:.2f}"
        )

        print(
            f"\nTC-021 VERIFIED: Duration 1h -> 2h | "
            f"Total ${initial_total:.2f} -> ${updated_total:.2f}"
        )
