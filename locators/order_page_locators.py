from selenium.webdriver.common.by import By

class OrderPageLocators:
    FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Имя']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.CSS_SELECTOR, "input[placeholder= '* Адрес: куда привезти заказ']")
    PHONE_INPUT = (By.CSS_SELECTOR, "input[placeholder= '* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    METRO_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Станция метро']")

    @staticmethod
    def get_metro_station_locator(station):
        return (By.XPATH, f"//button[.//div[text()='{station}']]")

    DELIVERY_DATE_INPUT = (By.CSS_SELECTOR, "input[placeholder='* Когда привезти самокат']")
    BLACK_COLOR_CHECKBOX = (By.ID, "black")
    GREY_COLOR_CHECKBOX = (By.ID, "grey")
    RENTAL_PERIOD_DROPDOWN = (By.CLASS_NAME, "Dropdown-control")
    @staticmethod
    def get_rental_period_locator(period):
        return (By.XPATH, f"//div[@class='Dropdown-option' and text()='{period}']")

    COMMENT_INPUT = (By.CSS_SELECTOR, "input[placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH,"//div[@class='Order_Buttons__1xGrp']//button[text()='Заказать']")
    CONFIRM_ORDER_BUTTON = (By.XPATH, "//button[text()='Да']")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "Order_ModalHeader__3FDaJ")