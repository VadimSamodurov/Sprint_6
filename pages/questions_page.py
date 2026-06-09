
import allure
from pages.base_page import BasePage
from data import BASE_URL


class QuestionsPage(BasePage):
    @allure.step("Скроллить к секции вопросов")
    def scroll_to_questions(self):
        element = self.wait_for_element_visible(".Home_FAQ__3uVm4")
        self.scroll_to_element(element)

    @allure.step("Кликнуть на вопрос с текстом: {question_text}")
    def click_question_by_text(self, question_text):
        self.scroll_to_questions()
        locator = f"//div[contains(@class, 'accordion__heading')]//div[contains(@class, 'accordion__button') and contains(text(), '{question_text}')]"
        element = self.find_element_by_xpath(locator, time=15)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Проверить что ответ отображается: {answer_text}")
    def is_answer_displayed(self, answer_text):
        locator = f"//div[contains(@class, 'accordion__panel')]//p[contains(text(), '{answer_text}')]"
        element = self.wait_for_element_visible_by_xpath(locator, time=10)
        return element.is_displayed()

    @allure.step("Открыть страницу Самоката")
    def open_scooter_page(self):
        self.go_to_url(BASE_URL)
