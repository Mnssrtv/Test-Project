from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 25)

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def js_click(self, locator):
        element = self.find(locator)
        self.driver.execute_script("arguments[0].click();", element)

    def scroll_into_view(self, locator):
        element = self.find(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        return element

    def close_popup_if_present(self):
        """
        Handles Klaviyo / marketing popup safely
        """
        try:
            close_btn = self.wait.until(
                lambda d: d.find_element(
                    By.CSS_SELECTOR,
                    "button[aria-label='Close'], button[aria-label='Close dialog']"
                )
            )
            self.driver.execute_script("arguments[0].click();", close_btn)
            print("✔ Popup closed")
        except Exception:
            print("✔ No popup appeared")
