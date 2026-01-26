import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
from selenium.common.exceptions import NoSuchElementException

from pages.base_page import BasePage


class OrderListPage(BasePage):

    orders_feed_label = (By.XPATH, ".//h1[contains(text(),'Лента заказов')]")
    done_all_time = (
        By.XPATH,
        ".//p[contains(text(),'Выполнено за') and contains(text(),'все время')]/following-sibling::p"
    )
    done_today = (
        By.XPATH,
        ".//p[contains(text(),'Выполнено за') and contains(text(),'сегодня')]/following-sibling::p"
    )
    
    in_work_numbers = (
        By.XPATH,
        ".//ul[contains(@class, 'OrderFeed_orderListReady')]/li"
    )

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Ждём загрузки Ленты заказов")
    def wait_for_load_orders_page(self):
        self.wait_for_url_contains("feed")
        self.wait_for_element_visible(self.orders_feed_label)

    @allure.step("Проверяем, видно ли (в фокусе) заголовок")
    def is_page_in_focus(self):
        return self.is_element_visible(self.orders_feed_label)

    @allure.step("Считываем 'Выполнено за все время'")
    def get_done_all_time(self) -> int:
        return int(self.get_element(self.done_all_time).text.strip())

    @allure.step("Считываем 'Выполнено за сегодня'")
    def get_done_today(self) -> int:
        return int(self.get_element(self.done_today).text.strip())

    @allure.step("Получаем список номеров заказов в блоке 'В работе'")
    def get_in_work_order_numbers(self) -> list[str]:

        def _condition(d):
            try:
                elements = self.driver.find_elements(*self.in_work_numbers)
                nums = [el.text.strip() for el in elements if el.text and el.text.strip()]
                digits = [int(num) for num in nums if num.isdigit()]
                return len(digits) > 0 
            except (StaleElementReferenceException, NoSuchElementException):
                return False
            
        WebDriverWait(self.driver, 15).until(_condition)
        elements = self.driver.find_elements(*self.in_work_numbers)
        return [int(el.text.strip()) for el in elements if el.text and el.text.strip()]

    @allure.step("Ждём, что 'Выполнено за все время' увеличится")
    def wait_done_all_time_increases(self, before_value: int, timeout: int = 30):
        WebDriverWait(self.driver, timeout).until(
            lambda d: self.get_done_all_time() > before_value
        )

    @allure.step("Ждём, что 'Выполнено за сегодня' увеличится")
    def wait_done_today_increases(self, before_value: int, timeout: int = 30):
        WebDriverWait(self.driver, timeout).until(
            lambda d: self.get_done_today() > before_value
        )
