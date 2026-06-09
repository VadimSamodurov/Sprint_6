
import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from data import BASE_URL


class MainPage(BasePage):
    @allure.step("Получить локатор логотипа Самоката")
    def scooter_logo(self):
        return ".Header_LogoScooter__3lsAR"

    @allure.step("Получить локатор логотипа Яндекса")
    def yandex_logo(self):
        return ".Header_LogoYandex__3TSOI"

    @allure.step("Получить локатор кнопки заказа вверху")
    def top_order_button(self):
        return ".Header_Nav__AGCXC .Button_Button__ra12g"

    @allure.step("Получить локатор кнопки заказа внизу")
    def bottom_order_button(self):
        return ".Home_FinishButton__1_cWm .Button_Button__ra12g"

    @allure.step("Нажать на логотип Самоката")
    def click_scooter_logo(self):
        scooter_logo_element = self.find_element(self.scooter_logo())
        self.click(scooter_logo_element)

    @allure.step("Нажать на логотип Яндекса")
    def click_yandex_logo(self):
        yandex_logo_element = self.find_element(self.yandex_logo())
        self.click(yandex_logo_element)

    @allure.step("Нажать кнопку 'Заказать' вверху страницы")
    def click_top_order_button(self):
        top_button = self.find_element(self.top_order_button())
        self.click(top_button)

    @allure.step("Нажать кнопку 'Заказать' внизу страницы")
    def click_bottom_order_button(self):
        bottom_button = self.find_element(self.bottom_order_button())
        self.click(bottom_button)

    @allure.step("Открыть страницу Самоката")
    def open_scooter_page(self):
        self.go_to_url(BASE_URL)
