import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from locators.order_page_loc import OrderPageLocators

class OrderPage(BasePage):

    @allure.step("Ввод имени")
    def input_name(self,data_set):
        self.find_element(OrderPageLocators.NAME).send_keys(data_set["name"])

    @allure.step("Ввод фамилии")
    def input_sourname(self,data_set):
        self.find_element(OrderPageLocators.SOURNAME).send_keys(data_set["sourname"]) 

    @allure.step("Ввод адреса")
    def input_address(self,data_set):
        self.find_element(OrderPageLocators.ADDRESS).send_keys(data_set["address"]) 

    @allure.step("Ввод станции метро")
    def input_metro_station(self,data_set):
        sel_metro_station = data_set["metro_station"]
        self.find_element(OrderPageLocators.METRO).click()
        self.find_element(OrderPageLocators.METRO).send_keys(sel_metro_station)
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(OrderPageLocators.SELECT_METRO_STATION(sel_metro_station))).click()  

    @allure.step("Ввод номера телефона")
    def input_telephone_number(self,data_set):
        self.find_element(OrderPageLocators.TELEPHONE_NUMBER).send_keys(data_set["phone_number"])  

    @allure.step("Кликнуть кнопку Далее")
    def click_next_button(self):
        self.find_element(OrderPageLocators.NEXT_BUTTON).click()

    @allure.step("Ввод даты когда привезти самокат")
    def input_bring_scooter(self,data_set):
        self.find_element(OrderPageLocators.WHEN_TO_BRING_THE_SCOOTER).send_keys(data_set["date_bring_scooter"])
        self.find_element(OrderPageLocators.WHEN_TO_BRING_THE_SCOOTER).send_keys(Keys.ENTER)


    @allure.step("Выбор срока аренды")
    def select_rental_period(self,data_set):
        self.find_element(OrderPageLocators.RENTAL_PERIOD).click()
        if data_set["rental_period"] == "сутки":
            self.find_element(OrderPageLocators.RENTAL_PERIOD_1_DAYS).click()
        elif data_set["rental_period"] == "двое суток":
            self.find_element(OrderPageLocators.RENTAL_PERIOD_2_DAYS).click()
        elif data_set["rental_period"] == "трое суток":
            self.find_element(OrderPageLocators.RENTAL_PERIOD_3_DAYS).click()
        elif data_set["rental_period"] == "четверо суток":
            self.find_element(OrderPageLocators.RENTAL_PERIOD_4_DAYS).click()
        elif data_set["rental_period"] == "пятеро суток":
            self.find_element(OrderPageLocators.RENTAL_PERIOD_5_DAYS).click()
        elif data_set["rental_period"] == "шестеро суток":
            self.find_element(OrderPageLocators.RENTAL_PERIOD_6_DAYS).click()
        elif data_set["rental_period"] == "семеро суток":
            self.find_element(OrderPageLocators.RENTAL_PERIOD_7_DAYS).click()    
         
    @allure.step("Выбор цвета самоката")
    def select_colour_scooter(self,data_set):
        if data_set["colour_scooter"] == "grey":
            self.find_element(OrderPageLocators.GREY_COLOUR_SCOOTER).click()
        elif data_set["colour_scooter"] == "black":
            self.find_element(OrderPageLocators.BLACK_COLOUR_SCOOTER).click()    

    @allure.step("Ввод Комментарий для курьера")
    def input_comment(self,data_set):
        self.find_element(OrderPageLocators.COMMENT_FOR_THE_COURIER).send_keys(data_set["comment"]) 

    @allure.step("Кликнуть кнопку Заказать")
    def click_order_button(self):
        self.find_element(OrderPageLocators.ORDER_BUTTON).click()

    @allure.step("Кликнуть на кнопку Да в модальном окне заказа")
    def click_yes_order_modal(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(OrderPageLocators.YES_BUTTON_ORDER_MODAL)).click()  

    @allure.step("Сooбщение об успешном оформлении заказа")
    def success_order_modal(self):
        self.find_element(OrderPageLocators.SUCCESS_ORDER_MODAL).is_displayed()              