from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys

class OrderPage:
    def __init__(self, driver):
        self.driver = driver

    def find_element(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            expected_conditions.presence_of_element_located(("css selector", locator))
        )

    def fill_name(self, name):
        element = self.find_element("input[placeholder='* Имя']")
        element.clear()
        element.send_keys(name)

    def fill_surname(self, surname):
        element = self.find_element("input[placeholder='* Фамилия']")
        element.clear()
        element.send_keys(surname)

    def fill_address(self, address):
        element = self.find_element("input[placeholder='* Адрес: куда привезти заказ']")
        element.clear()
        element.send_keys(address)

    def select_metro_station(self):
        element = self.find_element(".select-search__input")
        element.click()
        element.send_keys("Сокольники")
        metro_option = WebDriverWait(self.driver, 5).until(
            expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, ".select-search__options .select-search__option"))
        )
        metro_option.click()

    def fill_phone(self, phone):
        element = self.find_element("input[placeholder='* Телефон: на него позвонит курьер']")
        element.clear()
        element.send_keys(phone)

    def click_next_button(self):
        element = self.find_element(".Order_NextButton__1_rCA .Button_Middle__1CSJM")
        element.click()

    def fill_date(self, date):
        element = self.find_element("input[placeholder='* Когда привезти самокат']")
        element.clear()
        element.send_keys(date + Keys.ENTER)

    def select_rental_period(self):
        element = self.find_element(".Dropdown-control")
        element.click()
        option = WebDriverWait(self.driver, 5).until(
            expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, ".Dropdown-menu .Dropdown-option"))
        )
        option.click()

    def select_scooter_color_black(self):
        element = WebDriverWait(self.driver, 5).until(
            expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "#black"))
        )
        element.click()

    def select_scooter_color_grey(self):
        element = WebDriverWait(self.driver, 5).until(
            expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "#grey"))
        )
        element.click()

    def fill_comment(self, comment):
        element = self.find_element("input[placeholder='Комментарий для курьера']")
        element.clear()
        element.send_keys(comment)

    def click_order_button(self):
        element = self.find_element(".Order_Buttons__1xGrp .Button_Middle__1CSJM:not(.Button_Inverted__3IF-i)")
        element.click()

    def click_confirm_button(self):
        element = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, ".Order_Modal__YZ-d3 .Button_Middle__1CSJM:not(.Button_Inverted__3IF-i)"))
        )
        element.click()

    def is_order_success(self):
        element = WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".Order_ModalHeader__3FDaJ"))
        )
        return "Заказ оформлен" in element.text
