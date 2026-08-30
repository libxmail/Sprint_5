from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import TestLocators
from helpers import login_user


class TestPersonalAccount:

# Проверка перехода в личный кабинет по кнопке "Личный кабинет"
    def test_open_personal_account(self, driver, create_user):
        driver.get("https://stellarburgers.education-services.ru")
        driver.find_element(*TestLocators.MAIN_PAGE_LOGIN_BUTTON).click()
        login_user(driver, create_user["email"], create_user["password"])

        driver.find_element(*TestLocators.HEADER_PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(TestLocators.PROFILE_LOGOUT_BUTTON))

        assert driver.current_url == "https://stellarburgers.education-services.ru/account/profile" # Находимся на странице профиля

# Проверка перехода в "Конструктор" из личного кабинета через кнопку "Конструктор"
    def test_navigation_from_account_to_constructor_button(self, driver, create_user):
        driver.get("https://stellarburgers.education-services.ru/login")
        login_user(driver, create_user["email"], create_user["password"])

        driver.find_element(*TestLocators.HEADER_PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(TestLocators.PROFILE_LOGOUT_BUTTON))

        driver.find_element(*TestLocators.HEADER_CONSTRUCTOR_BUTTON).click()
        assert driver.find_element(*TestLocators.CREATE_ORDER_BUTTON).is_displayed() # Находимся в Конструкторе

# Проверка перехода в "Конструктор" из личного кабинета через нажатие на Лого сайта
    def test_navigation_from_account_to_constructor_on_logo(self, driver, create_user):
        driver.get("https://stellarburgers.education-services.ru/login")
        login_user(driver, create_user["email"], create_user["password"])

        driver.find_element(*TestLocators.HEADER_PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(TestLocators.PROFILE_LOGOUT_BUTTON))

        driver.find_element(*TestLocators.HEADER_LOGO).click()
        assert driver.find_element(*TestLocators.CREATE_ORDER_BUTTON).is_displayed()

# Проверка выхода из аккаунта по кнопке "Выход"
    def test_logout_from_account(self, driver, create_user):
        driver.get("https://stellarburgers.education-services.ru/login")
        login_user(driver, create_user["email"], create_user["password"])

        driver.find_element(*TestLocators.HEADER_PERSONAL_ACCOUNT_BUTTON).click()

        logout_button = WebDriverWait(driver, 5).until(EC.element_to_be_clickable(TestLocators.PROFILE_LOGOUT_BUTTON)).click()
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(TestLocators.LOGIN_BUTTON))
        assert driver.current_url == "https://stellarburgers.education-services.ru/login"