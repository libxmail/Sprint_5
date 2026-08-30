from locators import TestLocators
from helpers import login_user

class TestLogin:

    # Тест на успешный вход по кнопке «Войти в аккаунт» на главной странице
    def test_login_from_main_page(self, driver, create_user):
        
        driver.get("https://stellarburgers.education-services.ru")
        driver.find_element(*TestLocators.MAIN_PAGE_LOGIN_BUTTON).click()
        login_user(driver, create_user["email"], create_user["password"])        

        assert driver.find_element(*TestLocators.CREATE_ORDER_BUTTON).is_displayed()  # Rнопка «Личный Кабинет» отображается после входа

    # Тест на успешный вход по кнопке «Личный кабинет» на главной странице 
    def test_login_from_personal_account_button(self, driver, create_user):   
        driver.get("https://stellarburgers.education-services.ru")
        driver.find_element(*TestLocators.HEADER_PERSONAL_ACCOUNT_BUTTON).click()
        login_user(driver, create_user["email"], create_user["password"])        

        assert driver.find_element(*TestLocators.CREATE_ORDER_BUTTON).is_displayed()  # Rнопка «Личный Кабинет» отображается после входа

    # Тест на успешный вход по кнопке "Вход" после переходи со страницы регистрации
    def test_login_from_registration_page(self, driver, create_user):
        driver.get("https://stellarburgers.education-services.ru/register")
        driver.find_element(*TestLocators.REG_LOGIN_LINK).click()
        login_user(driver, create_user["email"], create_user["password"])        

        assert driver.find_element(*TestLocators.CREATE_ORDER_BUTTON).is_displayed()  # Rнопка «Личный Кабинет» отображается после входа

    # Вход через ссылку на странице восстановления пароля
    def test_login_from_forgot_password_page(self, driver, create_user):
        driver.get("https://stellarburgers.education-services.ru/forgot-password")
        driver.find_element(*TestLocators.FORGOT_LOGIN_LINK).click()
        login_user(driver, create_user["email"], create_user["password"])        

        assert driver.find_element(*TestLocators.CREATE_ORDER_BUTTON).is_displayed()  # Rнопка «Личный Кабинет» отображается после входа
