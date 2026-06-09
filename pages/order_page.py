
import allure
from pages.base_page import BasePage


class OrderPage(BasePage):
    @allure.step("Заполнить поле Имя: {name}")
    def fill_name(self, name):
        element = self.find_element("input[placeholder='* Имя']")
        self.fill_field(element, name)

    @allure.step("Заполнить поле Фамилия: {surname}")
    def fill_surname(self, surname):
        element = self.find_element("input[placeholder='* Фамилия']")
        self.fill_field(element, surname)

    @allure.step("Заполнить поле Адрес: {address}")
    def fill_address(self, address):
        element = self.find_element("input[placeholder='* Адрес: куда привезти заказ']")
        self.fill_field(element, address)

    @allure.step("Выбрать станцию метро Сокольники")
    def select_metro_station(self):
        element = self.find_element(".select-search__input")
        self.click(element)
        element.send_keys("Сокольники")
        metro_option = self.wait_for_element_clickable(".select-search__options .select-search__option")
        self.click(metro_option)

    @allure.step("Заполнить поле Телефон: {phone}")
    def fill_phone(self, phone):
        element = self.find_element("input[placeholder='* Телефон: на него позвонит курьер']")
        self.fill_field(element, phone)

    @allure.step("Нажать кнопку 'Далее'")
    def click_next_button(self):
        element = self.find_element(".Order_NextButton__1_rCA .Button_Middle__1CSJM")
        self.click(element)

    @allure.step("Заполнить поле даты: {date}")
    def fill_date(self, date):
        element = self.find_element("input[placeholder='* Когда привезти самокат']")
        self.fill_field_and_enter(element, date)

    @allure.step("Выбрать срок аренды")
    def select_rental_period(self):
        element = self.find_element(".Dropdown-control")
        self.click(element)
        option = self.wait_for_element_clickable(".Dropdown-menu .Dropdown-option")
        self.click(option)

    @allure.step("Выбрать цвет самоката: черный")
    def select_scooter_color_black(self):
        element = self.wait_for_element_visible("#black")
        self.click(element)

    @allure.step("Выбрать цвет самоката: серый")
    def select_scooter_color_grey(self):
        element = self.wait_for_element_visible("#grey")
        self.click(element)

    @allure.step("Заполнить поле комментария: {comment}")
    def fill_comment(self, comment):
        element = self.find_element("input[placeholder='Комментарий для курьера']")
        self.fill_field(element, comment)

    @allure.step("Нажать кнопку 'Заказать'")
    def click_order_button(self):
        element = self.find_element(".Order_Buttons__1xGrp .Button_Middle__1CSJM:not(.Button_Inverted__3IF-i)")
        self.click(element)

    @allure.step("Подтвердить заказ в модальном окне")
    def click_confirm_button(self):
        element = self.wait_for_element_clickable(".Order_Modal__YZ-d3 .Button_Middle__1CSJM:not(.Button_Inverted__3IF-i)", time=10)
        self.click(element)

    @allure.step("Проверить что заказ успешно создан")
    def is_order_success(self):
        element = self.wait_for_element_visible(".Order_ModalHeader__3FDaJ", time=15)
        return "Заказ оформлен" in element.text
