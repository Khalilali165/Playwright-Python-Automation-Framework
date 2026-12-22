from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class HeaderPage(BasePage):
    BASE_URL = "https://practicesoftwaretesting.com/"
    HAND_TOOLS_URL = (
        "https://practicesoftwaretesting.com/category/hand-tools"
    )

    def __init__(self, page: Page):
        super().__init__(page)
        self.logo = page.locator("a.navbar-brand")
        self.logo_svg = self.logo.locator("svg")
        self.home_link = page.get_by_role("link", name="Home")
        self.language_button = page.get_by_role(
            "button", name="Select language"
        )
        self.sign_in_link = page.get_by_role(
            "link", name="Sign in", exact=True
        )
        self.contact_link = page.get_by_role(
            "link", name="Contact", exact=True
        )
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

    def open_hand_tools_category(self):
        self.goto(self.HAND_TOOLS_URL)

    def verify_logo_visible(self):
        expect(self.logo).to_be_visible()
        expect(self.logo_svg).to_be_visible()
        expect(self.logo).to_have_attribute(
            "title", "Practice Software Testing - Toolshop"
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
                self.page.get_by_role(
                    "link", name=category, exact=True
                )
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
                "nav": ["Αρχική", "Κατηγορίες", "Επικοινωνία", "Σύνδεση"],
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
            self.page.locator(
                "[data-test='language-select']"
            ).click()
            self.page.locator(
                f"[data-test='lang-{language}']"
            ).click()
            self.page.wait_for_function(
                """expected => {
                    const nav = document.querySelector('nav.navbar');
                    const body = document.body.innerText;
                    return nav &&
                        expected.nav.every(label => nav.innerText.includes(label)) &&
                        expected.content.every(label => body.includes(label));
                }""",
                arg=expected,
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
