import allure
import logging
import pytest

from urls import Urls
from data import ORDER_1, RENT_1, ORDER_2, RENT_2, SUCCESS_POPUP_TITLE

from pages.main_page import MainPage
from pages.order_page import OrderPage

logger = logging.getLogger(__name__)


@allure.feature('Заказ самоката')
class TestOrderFlow:

    @allure.title('Позитивный сценарий заказа: точка входа — {entry_point}')
    @pytest.mark.parametrize('entry_point, customer, rent', [
        ('top', ORDER_1, RENT_1),
        ('bottom', ORDER_2, RENT_2),
    ])
    def test_order_full_flow(self, driver, entry_point, customer, rent):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open_main_page()
        main_page.click_order_button(entry_point)

        order_page.fill_customer_form(customer)
        order_page.fill_rent_form(rent)
        order_page.confirm_order()

        popup_title = order_page.get_success_popup_title()
        logger.info('Заголовок окна успеха: %s', popup_title)
        assert SUCCESS_POPUP_TITLE in popup_title


@allure.feature('Переходы по логотипам')
class TestLogoRedirects:

    @allure.title('Клик по логотипу «Самокат» возвращает на главную страницу')
    def test_scooter_logo_returns_to_main_page(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_order_button('top')
        main_page.click_scooter_logo()
        main_page.wait_for_url(Urls.BASE_URL)

        assert main_page.get_current_url() == Urls.BASE_URL

    @allure.title('Клик по логотипу Яндекса открывает Дзен в новой вкладке')
    def test_yandex_logo_opens_dzen_in_new_tab(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_yandex_logo()
        main_page.switch_to_new_tab()
        main_page.wait_for_url_contains('dzen.ru')

        assert 'dzen.ru' in main_page.get_current_url()