import pytest
from pages.categories_page import CategoriesPage


def test_TC005_hand_tools_category_navigation(page):
    category = CategoriesPage(page)
    category.open_home()
    category.open_categories_dropdown()
    category.click_hand_tools()
    category.verify_hand_tools_category()


def test_TC011_hand_tools_relevant_products(page):
    category = CategoriesPage(page)
    category.open_home()
    category.open_categories_dropdown()
    category.click_hand_tools()
    category.verify_hand_tools_category()
    category.verify_hand_tools_products()


@pytest.mark.parametrize("page_number", [2, 3])
def test_TC012_hand_tools_pagination(page, page_number):
    category = CategoriesPage(page)
    category.open_home()
    category.open_categories_dropdown()
    category.click_hand_tools()
    category.verify_hand_tools_category()
    category.verify_hand_tools_pagination(page_number)


def test_TC013_power_tools_relevant_products(page):
    category = CategoriesPage(page)
    category.open_home()
    category.open_categories_dropdown()
    category.click_power_tools()
    category.verify_power_tools_products()


def test_TC014_other_category_relevant_products(page):
    category = CategoriesPage(page)
    category.open_home()
    category.open_categories_dropdown()
    category.click_other()
    category.verify_other_category_products()


def test_TC015_other_category_pagination(page):
    category = CategoriesPage(page)
    category.open_home()
    category.open_categories_dropdown()
    category.click_other()
    category.verify_other_category_products()
    category.verify_other_category_pagination()


def test_TC016_special_tools_category_displays_products(page):
    category = CategoriesPage(page)
    category.open_home()
    category.open_categories_dropdown()
    category.click_special_tools()
    category.verify_special_tools_products()
