import allure

from pages.main_page import MainPage
from data import Urls


class TestMainPage:
    @allure.title("Проверка перехода на главную страницу по логотипу Самоката")
    def test_scooter_logo(self, driver):
        main_page = MainPage(driver)
        main_page.open(Urls.MAIN_PAGE_URL)
        main_page.accept_cookies()
        main_page.click_bottom_order_button()
        main_page.click_scooter_logo()

        actual_url = main_page.get_current_url()
        expected_url = Urls.MAIN_PAGE_URL
        assert actual_url == expected_url

    @allure.title("Проверка перехода на сайт Яндекса в новой вкладке")
    def test_yandex_logo(self, driver):
        main_page = MainPage(driver)
        main_page.open(Urls.MAIN_PAGE_URL)
        main_page.accept_cookies()
        old_handles = main_page.get_window_handles()
        main_page.click_yandex_logo()
        main_page.switch_to_new_window(old_handles)
        main_page.wait_for_url(Urls.YANDEX_URL, timeout=30)
        expected_url = Urls.YANDEX_URL
        actual_url = main_page.get_current_url()
        assert actual_url.startswith(expected_url)
