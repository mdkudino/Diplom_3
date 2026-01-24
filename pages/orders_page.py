import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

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

    # блок статусов (справа)
    status_box = (By.CSS_SELECTOR, "div.OrderFeed_orderStatusBox__1d4q2")

    # список "В работе" (внутри status_box)
    in_work_numbers = (
        By.CSS_SELECTOR,
        "div.OrderFeed_orderStatusBox__1d4q2 ul:nth-child(4) p.text.text_type_digits-default"
    )

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Ждём загрузки Ленты заказов")
    def wait_for_load_orders_page(self):
        self.wait_for_url_contains("feed")
        self.wait_for_element_visible(self.orders_feed_label)

    @allure.step("Считываем 'Выполнено за все время'")
    def get_done_all_time(self) -> int:
        return int(self.get_element(self.done_all_time).text.strip())

    @allure.step("Считываем 'Выполнено за сегодня'")
    def get_done_today(self) -> int:
        return int(self.get_element(self.done_today).text.strip())

    @allure.step("Получаем список номеров заказов в блоке 'В работе'")
    def get_in_work_order_numbers(self) -> list[str]:
        WebDriverWait(self.driver, 15).until(EC.presence_of_element_located(self.status_box))
        elements = self.driver.find_elements(*self.in_work_numbers)
        return [el.text.strip() for el in elements if el.text and el.text.strip()]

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

    @allure.step("Ждём, что номер заказа появится в 'В работе'")
    def wait_order_number_in_work(self, order_number: str, timeout: int = 60) -> list[str]:
        def _condition(d):
            numbers = self.get_in_work_order_numbers()
            return numbers if order_number in numbers else False

        return WebDriverWait(self.driver, timeout, poll_frequency=0.5).until(_condition)
