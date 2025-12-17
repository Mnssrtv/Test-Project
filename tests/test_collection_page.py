from pages.home_page import HomePage
from pages.collection_page import CollectionPage

def test_navigate_to_rings_collection(driver):
    home = HomePage(driver)
    home.open_home()
    home.click_rings()

    collection = CollectionPage(driver)
    assert collection.page_loaded()

def test_products_displayed_on_collection(driver):
    home = HomePage(driver)
    home.open_home()
    home.click_rings()

    collection = CollectionPage(driver)
    assert collection.products_visible()

    collection = CollectionPage(driver)
    assert collection.products_visible()

def test_collection_footer(driver):
    home = HomePage(driver)
    home.open_home()
    home.click_rings()

    collection = CollectionPage(driver)
    assert collection.footer_visible()




