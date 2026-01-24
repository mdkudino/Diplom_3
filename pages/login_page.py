from selenium.webdriver.common.by import By
import allure
from pages.base_page import BasePage

class LoginPage(BasePage):
    email_input = (By.XPATH, ".//label[text()='Email']/following-sibling::input")
    password_input = (By.XPATH, ".//input[@type='password']")
    login_button = (By.XPATH, ".//button[normalize-space()='Войти']")

    @allure.step("Логинимся пользователем: {email}")
    def login(self, email, password):
        self.get_element(self.email_input).send_keys(email)
        self.get_element(self.password_input).send_keys(password)
        self.click_element(self.login_button)
