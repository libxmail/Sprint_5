from selenium.webdriver.common.by import By

class TestLocators:

    
    HEADER_PERSONAL_ACCOUNT_BUTTON = (By.XPATH, ".//p[text()='Личный Кабинет']")  # Кнопка «Личный Кабинет»

    LOGIN_REGISTER_LINK = (By.XPATH, ".//a[text()='Зарегистрироваться']")  # Ссылка «Зарегистрироваться»
    REG_NAME_INPUT = (By.XPATH, ".//label[text()='Имя']/parent::div//input")  # Поле «Имя»
    REG_EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/parent::div//input")  # Поле «Email»
    REG_PASSWORD_INPUT = (By.XPATH, ".//input[@type='password']")  #   Поле «Пароль»
    REG_BUTTON = (By.XPATH, ".//button[text()='Зарегистрироваться']") #  Кнопка «Зарегистрироваться»
    PASSWORD_ERROR = (By.XPATH, ".//p[text()='Некорректный пароль']") # Сообщение об ошибке «Некорректный пароль»

    
    MAIN_PAGE_LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти в аккаунт']") # Кнопка «Войти в аккаунт» на Главной странице

    REG_LOGIN_LINK = (By.XPATH, ".//a[@href='/login' and text()='Войти']") # Вход со страницы регистрации

    FORGOT_PASSWORD_LINK = (By.XPATH, ".//a[text()='Восстановить пароль']") # Ссылка "Восстановить пароль" на странице Входа
    FORGOT_LOGIN_LINK = (By.XPATH, ".//a[@href='/login' and text()='Войти']") # Вход со страницы востановления пароля

    LOGIN_EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/parent::div//input") # Поле «Email» на странице Входа
    LOGIN_PASSWORD_INPUT = (By.XPATH, ".//input[@type='password']") # Поле «Пароль» на странице Входа
    LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти']") #  Кнопка «Войти» на странице входа

    PROFILE_LOGOUT_BUTTON = (By.XPATH, ".//button[text()='Выход']")  # Кнопка «Выход» в Личном кабинете

    HEADER_CONSTRUCTOR_BUTTON = (By.XPATH, ".//p[text()='Конструктор']") # Конструктор
    CREATE_ORDER_BUTTON = (By.XPATH, ".//button[text()='Оформить заказ']") #  Кнопка «Оформить заказ» на странице Конструктора

    HEADER_LOGO = (By.XPATH, ".//div[contains(@class, 'AppHeader_header__logo')]/a")  # Логотип Stellar Burgers

    CONSTRUCTOR_BUNS_TAB = (By.XPATH, ".//span[text()='Булки']") # Вкладка «Булки»
    CONSTRUCTOR_SAUCES_TAB = (By.XPATH, ".//span[text()='Соусы']") # Вкладка «Соусы»
    CONSTRUCTOR_FILLINGS_TAB = (By.XPATH, ".//span[text()='Начинки']") # Вкладка «Начинки»

    ACTIVE_TAB = (By.XPATH, ".//div[contains(@class, 'tab_tab_type_current')]//span") # Активная вкладка

    BUNS_HEADER = (By.XPATH, ".//h2[text()='Булки']") # Заголовок раздела «Булки» (в скролл-меню)
    SAUCES_HEADER = (By.XPATH, ".//h2[text()='Соусы']")  # Заголовок раздела «Соусы» (в скролл-меню)
    FILLINGS_HEADER = (By.XPATH, ".//h2[text()='Начинки']")  # Заголовок раздела «Начинки» (в скрол-меню)