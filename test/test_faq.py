import pytest
import allure

from pages.main_page import MainPage
from data import Urls, ExpectedTexts


class TestFAQ:
    @allure.title("Проверка ответа на вопрос с индексом {index}")
    @pytest.mark.parametrize("index", range(len(ExpectedTexts.FAQ_ANSWERS)))
    def test_faq_answer(self, driver, index):
        main_page = MainPage(driver)
        main_page.open(Urls.MAIN_PAGE_URL)
        main_page.accept_cookies()
        main_page.scroll_to_faq_section()
        main_page.click_question(index)
        actual_answer = main_page.get_answer_text(index)
        expected_answer = ExpectedTexts.FAQ_ANSWERS[index]
        assert actual_answer == expected_answer