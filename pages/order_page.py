import allure
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators


class OrderPage(BasePage):
    @allure.step("Ввести имя: {first_name}")
    def input_first_name(self, first_name):
        self.input_text(OrderPageLocators.FIRST_NAME_INPUT, first_name)
    @allure.step("Ввести фамилию: {last_name}")
    def input_last_name(self, last_name):
        self.input_text(OrderPageLocators.LAST_NAME_INPUT, last_name)

    @allure.step("Ввести адрес: {address}")
    def input_address(self, address):
        self.input_text(OrderPageLocators.ADDRESS_INPUT, address)

    @allure.step("Ввести телефон: {phone}")
    def input_phone(self, phone):
        self.input_text(OrderPageLocators.PHONE_INPUT, phone)

    @allure.step("Выбрать станцию метро: {station}")
    def select_metro_station(self, station):
        self.click_element(OrderPageLocators.METRO_INPUT)
        station_locator = OrderPageLocators.get_metro_station_locator(station)
        self.click_element(station_locator)

    @allure.step("Нажать кнопку «Далее»")
    def click_next_button(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Ввести дату доставки: {delivery_date}")
    def input_delivery_date(self, delivery_date):
        self.input_text(OrderPageLocators.DELIVERY_DATE_INPUT, delivery_date)
        date_element = self.find_element(OrderPageLocators.DELIVERY_DATE_INPUT)
        date_element.send_keys(Keys.ENTER)

    @allure.step("Выбрать срок аренды: {period}")
    def select_rental_period(self, period):
        self.click_element(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        period_locator = OrderPageLocators.get_rental_period_locator(period)
        self.click_element(period_locator)

    @allure.step("Выбрать цвет самоката: {color}")
    def select_color(self, color):
        if color == "black":
            self.click_element(OrderPageLocators.BLACK_COLOR_CHECKBOX)
        elif color == "grey":
            self.click_element(OrderPageLocators.GREY_COLOR_CHECKBOX)
        else:
            raise ValueError(f"Неизвестный цвет: {color}")

    @allure.step("Ввести комментарий: {comment}")
    def input_comment(self, comment):
        self.input_text(OrderPageLocators.COMMENT_INPUT, comment)

    @allure.step("Нажать кнопку «Заказать»")
    def click_order_button(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON)

    @allure.step("Подтвердить заказ")
    def confirm_order(self):
        self.click_element(OrderPageLocators.CONFIRM_ORDER_BUTTON)

    @allure.step("Получить сообщение об успешном оформлении заказа")
    def get_success_message(self):
        return self.get_text(OrderPageLocators.SUCCESS_MESSAGE)