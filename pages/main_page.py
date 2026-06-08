from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class MainPage:
    def __init__(self, driver):
        self.driver = driver

    scooter_logo = ".Header_LogoScooter__3lsAR"
    yandex_logo = ".Header_LogoYandex__3TSOI"
    top_order_button = ".Header_Nav__AGCXC .Button_Button__ra12g"
    bottom_order_button = ".Home_FinishButton__1_cWm .Button_Button__ra12g"

    def find_element(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            expected_conditions.presence_of_element_located(("css selector", locator))
        )

    def click_scooter_logo(self):
        element = self.find_element(self.scooter_logo)
        element.click()

    def click_yandex_logo(self):
        element = self.find_element(self.yandex_logo)
        element.click()

    def click_top_order_button(self):
        element = self.find_element(self.top_order_button)
        element.click()

    def click_bottom_order_button(self):
        element = self.find_element(self.bottom_order_button)
        element.click()

    def get_current_url(self):
        return self.driver.current_url
