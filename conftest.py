import pytest
import uuid
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from test_data import MAIN_URL, REGISTER_URL
from pages.register_page import RegisterPage
from pages.login_page import LoginPage

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = request.param
    if browser == "chrome":
        d = webdriver.Chrome()
    else:
        d = webdriver.Firefox()
    d.maximize_window()
    d.get(MAIN_URL)
    yield d
    d.quit()

@pytest.fixture
def user(driver):
    name = "Test User"
    email = f"test_{uuid.uuid4().hex[:10]}@example.com"
    password = f"Pass_{uuid.uuid4().hex[:10]}"

    driver.get(REGISTER_URL)
    RegisterPage(driver).register(name, email, password)
    WebDriverWait(driver, 10).until(EC.url_contains("/login"))
    LoginPage(driver).login(email, password)
    WebDriverWait(driver, 10).until(EC.url_to_be(MAIN_URL))

    return {"name": name, "email": email, "password": password}
