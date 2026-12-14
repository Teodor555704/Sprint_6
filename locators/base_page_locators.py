from selenium.webdriver.common.by import By


class BasePageLocators:
    SCOOTER_LOGO = (By.XPATH, ".//a[@href='/']")
    YANDEX_LOGO = (By.XPATH, ".//a[@href='//yandex.ru']")
    COOKIE_ACCEPT_BUTTON = (By.ID, 'rcc-confirm-button')
