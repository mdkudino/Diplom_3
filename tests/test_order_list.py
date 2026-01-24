import allure
from pages.main_page import MainPage
from pages.orders_page import OrderListPage
from test_data import FEED_URL

class TestOrderList:

    @allure.title("Переход по клику на «Лента заказов»")
    def test_feed_open_from_main(self, driver):
        main_page = MainPage(driver)
        feed_page = OrderListPage(driver)

        main_page.go_to_orders_page()
        feed_page.wait_for_load_orders_page()
        assert feed_page.get_element(feed_page.orders_feed_label).is_displayed()

    @allure.title("При создании нового заказа увеличиваются счетчики 'за всё время' и 'за сегодня'")
    def test_counters_increase_after_new_order(self, driver, user):
        main_page = MainPage(driver)
        feed_page = OrderListPage(driver)

        # перед заказом — идём в ленту и читаем счётчики
        driver.get(FEED_URL)
        feed_page.wait_for_load_orders_page()
        before_all = feed_page.get_done_all_time()
        before_today = feed_page.get_done_today()

        # создаём заказ в конструкторе
        main_page.go_to_constructor()
        main_page.wait_for_load_page()
        main_page.add_first_ingredient_to_order()
        order_number = main_page.place_order_and_get_number()

        # снова лента — счётчики должны вырасти
        driver.get(FEED_URL)
        feed_page.wait_for_load_orders_page()
        after_all = feed_page.get_done_all_time()
        after_today = feed_page.get_done_today()

        assert after_all > before_all
        assert after_today > before_today

    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_order_number_appears_in_work(self, driver, user):
        main_page = MainPage(driver)
        feed_page = OrderListPage(driver)

        main_page.wait_for_load_page()
        main_page.add_first_ingredient_to_order()
        order_number = main_page.place_order_and_get_number()

        driver.get(FEED_URL)
        feed_page.wait_for_load_orders_page()

        in_work_numbers = feed_page.wait_order_number_in_work(order_number, timeout=60)
        assert order_number in in_work_numbers
