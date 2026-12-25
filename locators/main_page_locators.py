from selenium.webdriver.common.by import By


class MainPageLocators:
    ORDER_BUTTON_TOP = (By.XPATH, "//div[@class='Header_Nav__AGCXC']//button[text()='Заказать']")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//div[@class='Home_FinishButton__1_cWm']//button[text()='Заказать']")
    SCOOTER_LOGO = (By.CLASS_NAME, "Header_LogoScooter__3lsAR")
    YANDEX_LOGO = (By.CLASS_NAME, "Header_LogoYandex__3TSOI")
    COOKIE_BUTTON = (By.CLASS_NAME, "App_CookieButton__3cvqF")
    FAQ_SECTION = (By.XPATH, "//div[@class='Home_SubHeader__zwi_E' and text()='Вопросы о важном']")

    @staticmethod
    def get_question_locator(index):
        heading_id = f"accordion__heading-{index}"
        return (By.ID, heading_id)

    @staticmethod
    def get_answer_locator(index):
        panel_id = f"accordion__panel-{index}"
        return (By.ID, panel_id)