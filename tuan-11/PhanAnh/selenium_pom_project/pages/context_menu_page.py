from selenium.webdriver.common.action_chains import ActionChains
from pages.base_page import BasePage
from locators.locators import ContextMenuLocators


class ContextMenuPage(BasePage):
    URL = "https://the-internet.herokuapp.com/context_menu"

    def load(self):
        self.open(self.URL)

    def right_click_hotspot_and_accept(self):
        hot_spot = self.find_visible(ContextMenuLocators.HOT_SPOT)
        ActionChains(self.driver).context_click(hot_spot).perform()
        alert = self.get_alert()
        text = alert.text
        alert.accept()
        return text
