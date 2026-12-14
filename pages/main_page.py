import allure

from selenium.webdriver.support import expected_conditions as EC

from urls import Urls
from locators.base_page_locators import BasePageLocators
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Открываем главную страницу сервиса')
    def open_main_page(self):
        self.open_page(Urls.BASE_URL)
        self.accept_cookies()

    @allure.step('Принимаем куки')
    def accept_cookies(self):
        element = self.wait.until(
            EC.presence_of_element_located(MainPageLocators.COOKIE_ACCEPT_BUTTON))
        if element.is_displayed():
            self.click_element(MainPageLocators.COOKIE_ACCEPT_BUTTON)

    @allure.step('Нажимаем кнопку «Заказать» — точка входа: {entry_point}')
    def click_order_button(self, entry_point):
        buttons = {
            'top': MainPageLocators.ORDER_BUTTON_TOP,
            'bottom': MainPageLocators.ORDER_BUTTON_BOTTOM
        }
        self.scroll_and_click(buttons[entry_point])

    @allure.step('Нажимаем на вопрос №{number} в разделе «Вопросы о важном»')
    def click_faq_question(self, number):
        self.click_via_js(
            self.format_locator(MainPageLocators.FAQ_QUESTION, number))

    @allure.step('Считываем текст ответа на вопрос №{number}')
    def get_faq_answer_text(self, number):
        return self.get_text(
            self.format_locator(MainPageLocators.FAQ_ANSWER, number))

    @allure.step('Кликаем по логотипу «Самокат»')
    def click_scooter_logo(self):
        self.click_element(BasePageLocators.SCOOTER_LOGO)

    @allure.step('Кликаем по логотипу Яндекса')
    def click_yandex_logo(self):
        self.click_element(BasePageLocators.YANDEX_LOGO)