import allure
import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage
from data.data import data_set_1
from data.data import data_set_2
from locators.main_page_loc import MainPageLocators
from data.data import Endpoints


@pytest.mark.parametrize("data_set", [data_set_1, data_set_2])

class TestOrder:     
     @allure.title("Тест заполнение полей при нажатии на верхнюю кнопку Заказать")
     def test_order_scooter_high_order_button(self, driver, data_set):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.click_high_order_button()
        order_page.input_name(data_set)
        order_page.input_sourname(data_set)
        order_page.input_address(data_set)
        order_page.input_metro_station(data_set)
        order_page.input_telephone_number(data_set)
        order_page.click_next_button()
        order_page.input_bring_scooter(data_set)
        order_page.select_rental_period(data_set)
        order_page.select_colour_scooter(data_set)
        order_page.input_comment(data_set)
        order_page.click_order_button()
        order_page.click_yes_order_modal()
        assert order_page.success_order_modal()

class TestLowOrderButton:
     @allure.title("Тест клик нижней кнопки Заказать")
     def test_order_scooter_low_order_button(self, driver):
        main_page = MainPage(driver)

        main_page.click_cookie_button()
        main_page.click_low_order_button()
        assert Endpoints.ORDER in driver.current_url 


class TestLogoSamokat:
     @allure.title("Переход на главную страницу Самоката")
     def test_click_samocat_logo(self, driver):
        main_page = MainPage(driver)

        main_page.click_samocat_logo()

        assert Endpoints.MAIN in driver.current_url 


class TestLogoYandex:
     @allure.title("Переход на на страницу Дзена при клике на Яндекс лого")
     def test_click_yandex_logo(self, driver):
        main_page = MainPage(driver)

        main_page.click_yandex_logo()
        driver.switch_to.window(driver.window_handles[1])
        assert Endpoints.DZEN in driver.current_url 
