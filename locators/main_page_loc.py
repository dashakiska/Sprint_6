from selenium.webdriver.common.by import By


class MainPageLocators:

    HIGH_ORDER_BUTTON = (By.XPATH, "(//button[text()='Заказать'])[1]") # Кнопка Заказать на главной(вверху страницы)
    LOW_ORDER_BUTTON = (By.XPATH, "(//button[text()='Заказать'])[2]") # Кнопка Заказать на главной(внизу страницы)
    LOGO_SAMOCAT = (By.XPATH, "//img[@alt='Scooter']") #Логотип Самокат
    LOGO_YANDEX = (By.XPATH, "//img[@alt='Yandex']") #Логотип Яндекс
    QUESTION_1 = (By.ID, "accordion__heading-0") # Сколько это стоит? И как оплатить?
    ANSWER_1 = (By.ID, "accordion__panel-0") # Сутки — 400 рублей. Оплата курьеру — наличными или картой.
    QUESTION_2 = (By.ID, "accordion__heading-1") # Хочу сразу несколько самокатов! Так можно?
    ANSWER_2 = (By.ID, "accordion__panel-1") # Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.
    QUESTION_3 = (By.ID, "accordion__heading-2") # Как рассчитывается время аренды?
    ANSWER_3 = (By.ID, "accordion__panel-2") # Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.
    QUESTION_4 = (By.ID, "accordion__heading-3") # Можно ли заказать самокат прямо на сегодня?
    ANSWER_4 = (By.ID, "accordion__panel-3") # Только начиная с завтрашнего дня. Но скоро станем расторопнее.
    QUESTION_5 = (By.ID, "accordion__heading-4") # Можно ли продлить заказ или вернуть самокат раньше?
    ANSWER_5 = (By.ID, "accordion__panel-4") # Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.
    QUESTION_6 = (By.ID, "accordion__heading-5") # Вы привозите зарядку вместе с самокатом?
    ANSWER_6 = (By.ID, "accordion__panel-5") # Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.
    QUESTION_7 = (By.ID, "accordion__heading-6") # Можно ли отменить заказ?
    ANSWER_7 = (By.ID, "accordion__panel-6") # Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.
    QUESTION_8 = (By.ID, "accordion__heading-7") # Я жизу за МКАДом, привезёте?
    ANSWER_8 = (By.ID, "accordion__panel-7") # Да, обязательно. Всем самокатов! И Москве, и Московской области.
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")
