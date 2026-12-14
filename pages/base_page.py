from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:

    TIMEOUT = 10

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, self.TIMEOUT)

    def open_page(self, url):
        self.driver.get(url)

    def get_current_url(self):
        return self.driver.current_url

    def format_locator(self, locator, value):
        return (locator[0], locator[1].format(value))

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def get_text(self, locator):
        return self.wait_for_visible(locator).text

    def click_element(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def click_via_js(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script('arguments[0].click();', element)

    def scroll_and_click(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script(
            'arguments[0].scrollIntoView({block: "center"});', element
        )
        self.click_element(locator)

    def set_text(self, locator, text):
        element = self.wait.until(EC.presence_of_element_located(locator))
        element.clear()
        element.send_keys(text)
        return element

    def wait_for_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_invisible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))