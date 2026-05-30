from selenium.webdriver.common.by import By

from page_object.base_page import BasePage


class LoginPage(BasePage):

    __dashboard_header = (By.XPATH,"//h6[text()='Dashboard']")

    def login_dashboard_header(self):
        return self.get_text(self.__dashboard_header, "Logged in page details")

