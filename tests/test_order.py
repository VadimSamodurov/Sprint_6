import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

order_data_set_1 = {
    "name": "Иван",
    "surname": "Иванов",
    "address": "Москва, ул. Пушкина, д. 10",
    "phone": "+79001234567",
    "date": "05.06.2026",
    "comment": "Позвоните за 30 минут"
}

order_data_set_2 = {
    "name": "Мария",
    "surname": "Петрова",
    "address": "Москва, ул. Ленина, д. 25, кв. 100",
    "phone": "+79998887766",
    "date": "10.06.2026",
    "comment": "Оставьте у подъезда"
}

@allure.feature("Заказ самоката")
class TestOrder:

    @allure.title("Заказ через кнопку сверху")
    @allure.description("Позитивный сценарий заказа через кнопку 'Заказать' вверху страницы")
    @pytest.mark.parametrize('order_data', [order_data_set_1, order_data_set_2])
    def test_order_from_top_button(self, driver, order_data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        with allure.step("Нажать кнопку 'Заказать' вверху страницы"):
            main_page.click_top_order_button()

        with allure.step("Заполнить форму заказа"):
            order_page.fill_name(order_data["name"])
            order_page.fill_surname(order_data["surname"])
            order_page.fill_address(order_data["address"])
            order_page.select_metro_station()
            order_page.fill_phone(order_data["phone"])
            order_page.click_next_button()

            order_page.fill_date(order_data["date"])
            order_page.select_rental_period()
            order_page.select_scooter_color_black()
            order_page.fill_comment(order_data["comment"])
            order_page.click_order_button()

        with allure.step("Подтвердить заказ"):
            order_page.click_confirm_button()

        with allure.step("Проверить всплывающее окно об успешном заказе"):
            assert order_page.is_order_success(), "Order was not successful"

    @allure.title("Заказ через кнопку снизу")
    @allure.description("Позитивный сценарий заказа через кнопку 'Заказать' внизу страницы")
    @pytest.mark.parametrize('order_data', [order_data_set_1])
    def test_order_from_bottom_button(self, driver, order_data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        with allure.step("Нажать кнопку 'Заказать' внизу страницы"):
            main_page.click_bottom_order_button()

        with allure.step("Заполнить форму заказа"):
            order_page.fill_name(order_data["name"])
            order_page.fill_surname(order_data["surname"])
            order_page.fill_address(order_data["address"])
            order_page.select_metro_station()
            order_page.fill_phone(order_data["phone"])
            order_page.click_next_button()

            order_page.fill_date(order_data["date"])
            order_page.select_rental_period()
            order_page.select_scooter_color_grey()
            order_page.fill_comment(order_data["comment"])
            order_page.click_order_button()

        with allure.step("Подтвердить заказ"):
            order_page.click_confirm_button()

        with allure.step("Проверить всплывающее окно об успешном заказе"):
            assert order_page.is_order_success(), "Order was not successful"


@allure.feature("Переходы по логотипам")
class TestLogoNavigation:

    @allure.title("Переход по логотипу Самоката")
    @allure.description("Проверка, что при нажатии на логотип Самоката попадаем на главную страницу")
    def test_scooter_logo_redirects_to_home(self, driver):
        main_page = MainPage(driver)

        with allure.step("Нажать на логотип Самоката"):
            main_page.click_scooter_logo()

        with allure.step("Проверить URL главной страницы"):
            assert main_page.get_current_url() == "https://qa-scooter.praktikum-services.ru/"

    @allure.title("Переход по логотипу Яндекса")
    @allure.description("Проверка, что при нажатии на логотип Яндекса открывается Дзен в новом окне")
    def test_yandex_logo_opens_dzen_in_new_window(self, driver):
        main_page = MainPage(driver)

        with allure.step("Нажать на логотип Яндекса"):
            main_page.click_yandex_logo()

        with allure.step("Переключиться на новое окно"):
            WebDriverWait(driver, 10).until(lambda d: len(d.window_handles) > 1)
            driver.switch_to.window(driver.window_handles[-1])
            WebDriverWait(driver, 10).until(lambda d: "dzen.ru" in d.current_url.lower())

        with allure.step("Проверить URL страницы Дзена"):
            assert "dzen.ru" in driver.current_url.lower()
