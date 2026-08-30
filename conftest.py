import pytest
from selenium import webdriver
from helpers import generate_email, generate_password
from locators import TestLocators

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
    
    driver.get("https://stellarburgers.education-services.ru/register")
    driver.find_element(*TestLocators.REG_NAME_INPUT).send_keys("Sergei Fedotov")
    driver.find_element(*TestLocators.REG_EMAIL_INPUT).send_keys(email)
    driver.find_element(*TestLocators.REG_PASSWORD_INPUT).send_keys(password)
    driver.find_element(*TestLocators.REG_BUTTON).click()

    return {"email": email, "password": password}