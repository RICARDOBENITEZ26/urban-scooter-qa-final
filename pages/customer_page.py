from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CustomerPage(BasePage):
    FIRST_NAME = (By.CSS_SELECTOR, "input[placeholder='* Nombre']")
    LAST_NAME = (By.CSS_SELECTOR, "input[placeholder='* Apellido']")
    ADDRESS = (By.CSS_SELECTOR, "input[placeholder^='* Dirección']")
    STATION = (By.CSS_SELECTOR, "input[placeholder='* Estación de metro']")
    PHONE = (By.CSS_SELECTOR, "input[placeholder^='* Teléfono']")
    NEXT_BUTTON = (By.XPATH, "//button[normalize-space()='Siguiente']")

    def fill_customer(self, first_name, last_name, address, station, phone):
        self.fill(self.FIRST_NAME, first_name)
        self.fill(self.LAST_NAME, last_name)
        self.fill(self.ADDRESS, address)
        self.fill(self.STATION, station)
        self.click((By.XPATH, f"//button[normalize-space()='{station}']"))
        self.fill(self.PHONE, phone)
        self.click(self.NEXT_BUTTON)
