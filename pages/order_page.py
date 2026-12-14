from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators


class OrderPage(BasePage):

    def click(self, locator):
        element = self.wait_for_visible(locator)
        element.click()

    def fill_customer_form(self, customer):
        self.set_text(OrderPageLocators.NAME_INPUT, customer['name'])
        self.set_text(OrderPageLocators.SURNAME_INPUT, customer['last_name'])
        self.set_text(OrderPageLocators.ADDRESS_INPUT, customer['address'])
        self.choose_metro_station(customer['metro'])
        self.set_text(OrderPageLocators.PHONE_INPUT, customer['phone'])
        self.click(OrderPageLocators.NEXT_BUTTON)

    def choose_metro_station(self, station):
        input_field = self.wait_for_visible(OrderPageLocators.METRO_INPUT)
        locator = (OrderPageLocators.METRO_STATION[0],
                   OrderPageLocators.METRO_STATION[1].format(station))
        last_error = None
        for attempt in range(5):
            input_field.click()
            input_field.clear()
            input_field.send_keys(station)
            try:
                option = WebDriverWait(self.driver, 5).until(
                    EC.visibility_of_element_located(locator))
                option.click()
                return
            except TimeoutException as error:
                last_error = error
        raise last_error

    def fill_rent_form(self, rent):
        date_input = self.wait_for_visible(OrderPageLocators.DATE_INPUT)
        date_input.send_keys(rent['date'])
        date_input.send_keys(Keys.ESCAPE)
        self.choose_rent_period(rent['days'])
        if rent.get('color') == 'black':
            self.click(OrderPageLocators.BLACK_CHECKBOX)
        elif rent.get('color') == 'grey':
            self.click(OrderPageLocators.GREY_CHECKBOX)
        self.set_text(OrderPageLocators.COMMENT_INPUT, rent.get('comment', ''))

    def choose_rent_period(self, period):
        self.click(OrderPageLocators.RENT_PERIOD_DROPDOWN)
        locator = (OrderPageLocators.RENT_PERIOD_OPTION[0],
                   OrderPageLocators.RENT_PERIOD_OPTION[1].format(period))
        option = self.wait_for_visible(locator)
        option.click()

    def submit_order(self):
        self.click(OrderPageLocators.ORDER_BUTTON)
        self.wait_for_visible(OrderPageLocators.CONFIRM_POPUP_TITLE)
        self.click(OrderPageLocators.YES_BUTTON)

    def confirm_order(self):
        self.submit_order()
        return self.get_success_header()

    def get_success_header(self):
        return self.wait_for_visible(
            OrderPageLocators.SUCCESS_POPUP_TITLE).text

    def get_success_popup_title(self):
        return self.get_success_header()

    def close_success_popup(self):
        self.click(OrderPageLocators.SUCCESS_MODAL_CLOSE_BUTTON)