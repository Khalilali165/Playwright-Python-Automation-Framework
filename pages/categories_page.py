from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class CategoriesPage(BasePage):
    BASE_URL = "https://practicesoftwaretesting.com/"

    def __init__(self, page: Page):
        super().__init__(page)
        self.categories_button = page.get_by_role(
            "button", name="Categories"
        )
        self.hand_tools_link = page.get_by_role(
            "link", name="Hand Tools", exact=True
        )
        self.category_options = [
            "Hand Tools",
            "Power Tools",
            "Other",
            "Special Tools",
            "Rentals",
        ]

    def open_home(self):
        self.goto(self.BASE_URL)

    def open_categories_dropdown(self):
        self.categories_button.click()

    def click_hand_tools(self):
        self.hand_tools_link.click()

    def click_power_tools(self):
        self.page.get_by_role(
            "link", name="Power Tools", exact=True
        ).click()

    def click_other(self):
        self.page.get_by_role(
            "link", name="Other", exact=True
        ).click()

    def click_special_tools(self):
        self.page.get_by_role(
            "link", name="Special Tools", exact=True
        ).click()

    def verify_categories_dropdown(self):
        expect(self.categories_button).to_be_visible()
        for category in self.category_options:
            expect(
                self.page.get_by_role(
                    "link", name=category, exact=True
                )
            ).to_be_visible()

    def verify_hand_tools_category(self):
        expect(self.page).to_have_url(
            "https://practicesoftwaretesting.com/category/hand-tools"
        )
        expect(
            self.page.get_by_role(
                "heading", name="Category: Hand Tools"
            )
        ).to_be_visible()

    def verify_hand_tools_products(self):
        expected_products = [
            "Combination Pliers",
            "Pliers",
            "Bolt Cutters",
            "Long Nose Pliers",
            "Slip Joint Pliers",
            "Claw Hammer with Shock Reduction Grip",
            "Hammer",
            "Claw Hammer",
            "Thor Hammer",
        ]
        self.page.wait_for_selector("[data-test='product-name']")
        expect(
            self.page.get_by_role(
                "heading", name="Category: Hand Tools"
            )
        ).to_be_visible()
        actual_products = [
            name.strip()
            for name in self.page.locator(
                "[data-test='product-name']"
            ).all_text_contents()
            if name.strip()
        ]
        assert actual_products == expected_products, (
            f"Hand Tools Page 1 mismatch. "
            f"Expected: {expected_products}; Actual: {actual_products}"
        )

    def verify_hand_tools_pagination(self, page_number):
        expected_by_page = {
            2: [
                "Sledgehammer",
                "Claw Hammer with Fiberglass Handle",
                "Court Hammer",
                "Wood Saw",
                "Adjustable Wrench",
                "Angled Spanner",
                "Open-end Spanners (Set)",
                "Phillips Screwdriver",
                "Mini Screwdriver",
            ],
            3: [
                "Chisels Set",
                "Wood Carving Chisels",
                "Swiss Woodcarving Chisels",
                "Tape Measure 7.5m",
                "Measuring Tape",
                "Tape Measure 5m",
                "Square Ruler",
            ],
        }
        if page_number not in expected_by_page:
            raise ValueError(f"Unsupported page number: {page_number}")

        expect(
            self.page.get_by_role(
                "heading", name="Category: Hand Tools"
            )
        ).to_be_visible()
        expected_products = expected_by_page[page_number]
        self.page.locator("[data-test='product-name']").first.wait_for()
        self.page.locator(
            f"[aria-label='Page-{page_number}']"
        ).click()
        self.page.get_by_text(
            expected_products[0], exact=True
        ).wait_for(state="visible", timeout=15000)

        actual_products = [
            name.strip()
            for name in self.page.locator(
                "[data-test='product-name']"
            ).all_text_contents()
            if name.strip()
        ]

        missing_products = [
            product
            for product in expected_products
            if product not in actual_products
        ]

        assert not missing_products, (
            f"Hand Tools Page {page_number}: "
            f"Expected products missing: {missing_products}"
        )

        print(
            f"\nTC-012 VERIFIED: Page {page_number} "
            f"displays all relevant Hand Tools products."
        )

        if len(actual_products) > len(expected_products):
            print(
                f"Additional products observed: "
                f"{[p for p in actual_products if p not in expected_products]}"
            )

    def verify_power_tools_products(self):
        expected_products = [
            "Sheet Sander",
            "Belt Sander",
            "Circular Saw",
            "Random Orbit Sander",
            "Cordless Drill 20V",
            "Cordless Drill 24V",
            "Cordless Drill 18V",
            "Cordless Drill 12V",
        ]
        self.page.wait_for_selector("[data-test='product-name']")
        expect(
            self.page.get_by_role(
                "heading", name="Category: Power Tools"
            )
        ).to_be_visible()
        actual_products = [
            name.strip()
            for name in self.page.locator(
                "[data-test='product-name']"
            ).all_text_contents()
            if name.strip()
        ]
        assert actual_products == expected_products, (
            f"Power Tools products mismatch. "
            f"Expected: {expected_products}; Actual: {actual_products}"
        )

    def verify_other_category_products(self):
        expected_products = [
            "Safety Goggles",
            "Safety Helmet Face Shield",
            "Protective Gloves",
            "Super-thin Protection Gloves",
            "Construction Helmet",
            "Ear Protection",
            "Screws",
            "Nuts and bolts",
            "Cross-head screws",
        ]
        expect(
            self.page.get_by_role(
                "heading", name="Category: Other"
            )
        ).to_be_visible()
        self.page.locator("[data-test='product-name']").first.wait_for()
        actual_products = [
            name.strip()
            for name in self.page.locator(
                "[data-test='product-name']"
            ).all_text_contents()
            if name.strip()
        ]
        assert actual_products == expected_products, (
            f"Other category products mismatch. "
            f"Expected: {expected_products}; Actual: {actual_products}"
        )

    def verify_other_category_pagination(self):
        page_1_products = [
            name.strip()
            for name in self.page.locator(
                "[data-test='product-name']"
            ).all_text_contents()
            if name.strip()
        ]
        expected_page_2 = [
            "Flat-Head Wood Screws",
            "M4 Nuts",
            "Washers",
            "Drawer Tool Cabinet",
            "Tool Cabinet",
            "Workbench with Drawers",
            "Wooden Workbench",
            "Leather toolbelt",
        ]
        self.page.get_by_role("button", name="Page-2").click()
        self.page.get_by_text(
            expected_page_2[0], exact=True
        ).wait_for(state="visible", timeout=15000)
        page_2_products = [
            name.strip()
            for name in self.page.locator(
                "[data-test='product-name']"
            ).all_text_contents()
            if name.strip()
        ]
        assert page_2_products == expected_page_2, (
            f"Other category Page 2 mismatch. "
            f"Expected: {expected_page_2}; Actual: {page_2_products}"
        )
        assert page_1_products != page_2_products, (
            "Pagination failed: Page 1 and Page 2 show identical products."
        )

    def verify_special_tools_products(self):
        expect(
            self.page.get_by_role(
                "heading", name="Category: Special Tools"
            )
        ).to_be_visible()
        product_count = self.page.locator(
            "[data-test='product-name']"
        ).count()
        assert product_count > 0, (
            "BUG: Special Tools category should display products, "
            "but no products were found."
        )
