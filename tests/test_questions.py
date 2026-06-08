import pytest
import allure
from pages.questions_page import QuestionsPage

@allure.feature("Выпадающий список 'Вопросы о важном'")
class TestQuestionsDropDown:

    @allure.title("Проверка разворачивания вопроса: {question}")
    @allure.description("Проверка, что при нажатии на стрелочку открывается соответствующий текст")
    @pytest.mark.parametrize('question, answer', [
        ("Сколько это стоит? И как оплатить?", "400 рублей"),
        ("Хочу сразу несколько самокатов! Так можно?", "один заказ — один самокат"),
        ("Как рассчитывается время аренды?", "Отсчёт времени аренды начинается с момента"),
        ("Можно ли заказать самокат прямо на сегодня?", "Только начиная с завтрашнего дня"),
        ("Можно ли продлить заказ или вернуть самокат раньше?", "1010"),
        ("Вы привозите зарядку вместе с самокатом?", "полной зарядкой"),
        ("Можно ли отменить заказ?", "пока самокат не привезли"),
        ("Я жизу за МКАДом, привезёте?", "Всем самокатов")
    ])
    def test_question_opens_correct_answer(self, driver, question, answer):
        with allure.step(f"Открываем страницу и кликаем на вопрос: {question}"):
            driver.get("https://qa-scooter.praktikum-services.ru/")
            questions_page = QuestionsPage(driver)
            questions_page.click_question_by_text(question)

        with allure.step(f"Проверяем, что отображается ответ: {answer}"):
            assert questions_page.is_answer_displayed(answer), f"Answer for question '{question}' was not displayed"
