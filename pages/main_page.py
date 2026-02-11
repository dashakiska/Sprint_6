import allure
from pages.base_page import BasePage
from locators.main_page_loc import MainPageLocators



class MainPage(BasePage):

    @allure.step("Кликнуть на вопрос в Вопросы о важном")
    def click_question(self, question_locator):
        element = self.find_element(question_locator)
        self.scroll_to_element(element)
        element.click()

    @allure.step("Получение ответа на вопрос")
    def get_answer_text(self, answer_locator):
        return self.find_element(answer_locator).text
    
    @allure.step("Клик на кнопку верхнюю кнопку Заказать")
    def click_high_order_button(self):
        self.find_element(MainPageLocators.HIGH_ORDER_BUTTON).click()

    @allure.step("Клик на кнопку нижнюю кнопку Заказать")
    def click_low_order_button(self):
        self.find_element(MainPageLocators.LOW_ORDER_BUTTON).click()

    @allure.step("Принять куки")
    def click_cookie_button(self):
        self.find_element(MainPageLocators.COOKIE_BUTTON).click()


    @allure.step("Клик на лого Самокат")
    def click_samocat_logo(self):
        self.find_element(MainPageLocators.LOGO_SAMOCAT).click()

    @allure.step("Клик на лого Яндекс")
    def click_yandex_logo(self):
        self.find_element(MainPageLocators.LOGO_YANDEX).click()    

    @allure.step("Клик на лого Яндекс")
    def current_url(self):
        return self.driver.current_url
    
    @allure.step("Переход на новую вкладку")
    def switch_window(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])


