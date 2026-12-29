import re

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC



class RentalPage(BasePage):
    DATE = (By.CSS_SELECTOR, "input[placeholder='* Fecha de entrega']")
    NEXT_MONTH = (By.XPATH, "//button[@aria-label='Next Month']")
    PERIOD = (By.CSS_SELECTOR, ".Dropdown-control")
    BLACK = (By.ID, "black")
    COMMENT = (By.CSS_SELECTOR, "input[placeholder='Comentario']")
    ORDER_BUTTON = (By.XPATH, "(//button[normalize-space()='Pedir'])[last()]")
    CONFIRM_BUTTON = (By.XPATH, "//button[normalize-space()='Sí']")
    MODAL = (By.CSS_SELECTOR, "div[class*='Order_Modal__']")

    def choose_date(self, delivery_date):
        self.click(self.DATE)
        shown = self.driver.find_element(By.CSS_SELECTOR, ".react-datepicker__current-month").text
        # La fecha es cuatro días futura, así que como máximo está en el mes siguiente.
        month_name = (
            "enero", "febrero", "marzo", "abril", "mayo", "junio",
            "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
        )[delivery_date.month - 1]
        if shown.lower() != f"{month_name} {delivery_date.year}":
            self.click(self.NEXT_MONTH)
        day = (By.CSS_SELECTOR, f".react-datepicker__day--0{delivery_date.day:02d}:not(.react-datepicker__day--outside-month)")
        self.click(day)

    def fill_rental(self, delivery_date, period, color, comment):
        self.choose_date(delivery_date)
        self.click(self.PERIOD)
        self.click((By.XPATH, f"//*[@role='option' and normalize-space()='{period}']"))
        if color == "negro":
            self.click(self.BLACK)
        self.fill(self.COMMENT, comment)
        self.click(self.ORDER_BUTTON)

    def confirm_order(self):
        self.click(self.CONFIRM_BUTTON)

    def confirmation_text(self):
        def created_order(driver):
            modals = driver.find_elements(*self.MODAL)
            if not modals:
                return False
            message = modals[0].text
            if "¿Deseas hacer un pedido?" in message:
                return False
            return message if re.search(r"\b\d{5,}\b", message) else False

        try:
            return self.wait.until(created_order)
        except TimeoutException:
            modals = self.driver.find_elements(*self.MODAL)
            return modals[0].text if modals else self.driver.find_element(By.TAG_NAME, "body").text[-300:]
