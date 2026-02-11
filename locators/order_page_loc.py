from selenium.webdriver.common.by import By


class OrderPageLocators:
    NAME = (By.XPATH, "//input[contains(@placeholder,'Имя')]") #Поле для ввода Имени
    SOURNAME = (By.XPATH, "//input[contains(@placeholder,'Фамилия')]") #Поле для ввода Фамилии
    ADDRESS = (By.XPATH, "//input[contains(@placeholder,'Адрес: куда привезти заказ')]") #Поле для ввода адреса
    METRO = (By.XPATH, "//input[contains(@placeholder,'Станция метро')]") #Станции метро
    TELEPHONE_NUMBER = (By.XPATH, "//input[contains(@placeholder,'Телефон: на него позвонит курьер')]") # Поле для ввода телефона
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']") # Кнопка Далее
    WHEN_TO_BRING_THE_SCOOTER = (By.XPATH, "//input[contains(@placeholder,'Когда привезти самокат')]") # Поле для ввода Когда привезти самокат
    RENTAL_PERIOD = (By.XPATH, "//div[contains(@class,'Dropdown-placeholder') and contains(text(),'Срок аренды')]") #Поле срок аренды
    BLACK_COLOUR_SCOOTER = (By.ID, "black") #Черный жемчуг
    GREY_COLOUR_SCOOTER = (By.ID, "grey") #Серая безысходность
    COMMENT_FOR_THE_COURIER = (By.XPATH, "//input[contains(@placeholder,'Комментарий для курьера')]") #Поле ввода Комментарий для курьера
    BACK_BUTTON = (By.XPATH, "//button[text()='Назад']") #Кнопка Назад
    ORDER_BUTTON = (By.XPATH, "//button[text()='Заказать']") #Кнопка Заказать
    RENTAL_PERIOD_1_DAYS = (By.XPATH, "//div[@class='Dropdown-option' and text()='сутки']") #Срок аренды - сутки
    RENTAL_PERIOD_2_DAYS = (By.XPATH, "//div[@class='Dropdown-option' and text()='двое суток']") #Срок аренды - двое суток
    RENTAL_PERIOD_3_DAYS = (By.XPATH, "//div[@class='Dropdown-option' and text()='трое суток']") #Срок аренды - трое суток
    RENTAL_PERIOD_4_DAYS = (By.XPATH, "//div[@class='Dropdown-option' and text()='четверо суток']") #Срок аренды - четверо суток
    RENTAL_PERIOD_5_DAYS = (By.XPATH, "//div[@class='Dropdown-option' and text()='пятеро суток']") #Срок аренды - пятеро суток
    RENTAL_PERIOD_6_DAYS = (By.XPATH, "//div[@class='Dropdown-option' and text()='шестеро суток']") #Срок аренды - шестеро суток
    RENTAL_PERIOD_7_DAYS = (By.XPATH, "//div[@class='Dropdown-option' and text()='семеро суток']") #Срок аренды - семеро суток
    YES_BUTTON_ORDER_MODAL = (By.XPATH, "//div[contains(@class,'Order_Modal')]//button[text()='Да']") #Кнопка Да в модальном окне подтверждения
    NO_BUTTON_ORDER_MODAL = (By.XPATH, "//div[contains(@class,'Order_Modal')]//button[text()='Нет']") #Кнопка Нет в модальном окне подтверждения
    SUCCESS_ORDER_MODAL = (By.XPATH, "//div[contains(@class,'Order_ModalHeader') and contains(text(),'Заказ оформлен')]") #Подтверждение Успешный заказ

    @staticmethod
    def SELECT_METRO_STATION(sel_metro_station):
        return (By.XPATH, f"//div[contains(@class,'select-search__select')]//div[text()='{sel_metro_station}']")
    
    @staticmethod
    def rent_period(period):
        return (By.XPATH, f"//div[text()='{period}']") 
    
    @staticmethod
    def col_scooter(colour):
        return (By.XPATH, f"//label[contains(text(),'{colour}')]")   
    
