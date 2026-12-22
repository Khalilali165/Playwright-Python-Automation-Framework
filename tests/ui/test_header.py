from pages.header_page import HeaderPage


def test_TC001_toolshop_logo_is_visible(page):
    header = HeaderPage(page)
    header.open_home()
    header.verify_logo_visible()


def test_TC002_toolshop_logo_navigates_to_home(page):
    header = HeaderPage(page)
    header.open_hand_tools_category()
    header.click_logo()
    header.verify_home_url()


def test_TC003_home_link_navigates_to_home(page):
    header = HeaderPage(page)
    header.open_hand_tools_category()
    header.click_home_link()
    header.verify_home_url()


def test_TC006_contact_page_navigation(page):
    header = HeaderPage(page)
    header.open_home()
    header.click_contact()
    header.verify_contact_page()


def test_TC007_sign_in_page_navigation(page):
    header = HeaderPage(page)
    header.open_home()
    header.click_sign_in()
    header.verify_login_page()


def test_TC008_language_selector_default_english(page):
    header = HeaderPage(page)
    header.open_home()
    header.verify_default_language()


def test_TC009_language_dropdown_options(page):
    header = HeaderPage(page)
    header.open_home()
    header.verify_language_options()


def test_TC010_switch_website_language(page):
    header = HeaderPage(page)
    header.open_home()
    header.verify_language_selection()


def test_TC004_categories_dropdown_displays_all_options(page):
    header = HeaderPage(page)
    header.open_home()
    header.open_categories_dropdown()
    header.verify_categories_dropdown()
