import allure
from pages.main_page import MainPage
from pages.orders_page import OrderListPage

class TestConstructor:

    @allure.title("Переход по клику на «Конструктор»")
    def test_constructor_click_from_order_page_success(self, driver):
        main_page = MainPage(driver)
        feed_page = OrderListPage(driver)

        main_page.go_to_orders_page()
        feed_page.wait_for_load_orders_page()

        main_page.go_to_constructor()
        main_page.wait_for_load_page()

        assert main_page.is_page_in_focus()

    @allure.title("Если кликнуть на ингредиент, появится всплывающее окно с деталями")
    def test_ingredient_details_modal_opens(self, driver):
        main_page = MainPage(driver)
        main_page.wait_for_load_page()

        main_page.open_first_ingredient_details()
        assert main_page.is_ingredient_modal_opened()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_ingredient_details_modal_closes(self, driver):
        main_page = MainPage(driver)
        main_page.wait_for_load_page()

        main_page.open_first_ingredient_details()
        main_page.close_modal()

        assert main_page.is_page_in_focus()

    @allure.title("При добавлении ингредиента в заказ счётчик этого ингредиента увеличивается")
    def test_ingredient_counter_increases_after_add(self, driver):
        main_page = MainPage(driver)
        main_page.wait_for_load_page()

        before = main_page.get_first_ingredient_count()
        main_page.add_first_ingredient_to_order()

        assert main_page.get_first_ingredient_count() > before

