
import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Найти элемент по локатору: {locator}")
    def find_element(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            expected_conditions.presence_of_element_located(("css selector", locator))
        )

    @allure.step("Кликнуть по элементу: {element}")
    def click(self, element):
        element.click()

    @allure.step("Перейти по ссылке: {url}")
    def go_to_url(self, url):
        self.driver.get(url)

    @allure.step("Заполнить поле: {element} значением: {value}")
    def fill_field(self, element, value):
        element.clear()
        element.send_keys(value)

    @allure.step("Заполнить поле и нажать Enter: {element} значением: {value}")
    def fill_field_and_enter(self, element, value):
        element.clear()
        element.send_keys(value + Keys.ENTER)

    @allure.step("Ждать пока элемент станет кликабельным: {locator}")
    def wait_for_element_clickable(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, locator))
        )

    @allure.step("Ждать пока элемент станет видимым: {locator}")
    def wait_for_element_visible(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, locator))
        )

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Найти элемент по XPath: {locator}")
    def find_element_by_xpath(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            expected_conditions.presence_of_element_located(("xpath", locator))
        )

    @allure.step("Ждать пока элемент по XPath станет видимым: {locator}")
    def wait_for_element_visible_by_xpath(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(
            expected_conditions.visibility_of_element_located(("xpath", locator))
        )

    @allure.step("Переключиться на следующее окно")
    def switch_to_next_window(self):
        WebDriverWait(self.driver, 10).until(lambda d: len(d.window_handles) > 1)
        self.driver.switch_to.window(self.driver.window_handles[-1])

    @allure.step("Проверить что URL содержит: {text}")
    def assert_url_contains(self, text):
        assert text in self.driver.current_url.lower()

    @allure.step("Скроллить к элементу")
    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    @allure.step("Ждать выполнения условия: {condition_fn}")
    def wait_for_condition(self, condition_fn, time=10):
        return WebDriverWait(self.driver, time).until(condition_fn)

    @allure.step("Ждать пока URL содержит: {text}")
    def wait_until_url_contains(self, text, time=10):
        return WebDriverWait(self.driver, time).until(
            lambda d: text.lower() in d.current_url.lower()
        )
