
from playwright.sync_api import Page
from pages.base_page import BasePage


class ProductComparisonPage(BasePage):

    BULLDOZER_URL = (
        "https://practicesoftwaretesting.com/product/"
        "01MA462ZRTW7YJ7S4NXZP1QE40"
    )

    COMPARE_BUTTON = "[data-test='add-to-compare']"

    def __init__(self, page: Page):
        super().__init__(page)

    def open_bulldozer_product(self):

        # Capture API/network responses
        self.page.on(
            "response",
            lambda response: print(
                f"[RESPONSE] {response.status} "
                f"{response.request.resource_type} "
                f"{response.url}"
            )
            if response.request.resource_type in ("xhr", "fetch")
            else None,
        )

        self.page.on(
            "requestfailed",
            lambda request: print(
                f"[REQUEST FAILED] {request.url} | "
                f"{request.failure}"
            ),
        )

        self.page.on(
            "console",
            lambda message: print(
                f"[BROWSER CONSOLE] {message.type}: {message.text}"
            )
            if message.type == "error"
            else None,
        )

        response = self.page.goto(
            self.BULLDOZER_URL,
            wait_until="domcontentloaded",
            timeout=60000,
        )

        self.page.wait_for_timeout(5000)

        print("\n========== TC-022 DIAGNOSTICS ==========")
        print("URL:", self.page.url)
        print(
            "HTTP Status:",
            response.status if response else None,
        )
        print("Page Title:", self.page.title())

        print("\nPAGE TEXT:")
        print(self.page.locator("body").inner_text()[:5000])

        print(
            "\nCOMPARE BUTTON COUNT:",
            self.locator(self.COMPARE_BUTTON).count(),
        )

        self.screenshot(
            "reports/screenshots/TC022_network_diagnostic.png"
        )

        print("========== END DIAGNOSTICS ==========\n")

    def verify_compare_button_available(self):
        self.assert_visible(self.COMPARE_BUTTON)
        self.assert_enabled(self.COMPARE_BUTTON)
