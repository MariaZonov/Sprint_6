import pytest
import allure

from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators.main_page_locators import MainPageLocators
from data import MAIN_PAGE_URL, ORDER_DATA


class TestOrderPage:
    @allure.title("Успешное оформление заказа: {param_id}")
    @pytest.mark.parametrize("order_button, order_data", [
        (MainPageLocators.ORDER_BUTTON_TOP, ORDER_DATA[0]),
        (MainPageLocators.ORDER_BUTTON_BOTTOM, ORDER_DATA[1])
    ], ids=["Верхняя кнопка", "Нижняя кнопка"])
    def test_successful_order(self, driver, order_button, order_data):
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE_URL)
        main_page.accept_cookies()
        main_page.click_order_button(order_button)

        order_page = OrderPage(driver)
        order_page.input_first_name(order_data["first_name"])
        order_page.input_last_name(order_data["last_name"])
        order_page.input_address(order_data["address"])
        order_page.select_metro_station(order_data["station"])
        order_page.input_phone(order_data["phone"])
        order_page.click_next_button()

        order_page.input_delivery_date(order_data["delivery_date"])
        order_page.select_rental_period(order_data["period"])
        order_page.select_color(order_data["color"])
        order_page.input_comment(order_data["comment"])
        order_page.click_order_button()
        order_page.confirm_order()

        actual_message = order_page.get_success_message()
        expected_message = "Заказ оформлен"
        assert expected_message in actual_message