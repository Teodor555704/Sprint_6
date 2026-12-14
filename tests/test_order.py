import allure
import pytest

from data import Urls, ORDER_1, RENT_1, ORDER_2, RENT_2, SUCCESS_POPUP_TITLE
from pages.main_page import MainPage
from pages.order_page import OrderPage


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

        # --- ОТЛАДКА: куда мы попали после клика ---
        print('URL после клика:', main_page.get_current_url())

        order_page.fill_customer_form(customer)
        order_page.fill_rent_form(rent)
        order_page.confirm_order()

        # --- ОТЛАДКА: что показывает окно успеха ---
        popup_title = order_page.get_success_popup_title()
        print('Заголовок окна успеха:', popup_title)

        assert SUCCESS_POPUP_TITLE in popup_title

        order_page.close_success_popup()
        main_page.click_scooter_logo()
        assert main_page.get_current_url() == Urls.BASE_URL

        main_page.click_yandex_logo()
        main_page.switch_to_new_tab()
        main_page.wait_for_url('dzen.ru')
        assert 'dzen.ru' in main_page.get_current_url()
