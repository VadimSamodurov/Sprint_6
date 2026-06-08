import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Firefox(options=options)
    driver.implicitly_wait(5)

    driver.get("https://qa-scooter.praktikum-services.ru/")

    try:
        # Close cookie banner if present
        cookie_button = WebDriverWait(driver, 5).until(
            expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, "#rcc-confirm-button"))
        )
        cookie_button.click()
    except:
        pass

    driver.implicitly_wait(10)
    yield driver
    driver.quit()
