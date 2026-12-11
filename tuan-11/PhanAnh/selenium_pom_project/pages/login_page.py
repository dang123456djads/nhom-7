from pages.base_page import BasePage
from locators.locators import LoginLocators


class LoginPage(BasePage):
    URL = "https://the-internet.herokuapp.com/login"

    def load(self):
        self.open(self.URL)

    def login(self, username, password):
        self.type_text(LoginLocators.USERNAME_INPUT, username)
        self.type_text(LoginLocators.PASSWORD_INPUT, password)
        self.click(LoginLocators.LOGIN_BTN)

    def get_flash_message(self):
        return self.get_text(LoginLocators.FLASH_MSG)
