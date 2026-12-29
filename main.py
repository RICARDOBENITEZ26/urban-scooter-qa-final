import pytest
import re
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

from pages.home_page import HomePage
from pages.customer_page import CustomerPage
from pages.rental_page import RentalPage
import data


class TestUrbanScooter:

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Chrome()
        cls.wait = WebDriverWait(cls.driver, 10)
        cls.driver.set_window_size(1280, 720)
        cls.driver.get(data.URBAN_SCOOTER_URL)

    def test_create_order(self):
        HomePage(self.driver).open_order_form()
        CustomerPage(self.driver).fill_customer(
            data.FIRST_NAME,
            data.LAST_NAME,
            data.ADDRESS,
            data.STATION_NAME,
            data.PHONE,
        )
        rental = RentalPage(self.driver)
        rental.fill_rental(
            data.DELIVERY_DATE,
            data.DELIVERY_OPTION,
            data.COLOR,
            data.COMMENT,
        )
        rental.confirm_order()

        result = rental.confirmation_text()
        assert "¿Deseas hacer un pedido?" not in result and re.search(r"\b\d{5,}\b", result), (
            "No se mostró la confirmación con número de pedido. "
            f"Contenido del modal: {result!r}"
        )

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()


if __name__ == "__main__":
    pytest.main([__file__])
