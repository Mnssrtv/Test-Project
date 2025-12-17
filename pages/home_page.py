# from selenium.webdriver.common.by import By
# from pages.base_page import BasePage
# import time
#
# class HomePage(BasePage):
#
#     LOGO = (By.CSS_SELECTOR, "a[href='/'] img")
#     RINGS_MENU = (By.XPATH, "//a[contains(@href,'rings')]")
#
#     BEST_SELLERS_SECTION = (
#         By.CSS_SELECTOR,
#         "div.featured-collection-slider__meta-controls"
#     )
#
#     def open_home(self):
#         self.driver.get("https://www.diamondchemistry.com/")
#         time.sleep(2)
#         self.close_popup_if_present()
#
#     def logo_visible(self):
#         return self.find(self.LOGO).is_displayed()
#
#     def click_rings(self):
#         self.js_click(self.RINGS_MENU)
#
#     def best_sellers_visible(self):
#         for _ in range(3):
#             self.driver.execute_script("window.scrollBy(0, 600);")
#             time.sleep(1)
#
#         section = self.find(self.BEST_SELLERS_SECTION)
#         return section.is_displayed()
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class HomePage(BasePage):

    # -------- Locators --------
    LOGO = (By.CSS_SELECTOR, "a[href='/'] img")

    SEARCH_ICON = (By.CSS_SELECTOR, "button[aria-label='Search']")
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[type='search']")

    # RINGS_MENU = (By.XPATH, "//a[contains(@href,'rings')]")
    RINGS_MENU = (By.XPATH, "//a[contains(@href,'rings')]")

    BEST_SELLERS_SECTION = (
        By.CSS_SELECTOR,
        "div.featured-collection-slider__meta-controls"
    )

    FOOTER = (By.TAG_NAME, "footer")

    # -------- Actions --------
    def open_home(self):
        self.driver.get("https://www.diamondchemistry.com/")
        time.sleep(2)
        self.close_popup_if_present()

    def logo_visible(self):
        return self.find(self.LOGO).is_displayed()

    def search_product(self, text):
        # Open search box
        self.js_click(self.SEARCH_ICON)

        # Wait for input
        search_box = self.find(self.SEARCH_INPUT)
        search_box.clear()
        search_box.send_keys(text)
        search_box.submit()

    def click_rings(self):
        self.js_click(self.RINGS_MENU)

    def best_sellers_visible(self):
        # Trigger lazy loading
        for _ in range(3):
            self.driver.execute_script("window.scrollBy(0, 600);")
            time.sleep(1)

        section = self.find(self.BEST_SELLERS_SECTION)
        return section.is_displayed()

    def footer_visible(self):
        self.scroll_into_view(self.FOOTER)
        return self.find(self.FOOTER).is_displayed()
