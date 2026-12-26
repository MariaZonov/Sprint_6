from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открыть страницу {url}")
    def open(self, url):
        self.driver.get(url)

    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    def click_element(self, locator, timeout=10):
        element = WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
        element.click()

    def input_text(self, locator, text, timeout=10):
        element = self.find_element(locator, timeout)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator, timeout=10):
        return self.find_element(locator, timeout).text

    def scroll_to_element(self, locator, timeout=10):
        element = self.find_element(locator, timeout)
        self.driver.execute_script('arguments[0].scrollIntoView({block: "center"});', element)

    @allure.step("Получение текущего URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Получение списка открытых вкладок")
    def get_window_handles(self):
        return self.driver.window_handles

    @allure.step("Переключение на новую вкладку")
    def switch_to_new_window(self, old_handles, timeout = 10):
        WebDriverWait(self.driver, timeout).until(EC.new_window_is_opened(old_handles))
        current_handles = set(self.get_window_handles())
        new_handles = current_handles - set(old_handles)
        new_handle = new_handles.pop()
        self.driver.switch_to.window(new_handle)

    @allure.step("Ожидание перехода на нужный URL")
    def wait_for_url(self, url, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.url_contains(url))