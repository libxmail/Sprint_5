from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import TestLocators
from helpers import generate_email, generate_password

class TestRegistration:

    # Тест на успешную регистрацию нового пользователя
    def test_successful_registration(self, driver):
        email = generate_email()
        password = generate_password()

        driver.get("https://stellarburgers.education-services.ru/register")

        driver.find_element(*TestLocators.REG_NAME_INPUT).send_keys("Sergei Fedotov")
        driver.find_element(*TestLocators.REG_EMAIL_INPUT).send_keys(email)
        driver.find_element(*TestLocators.REG_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*TestLocators.REG_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(TestLocators.LOGIN_BUTTON))

        assert driver.current_url == "https://stellarburgers.education-services.ru/login" # Регистрация удалась, пользователь перенаправлен на страницу входа

    # Тест на невалидный пароль (менее 6 символов)

    def test_invalid_password(self, driver):
        email = generate_email()
        invalid_password = "12345"

        driver.get("https://stellarburgers.education-services.ru/register")

        driver.find_element(*TestLocators.REG_NAME_INPUT).send_keys("Sergei Fedotov")
        driver.find_element(*TestLocators.REG_EMAIL_INPUT).send_keys(email)
        driver.find_element(*TestLocators.REG_PASSWORD_INPUT).send_keys(invalid_password)
        driver.find_element(*TestLocators.REG_BUTTON).click()

        error = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(TestLocators.PASSWORD_ERROR))

        assert error.is_displayed() # Ошибка отображается, регистрация не удалась

