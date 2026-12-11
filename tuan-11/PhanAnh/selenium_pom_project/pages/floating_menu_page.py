import time
from pages.base_page import BasePage
from locators.locators import FloatingMenuLocators


class FloatingMenuPage(BasePage):
    URL = "https://the-internet.herokuapp.com/floating_menu"

    def load(self):
        self.open(self.URL)

    def scroll_to(self, y=1000):
        self.driver.execute_script(f"window.scrollTo(0, {y});")
        time.sleep(0.5)

    def is_menu_displayed(self):
        return self.find_visible(FloatingMenuLocators.MENU).is_displayed()

    def click_home(self):
        self.click(FloatingMenuLocators.HOME_LINK)
