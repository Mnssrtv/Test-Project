from pages.home_page import HomePage
import time

def test_homepage_logo(driver):
    home = HomePage(driver)
    home.open_home()
    assert home.logo_visible()

# def test_search_functionality(driver):
#     home = HomePage(driver)
#     home.open_home()
#     home.search_product("ring")
#     time.sleep(2)
#     assert "search" in driver.current_url.lower()
def test_search_functionality(driver):
    home = HomePage(driver)
    home.open_home()
    home.search_product("ring")
    assert "search" in driver.current_url.lower()

def test_best_sellers_section(driver):
    home = HomePage(driver)
    home.open_home()
    assert home.best_sellers_visible()

def test_rings_navigation(driver):
    home = HomePage(driver)
    home.open_home()
    home.click_rings()
    time.sleep(2)
    assert "rings" in driver.current_url.lower()

# def test_footer_visibility(driver):
#     home = HomePage(driver)
#     home.open_home()
#     assert home.footer_visible()


def test_footer_visibility(driver):
    home = HomePage(driver)
    home.open_home()
    assert home.footer_visible()

