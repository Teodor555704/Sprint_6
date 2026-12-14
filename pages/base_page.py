import allure

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:

    TIMEOUT = 10

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, self.TIMEOUT)

    @allure.step('Получаем WebDriverWait с таймаутом {timeout} секунд')
    def get_wait(self, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout)

    @allure.step('Открываем страницу {url}')
    def open_page(self, url):
        self.driver.get(url)

    @allure.step('Получаем текущий URL')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Ждём, пока откроется URL: {url}')
    def wait_for_url(self, url):
        self.wait.until(EC.url_to_be(url))

    @allure.step('Ждём, пока в URL появится {url_part}')
    def wait_for_url_contains(self, url_part):
        self.wait.until(EC.url_contains(url_part))

    @allure.step('Подставляем {value} в шаблон локатора')
    def format_locator(self, locator, value):
        return (locator[0], locator[1].format(value))

    @allure.step('Ищем элемент по локатору')
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step('Считываем текст элемента')
    def get_text(self, locator):
        return self.wait_for_visible(locator).text

    @allure.step('Кликаем по элементу')
    def click_element(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    @allure.step('Кликаем по элементу через JavaScript')
    def click_via_js(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script('arguments[0].click();', element)

    @allure.step('Прокручиваем страницу к элементу и кликаем по нему')
    def scroll_and_click(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script(
            'arguments[0].scrollIntoView({block: "center"});', element
        )
        self.click_element(locator)

    @allure.step('Вводим текст в поле')
    def set_text(self, locator, text):
        element = self.wait.until(EC.presence_of_element_located(locator))
        element.clear()
        element.send_keys(text)
        return element

    @allure.step('Ждём видимости элемента')
    def wait_for_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step('Ждём, пока элемент исчезнет')
    def wait_for_invisible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    @allure.step('Переключаемся на новую вкладку')
    def switch_to_new_tab(self):
        original = self.driver.current_window_handle
        self.wait.until(lambda d: len(d.window_handles) > 1)
        for handle in self.driver.window_handles:
            if handle != original:
                self.driver.switch_to.window(handle)