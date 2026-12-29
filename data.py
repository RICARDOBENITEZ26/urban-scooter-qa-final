from datetime import date, timedelta


URBAN_SCOOTER_URL = (
    "https://cnt-9fd4c92a-40b4-4530-9534-9976b5f1d209."
    "containerhub.tripleten-services.com?lng=es"
)

FIRST_NAME = "Ana"
LAST_NAME = "Perez"
ADDRESS = "Calle 10, 25"
STATION_NAME = "1st Street"
PHONE = "123456789012"

# Cuatro días en el futuro para que la fecha sea válida al ejecutar la prueba.
DELIVERY_DATE = date.today() + timedelta(days=4)
DELIVERY_OPTION = "dos días"
COLOR = "negro"
COMMENT = "Prueba de regresión"
