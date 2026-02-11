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
        self.wait_for_clickable(OrderPageLocators.SELECT_METRO_STATION(sel_metro_station)).click()  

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
        self.find_element(OrderPageLocators.rent_period(data_set["rental_period"])).click()     
        
        
    @allure.step("Выбор цвета самоката")
    def select_colour_scooter(self,data_set):
        self.find_element(OrderPageLocators.col_scooter(data_set["colour_scooter"])).click()
  

    @allure.step("Ввод Комментарий для курьера")
    def input_comment(self,data_set):
        self.find_element(OrderPageLocators.COMMENT_FOR_THE_COURIER).send_keys(data_set["comment"]) 

    @allure.step("Кликнуть кнопку Заказать")
    def click_order_button(self):
        self.find_element(OrderPageLocators.ORDER_BUTTON).click()

    @allure.step("Кликнуть на кнопку Да в модальном окне заказа")
    def click_yes_order_modal(self):
       self.wait_for_clickable(OrderPageLocators.YES_BUTTON_ORDER_MODAL).click()  

    @allure.step("Сooбщение об успешном оформлении заказа")
    def success_order_modal(self):
        self.find_element(OrderPageLocators.SUCCESS_ORDER_MODAL).is_displayed()              