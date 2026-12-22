from pages.rentals_page import RentalsPage


def test_TC017_rentals_category_displays_products(page):
    rental = RentalsPage(page)
    rental.open_home()
    rental.open_categories_dropdown()
    rental.open_rentals_category()
    rental.verify_rentals_products()


def test_TC018_excavator_rental_details(page):
    rental = RentalsPage(page)
    rental.open_home()
    rental.open_categories_dropdown()
    rental.open_rentals_category()
    rental.open_excavator_product()
    rental.verify_excavator_details()


def test_TC021_duration_slider_updates_price(page):
    rental = RentalsPage(page)
    rental.open_bulldozer_product()
    rental.verify_duration_price_update()
