
from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class PracticeHeaderPage(BasePage):

    BASE_URL = "https://practicesoftwaretesting.com/"

    def __init__(self, page: Page):
        super().__init__(page)

        self.logo = page.locator("a.navbar-brand")
        self.logo_svg = self.logo.locator("svg")
        self.home_link = page.get_by_role("link", name="Home")
        self.language_button = page.get_by_role("button", name="Select language")
        self.sign_in_link = page.get_by_role("link", name="Sign in", exact=True)
        self.contact_link = page.get_by_role("link", name="Contact", exact=True)
        self.hand_tools_link = page.get_by_role("link", name="Hand Tools", exact=True)
        self.categories_button = page.get_by_role(
            "button", name="Categories"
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

    def verify_logo_visible(self):
        expect(self.logo).to_be_visible()
        expect(self.logo_svg).to_be_visible()
        expect(self.logo).to_have_attribute(
            "title",
            "Practice Software Testing - Toolshop"
        )

    def click_logo(self):
        self.logo.click()

    def click_home_link(self):
        self.home_link.click()

    def verify_home_url(self):
        expect(self.page).to_have_url(self.BASE_URL)

    def open_categories_dropdown(self):
        self.categories_button.click()

    def verify_categories_dropdown(self):
        expect(self.categories_button).to_be_visible()

        for category in self.category_options:
            expect(
                self.page.get_by_role("link", name=category, exact=True)
            ).to_be_visible()

    def click_hand_tools(self):
        self.hand_tools_link.click()

    def click_power_tools(self):
        self.page.get_by_role("link", name="Power Tools", exact=True).click()

    def verify_hand_tools_category(self):
        expect(self.page).to_have_url(
            "https://practicesoftwaretesting.com/category/hand-tools"
        )
        expect(
            self.page.get_by_role("heading", name="Category: Hand Tools")
        ).to_be_visible()

    def click_contact(self):
        self.contact_link.click()

    def verify_contact_page(self):
        expect(self.page).to_have_url(
            "https://practicesoftwaretesting.com/contact"
        )
        expect(
            self.page.get_by_role("heading", name="Contact")
        ).to_be_visible()
        expect(self.page.locator("form")).to_be_visible()

    def click_sign_in(self):
        self.sign_in_link.click()

    def verify_login_page(self):
        expect(self.page).to_have_url(
            "https://practicesoftwaretesting.com/auth/login"
        )
        expect(self.page.locator("form")).to_be_visible()

    def verify_default_language(self):
        expect(self.language_button).to_be_visible()
        expect(self.language_button).to_contain_text("EN")

    def verify_language_options(self):
        languages = ["DE", "EL", "EN", "ES", "FR", "NL", "TR"]
        self.language_button.click()

        for language in languages:
            expect(
                self.page.get_by_text(language, exact=True).last
            ).to_be_visible()

    def verify_language_selection(self):
        translations = {
            "de": {
                "nav": ["Start", "Kategorien", "Kontakt", "Einloggen"],
                "content": ["Filter", "Nach Kategorie:"],
            },
            "el": {
                "nav": [
                    "Αρχική", "Κατηγορίες",
                    "Επικοινωνία", "Σύνδεση"
                ],
                "content": ["Φίλτρα", "Ανά κατηγορία:"],
            },
            "en": {
                "nav": ["Home", "Categories", "Contact", "Sign in"],
                "content": ["Filters", "By category:"],
            },
            "es": {
                "nav": ["Inicio", "Categorías", "Contacto", "Iniciar sesión"],
                "content": ["Filtros", "Por categoría:"],
            },
            "fr": {
                "nav": ["Accueil", "Catégories", "Contact", "Se connecter"],
                "content": ["Filtres", "Par catégorie:"],
            },
            "nl": {
                "nav": ["Home", "Categorieën", "Contact", "Inloggen"],
                "content": ["Filter", "Op categorie:"],
            },
            "tr": {
                "nav": ["Anasayfa", "Kategoriler", "İletişim", "Giriş Yap"],
                "content": ["Filtreler", "Kategoriye göre:"],
            },
        }

        for language, expected in translations.items():
            self.page.locator("[data-test='language-select']").click()
            self.page.locator(f"[data-test='lang-{language}']").click()

            self.page.wait_for_function(
                """expected => {
                    const nav = document.querySelector('nav.navbar');
                    const body = document.body.innerText;
                    return nav &&
                        expected.nav.every(label => nav.innerText.includes(label)) &&
                        expected.content.every(label => body.includes(label));
                }""",
                arg=expected
            )

            navigation = self.page.locator("nav.navbar").inner_text()
            body_text = self.page.locator("body").inner_text()

            for label in expected["nav"]:
                assert label in navigation, (
                    f"{language.upper()} navigation missing: {label!r}"
                )

            for label in expected["content"]:
                assert label in body_text, (
                    f"{language.upper()} translated content missing: {label!r}"
                )

            selected = self.page.locator(
                "[data-test='language-select']"
            ).inner_text()

            assert language.upper() in selected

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
            self.page.get_by_role("heading", name="Category: Hand Tools")
        ).to_be_visible()

        actual_products = [
            name.strip()
            for name in self.page.locator(
                "[data-test='product-name']"
            ).all_text_contents()
            if name.strip()
        ]

        assert actual_products == expected_products, (
            f"Hand Tools Page 1 mismatch. Expected: {expected_products}; "
            f"Actual: {actual_products}"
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
            self.page.get_by_role("heading", name="Category: Hand Tools")
        ).to_be_visible()

        expected_products = expected_by_page[page_number]
        self.page.locator("[data-test='product-name']").first.wait_for()

        self.page.locator(f"[aria-label='Page-{page_number}']").click()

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

        assert actual_products == expected_products, (
            f"Hand Tools Page {page_number} mismatch. "
            f"Expected: {expected_products}; Actual: {actual_products}"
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
            self.page.get_by_role("heading", name="Category: Power Tools")
        ).to_be_visible()

        actual_products = [
            name.strip()
            for name in self.page.locator(
                "[data-test='product-name']"
            ).all_text_contents()
            if name.strip()
        ]

        assert actual_products == expected_products, (
            f"Power Tools products mismatch. Expected: {expected_products}; "
            f"Actual: {actual_products}"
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
            self.page.get_by_role("heading", name="Category: Other")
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

    def verify_rentals_products(self):
        expected_products = [
            "Excavator",
            "Bulldozer",
            "Crane",
        ]

        expect(
            self.page.locator("h1[data-test='page-title']")
        ).to_have_text("Rentals")

        actual_products = [
            name.strip()
            for name in self.page.locator(
                "h5.card-title"
            ).all_text_contents()
            if name.strip()
        ]

        assert actual_products == expected_products, (
            f"Rentals products mismatch. "
            f"Expected: {expected_products}; Actual: {actual_products}"
        )

    def verify_excavator_details(self):
        expect(
            self.page.get_by_role("heading", name="Excavator", exact=True)
        ).to_be_visible()

        expect(self.page).to_have_url(
            "https://practicesoftwaretesting.com/product/01MA289DBFTMQFFQGB41JG8KS3"
        )

        expect(self.page.get_by_text("$136.50", exact=True).first).to_be_visible()
        expect(self.page.get_by_text("per hour", exact=False)).to_be_visible()

        expect(
            self.page.get_by_text(
                "Heavy-duty tracked excavator available for hourly rental",
                exact=False
            )
        ).to_be_visible()

        expect(self.page.get_by_text("Duration", exact=False)).to_be_visible()

    def verify_bulldozer_details(self):
        """TC-019: Verify Bulldozer rental product details."""

        self.page.get_by_role(
            "heading", name="Bulldozer", exact=True
        ).wait_for()

        assert self.page.locator("img[alt='Bulldozer']").is_visible()

        assert self.page.get_by_text(
            "$147.50", exact=False
        ).first.is_visible()

        assert self.page.get_by_text(
            "Robust tracked bulldozer available for hourly rental",
            exact=False
        ).is_visible()

        assert self.page.get_by_text(
            "Duration", exact=False
        ).is_visible()

        assert self.page.locator(
            "[data-test='add-to-cart']"
        ).is_visible()

        assert self.page.locator(
            "[data-test='add-to-favorites']"
        ).is_visible()

        assert self.page.locator(
            "[data-test='add-to-compare']"
        ).is_visible()

    def verify_bulldozer_added_to_cart(self):
        """TC-020: Verify Bulldozer is added to cart."""

        self.page.locator(
            "[data-test='add-to-cart']"
        ).click()

        self.page.get_by_text(
            "Product added to shopping cart.",
            exact=False
        ).wait_for()

        cart_quantity = self.page.locator(
            "[data-test='cart-quantity']"
        )

        assert cart_quantity.inner_text() == "1"

    def verify_duration_price_update(self):
        """TC-021: Verify rental total updates when duration changes."""

        slider = self.page.get_by_role(
            "slider", name="ngx-slider"
        )

        assert slider.get_attribute("aria-valuenow") == "1"

        slider.focus()
        slider.press("ArrowRight")

        self.page.wait_for_timeout(1000)

        assert slider.get_attribute("aria-valuenow") == "2"

        # Expected total: $147.50 x 2 hours = $295.00
        assert self.page.get_by_text(
            "Total $295.00", exact=False
        ).count() > 0, (
            "BUG: Rental total was not updated to $295.00 "
            "after changing duration to 2 hours."
        )

    def verify_compare_functionality(self):
        """TC-022: Verify Compare action provides user feedback."""

        compare_button = self.page.locator(
            "[data-test='add-to-compare']"
        )

        assert compare_button.is_visible()
        assert compare_button.is_enabled()

        compare_button.click()
        self.page.wait_for_timeout(1500)

        notifications = self.page.locator(
            ".alert, .toast, [role='alert'], .notification"
        ).all_text_contents()

        assert any(
            "compar" in message.lower()
            for message in notifications
        ), "No comparison confirmation was displayed."

    def _get_related_product_names(self, test_case_id):
        """Return visible related-product names after Angular renders them."""

        heading = self.page.get_by_role(
            "heading", name="Related products", exact=True
        )
        expect(heading).to_be_visible()

        related_section = heading.locator("xpath=..")
        product_cards = related_section.locator(".col .card-title")

        expect(product_cards.first).to_be_visible(timeout=15000)

        related_names = [
            name.strip()
            for name in product_cards.all_text_contents()
            if name.strip()
        ]

        print(f"{test_case_id} Related products: {related_names}")
        return related_names

    @staticmethod
    def _assert_no_unrelated_power_tools(test_case_id, related_names):
        """Rental related-products must not include unrelated Power Tools."""

        unrelated_products = [
            name for name in related_names
            if "Cordless Drill" in name
        ]

        assert not unrelated_products, (
            f"{test_case_id}: Unrelated Power Tools found in Related "
            f"Products: {unrelated_products}. All related products: "
            f"{related_names}"
        )

    def verify_excavator_related_products(self):
        """TC-023: Verify Excavator related products are relevant."""

        related_names = self._get_related_product_names("TC-023")

        assert "Bulldozer" in related_names, (
            f"Bulldozer not found in related products: {related_names}"
        )
        assert "Crane" in related_names, (
            f"Crane not found in related products: {related_names}"
        )

        self._assert_no_unrelated_power_tools("TC-023", related_names)

    def verify_bulldozer_related_products(self):
        """TC-024: Verify Bulldozer related products are relevant."""

        related_names = self._get_related_product_names("TC-024")

        assert "Excavator" in related_names, (
            f"Excavator not found in related products: {related_names}"
        )
        assert "Crane" in related_names, (
            f"Crane not found in related products: {related_names}"
        )

        self._assert_no_unrelated_power_tools("TC-024", related_names)

    def verify_crane_related_products(self):
        """TC-025: Verify Crane related products are relevant."""

        related_names = self._get_related_product_names("TC-025")

        assert "Excavator" in related_names, (
            f"Excavator not found in related products: {related_names}"
        )
        assert "Bulldozer" in related_names, (
            f"Bulldozer not found in related products: {related_names}"
        )

        self._assert_no_unrelated_power_tools("TC-025", related_names)
