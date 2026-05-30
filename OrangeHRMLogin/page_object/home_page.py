from selenium.webdriver.common.by import By

from page_object.base_page import BasePage


class HomePage(BasePage):

    __login_email_text_box = (By.XPATH, "//input[@name='username']")
    __login_password_text_box = (By.XPATH, "//input[@name='password']")
    __login_button = (By.XPATH, "//div[@class='oxd-form-actions orangehrm-login-action']//button[text()=' Login ']")

    def enter_username(self, value):
        self.enter_text(self.__login_email_text_box, value , "Username field")

    def enter_password(self, value):
        self.enter_text(self.__login_password_text_box, value , "Password field")

    def click_login(self,value):
        self.click(self.__login_button,"login button")






