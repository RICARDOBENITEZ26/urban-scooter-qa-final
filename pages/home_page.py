from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class HomePage(BasePage):
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")
    COOKIE_TEXT = (By.CSS_SELECTOR, "div[class*='App_CookieText__']")
    ORDER_BUTTON = (By.XPATH, "(//button[normalize-space()='Pedir'])[1]")

    def open_order_form(self):
        self.wait.until(EC.element_to_be_clickable(self.ORDER_BUTTON))
        try:
            WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(self.COOKIE_BUTTON)
            )
            self.click(self.COOKIE_BUTTON)
            self.wait.until(EC.invisibility_of_element_located(self.COOKIE_TEXT))
        except TimeoutException:
            pass
        self.click(self.ORDER_BUTTON)
