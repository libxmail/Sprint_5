import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from helpers import generate_email, generate_password
from locators import TestLocators
from urls import Urls

@pytest.fixture
def driver():
    
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    
    browser.quit()

@pytest.fixture
def create_user(driver):
    
    email = generate_email()
    password = generate_password()
    
    driver.get(Urls.REGISTER_URL)
    driver.find_element(*TestLocators.REG_NAME_INPUT).send_keys("Sergei Fedotov")
    driver.find_element(*TestLocators.REG_EMAIL_INPUT).send_keys(email)
    driver.find_element(*TestLocators.REG_PASSWORD_INPUT).send_keys(password)
    driver.find_element(*TestLocators.REG_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(TestLocators.LOGIN_BUTTON))

    return {"email": email, "password": password}