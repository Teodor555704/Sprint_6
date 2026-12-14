from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопка принятия куки в баннере
    COOKIE_ACCEPT_BUTTON = (By.XPATH, "//button[starts-with(@class, 'App_CookieButton')]")

    # Кнопки заказа на главной странице
    ORDER_BUTTON_TOP = (By.XPATH, "(.//button[text()='Заказать'])[1]")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "(.//button[text()='Заказать'])[2]")

    # Аккордеон «Вопросы о важном»: вопрос №{N} и его ответ
    FAQ_QUESTION = (By.XPATH, "//div[@id='accordion__heading-{}']")
    FAQ_ANSWER = (By.XPATH, "//div[@id='accordion__panel-{}']/p")