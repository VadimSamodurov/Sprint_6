
import pytest
import allure
from pages.questions_page import QuestionsPage
from data import QUESTIONS_DATA

@allure.feature("Выпадающий список 'Вопросы о важном'")
class TestQuestionsDropDown:

    @allure.title("Проверка разворачивания вопроса: {question}")
    @allure.description("Проверка, что при нажатии на стрелочку открывается соответствующий текст")
    @pytest.mark.parametrize('question, answer', QUESTIONS_DATA)
    def test_question_opens_correct_answer(self, driver, question, answer):
        questions_page = QuestionsPage(driver)

        with allure.step(f"Открываем страницу и кликаем на вопрос: {question}"):
            questions_page.open_scooter_page()
            questions_page.click_question_by_text(question)

        with allure.step(f"Проверяем, что отображается ответ: {answer}"):
            assert questions_page.is_answer_displayed(answer), f"Answer for question '{question}' was not displayed"
