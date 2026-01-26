from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
from test_data import MAIN_URL

class MainPage(BasePage):
    constructor_button = (By.XPATH, ".//p[normalize-space()='Конструктор']/parent::*")
    order_list_button = (By.XPATH, ".//p[contains(normalize-space(),'Лента')]/parent::*")
    make_burger_label = (By.XPATH, ".//h1[contains(text(),'Соберите бургер')]")
    first_ingredient = (By.XPATH, "(//a[contains(@class,'BurgerIngredient_ingredient')])[1]")
    first_ingredient_counter = (
        By.XPATH,
        "((//a[contains(@class,'BurgerIngredient_ingredient')])[1]"
        "//p[contains(@class,'counter_counter__num')])[1]"
    )
    ingredient_modal_title = (By.XPATH, ".//h2[normalize-space()='Детали ингредиента']")
    modal_close_button = (By.XPATH, ".//button[contains(@class,'Modal_modal__close')]")
    constructor_drop_area = (By.XPATH, "//section[contains(@class,'BurgerConstructor_basket')]")
    place_order_button = (By.XPATH, ".//button[normalize-space()='Оформить заказ']")
    order_number = (By.XPATH, ".//h2[contains(@class,'Modal_modal__title_shadow')]")

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Ждём загрузки главной страницы")
    def wait_for_load_page(self):
        self.wait_for_url_matches(MAIN_URL)
        self.wait_for_element_visible(self.make_burger_label)

    @allure.step("Проверяем, видно ли (в фокусе) заголовок")
    def is_page_in_focus(self):
        return self.is_element_visible(self.make_burger_label)
    
    @allure.step("Проверяем, открыто ли модальное окно с деталями ингредиента")
    def is_ingredient_modal_opened(self):
        return self.is_element_visible(self.ingredient_modal_title)
        
    @allure.step("Переходим в Ленту заказов")
    def go_to_orders_page(self):
        self.click_element(self.order_list_button)

    @allure.step("Переходим в Конструктор")
    def go_to_constructor(self):
        self.click_element(self.constructor_button)

    @allure.step("Открываем детали первого ингредиента")
    def open_first_ingredient_details(self):
        self.click_element(self.first_ingredient)
        self.wait_for_element_visible(self.ingredient_modal_title)

    @allure.step("Закрываем модальное окно")
    def close_modal(self):
        self.click_element(self.modal_close_button)
    
    @allure.step("Получаем значение счётчика у первого ингредиента")
    def get_first_ingredient_count(self):
        els = self.driver.find_elements(*self.first_ingredient_counter)
        if not els:
            return 0
        txt = els[0].text.strip()
        return int(txt) if txt.isdigit() else 0

    @allure.step("Добавляем первый ингредиент в заказ")
    def add_first_ingredient_to_order(self):
        source = self.get_element(self.first_ingredient)
        target = self.get_element(self.constructor_drop_area)
        self.drag_and_drop_html5(source, target)
       
    @allure.step("Оформляем заказ и получаем его номер")
    def place_order_and_get_number(self):
        self.wait_place_order_enabled()
        self.click_element(self.place_order_button)
        element = WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located(self.order_number))
        WebDriverWait(self.driver, 15).until(lambda d: int(element.text.strip()) > 9999)
        return element.text.strip()
    
    @allure.step("Ждём, что кнопка 'Оформить заказ' активна")
    def wait_place_order_enabled(self):
        WebDriverWait(self.driver, 10).until(
            lambda d: self.get_element(self.place_order_button).is_enabled()
        )
