import random
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import TestLocators

def generate_email():
    
    random_digits = random.randint(1000, 9999)
    
    email = f"sergei_fedotov_53_{random_digits}@yandex.ru"
    return email

def generate_password():
    
    password = str(random.randint(100000, 999999))
    return password

def login_user(driver, email, password):
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(TestLocators.LOGIN_EMAIL_INPUT)).send_keys(email)
    driver.find_element(*TestLocators.LOGIN_PASSWORD_INPUT).send_keys(password)
    driver.find_element(*TestLocators.LOGIN_BUTTON).click()

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(TestLocators.CREATE_ORDER_BUTTON))