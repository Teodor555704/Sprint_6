from selenium.webdriver.common.by import By


class OrderPageLocators:

    # Форма «Для кого самокат»
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[contains(@placeholder, 'Адрес')]")
    METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    METRO_STATION = (By.XPATH,
                     "//li[contains(@class, 'select-search__row') and "
                     "contains(normalize-space(), '{}')]")
    PHONE_INPUT = (By.XPATH, "//input[contains(@placeholder, 'Телефон')]")
    NEXT_BUTTON = (By.XPATH, "//button[normalize-space()='Далее']")

    # Форма «Про аренду»
    DATE_INPUT = (By.XPATH,
                  "//input[contains(@placeholder, 'Когда привезти самокат')]")
    RENT_PERIOD_DROPDOWN = (By.XPATH, "//div[contains(@class, 'Dropdown-root')]")
    RENT_PERIOD_OPTION = (By.XPATH,
                          "//div[contains(@class, 'Dropdown-option') and "
                          "normalize-space()='{}']")
    BLACK_CHECKBOX = (By.XPATH,
                      "//label[contains(@class, 'Checkbox_Label') and "
                      "contains(normalize-space(), 'чёрный жемчуг')]")
    GREY_CHECKBOX = (By.XPATH,
                     "//label[contains(@class, 'Checkbox_Label') and "
                     "contains(normalize-space(), 'серая безысходность')]")
    COMMENT_INPUT = (By.XPATH,
                     "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH,
                    "//button[contains(@class, 'Button_Middle') and "
                    "normalize-space()='Заказать']")

    # Всплывающие окна
    CONFIRM_POPUP_TITLE = (By.XPATH, "//div[text()='Хотите оформить заказ?']")
    YES_BUTTON = (By.XPATH, "//button[normalize-space()='Да']")
    SUCCESS_MODAL = (By.XPATH, "//div[starts-with(@class, 'Order_Modal')]")
    SUCCESS_POPUP_TITLE = (By.XPATH,
                           "//div[contains(@class, 'Order_ModalHeader')]")
    SUCCESS_MODAL_CLOSE_BUTTON = (By.XPATH,
                                  "//button[contains(@class, 'Button_Middle') "
                                  "and normalize-space()='Посмотреть статус']")