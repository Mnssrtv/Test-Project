from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class CollectionPage(BasePage):

    PRODUCT_LINKS = (By.XPATH, "//a[contains(@href,'/products/')]")
    FOOTER = (By.TAG_NAME, "footer")

    def page_loaded(self):
        return "/collections/" in self.driver.current_url.lower()

    def products_visible(self):
        for _ in range(4):
            self.driver.execute_script("window.scrollBy(0, 900);")
            time.sleep(1)

        products = self.driver.find_elements(*self.PRODUCT_LINKS)
        return len(products) > 0

    def footer_visible(self):
        self.scroll_into_view(self.FOOTER)
        return self.find(self.FOOTER).is_displayed()
