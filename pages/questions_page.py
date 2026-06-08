from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class QuestionsPage:
    def __init__(self, driver):
        self.driver = driver

    def scroll_to_questions(self):
        element = WebDriverWait(self.driver, 10).until(
            expected_conditions.presence_of_element_located((By.CSS_SELECTOR, ".Home_FAQ__3uVm4"))
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    def click_question_by_text(self, question_text):
        self.scroll_to_questions()
        locator = f"//div[contains(@class, 'accordion__heading')]//div[contains(@class, 'accordion__button') and contains(text(), '{question_text}')]"
        element = WebDriverWait(self.driver, 15).until(
            expected_conditions.presence_of_element_located((By.XPATH, locator))
        )
        self.driver.execute_script("arguments[0].click();", element)

    def is_answer_displayed(self, answer_text):
        locator = f"//div[contains(@class, 'accordion__panel')]//p[contains(text(), '{answer_text}')]"
        element = WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located((By.XPATH, locator))
        )
        return element.is_displayed()
