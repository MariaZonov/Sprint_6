import allure

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    @allure.step("Принять cookies")
    def accept_cookies(self):
        self.click_element(MainPageLocators.COOKIE_BUTTON)

    @allure.step("Нажать кнопку «Заказать»")
    def click_order_button(self, locator):
        self.scroll_to_element(locator)
        self.click_element(locator)

    def select_order_button(self, position):
        if position == "top":
            self.click_top_order_button()
        elif position == "bottom":
            self.click_bottom_order_button()
        else:
            raise ValueError(f"Неизвестная позиция кнопки: {position}")

    def click_bottom_order_button(self):
        self.click_order_button(MainPageLocators.ORDER_BUTTON_BOTTOM)

    def click_top_order_button(self):
        self.click_order_button(MainPageLocators.ORDER_BUTTON_TOP)

    @allure.step("Прокрутить страницу до раздела FAQ")
    def scroll_to_faq_section(self):
        self.scroll_to_element(MainPageLocators.FAQ_SECTION)

    @allure.step("Нажать на вопрос с индексом {index}")
    def click_question(self, index):
        question_locator = MainPageLocators.get_question_locator(index)
        self.scroll_to_element(question_locator)
        self.click_element(question_locator)

    @allure.step("Получить текст ответа на вопрос с индексом {index}")
    def get_answer_text(self, index):
        answer_locator = MainPageLocators.get_answer_locator(index)
        return self.get_text(answer_locator)

    @allure.step("Нажать на логотип Самоката")
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)

    @allure.step("Нажать на логотип Яндекса")
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)
