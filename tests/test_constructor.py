from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import TestLocators

class TestConstructor:

    # Проверка перехода на вкладку "Соусы" в Конструкторе и прокрутку меню до "Соусов"
    def test_switch_to_sauces_tab(self, driver):
        driver.get("https://stellarburgers.education-services.ru")
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(TestLocators.CONSTRUCTOR_SAUCES_TAB)).click()

        WebDriverWait(driver, 5).until(EC.text_to_be_present_in_element(TestLocators.ACTIVE_TAB, "Соусы"))

        assert driver.find_element(*TestLocators.SAUCES_HEADER).is_displayed()

    # Проверка перехода на вкладку "Начинки" в Конструкторе и прокрутку меню до "Начинок"
    def test_switch_to_fillings_tab(self, driver):
        driver.get("https://stellarburgers.education-services.ru")
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(TestLocators.CONSTRUCTOR_FILLINGS_TAB)).click()
    
        WebDriverWait(driver, 5).until(EC.text_to_be_present_in_element(TestLocators.ACTIVE_TAB, "Начинки"))
    
        assert driver.find_element(*TestLocators.FILLINGS_HEADER).is_displayed()

    # Проверка перехода на вкладку "Булки" в Конструкторе и прокрутку меню до "Булок"
    def test_switch_to_buns_tab(self, driver):
        driver.get("https://stellarburgers.education-services.ru")
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(TestLocators.CONSTRUCTOR_SAUCES_TAB)).click()
        
        WebDriverWait(driver, 5).until(EC.text_to_be_present_in_element(TestLocators.ACTIVE_TAB, "Соусы"))

        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(TestLocators.CONSTRUCTOR_BUNS_TAB)).click()
        
        WebDriverWait(driver, 5).until(EC.text_to_be_present_in_element(TestLocators.ACTIVE_TAB, "Булки"))
        
        assert driver.find_element(*TestLocators.BUNS_HEADER).is_displayed()