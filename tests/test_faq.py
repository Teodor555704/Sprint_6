import allure
import pytest

from data import FAQ
from pages.main_page import MainPage


@allure.feature('Раздел «Вопросы о важном»')
class TestFAQ:

    @allure.title('Вопрос №{number}: по клику открывается соответствующий текст')
    @pytest.mark.parametrize('number', FAQ.keys())
    def test_faq_answer_opens(self, driver, number):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_faq_question(number)
        actual_text = main_page.get_faq_answer_text(number)
        expected_text = FAQ.get_answer(number)
        assert actual_text == expected_text
