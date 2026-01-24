import allure
from pages.main_page import MainPage
from pages.orders_page import OrderListPage
from selenium.webdriver.support.ui import WebDriverWait

class TestConstructor:

    @allure.title("Переход по клику на «Конструктор»")
    def test_constructor_click_from_order_page_success(self, driver):
        main_page = MainPage(driver)
        feed_page = OrderListPage(driver)

        main_page.go_to_orders_page()
        feed_page.wait_for_load_orders_page()

        feed_page.go_to_constructor_page()
        main_page.wait_for_load_page()

        assert "Соберите бургер" in main_page.get_element(main_page.make_burger_label).text

    @allure.title("Если кликнуть на ингредиент, появится всплывающее окно с деталями")
    def test_ingredient_details_modal_opens(self, driver):
        main_page = MainPage(driver)
        main_page.wait_for_load_page()

        main_page.open_first_ingredient_details()
        assert main_page.get_element(main_page.ingredient_modal_title).is_displayed()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_ingredient_details_modal_closes(self, driver):
        main_page = MainPage(driver)
        main_page.wait_for_load_page()

        main_page.open_first_ingredient_details()
        main_page.close_ingredient_modal()

        assert main_page.is_page_in_focus()

    def test_ingredient_counter_increases_after_add(self, driver):
        main_page = MainPage(driver)
        main_page.wait_for_load_page()

        before = main_page.get_first_ingredient_count()
        main_page.add_first_ingredient_to_order()

        WebDriverWait(driver, 10).until(lambda d: main_page.get_first_ingredient_count() > before)
        assert main_page.get_first_ingredient_count() > before

