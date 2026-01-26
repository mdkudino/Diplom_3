from selenium.webdriver.common.by import By
import allure
from pages.base_page import BasePage

class RegisterPage(BasePage):
    name_input = (By.XPATH, ".//label[text()='Имя']/following-sibling::input")
    email_input = (By.XPATH, ".//label[text()='Email']/following-sibling::input")
    password_input = (By.XPATH, ".//input[@type='password']")
    register_button = (By.XPATH, ".//button[normalize-space()='Зарегистрироваться']")

    @allure.step("Регистрируем пользователя: {email}")
    def register(self, name, email, password):
        self.get_element(self.name_input).send_keys(name)
        self.get_element(self.email_input).send_keys(email)
        self.get_element(self.password_input).send_keys(password)
        self.click_element(self.register_button)
