from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage
from locators.locators import DisappearingElementsLocators


class DisappearingElementsPage(BasePage):
    URL = "https://the-internet.herokuapp.com/disappearing_elements"

    def load(self):
        self.open(self.URL)

    def get_menu_count(self):
        return len(self.find_all(DisappearingElementsLocators.MENU_ITEMS))

    def is_gallery_present(self):
        try:
            self.wait._timeout = 3
            self.find_visible(DisappearingElementsLocators.GALLERY_LINK)
            return True
        except TimeoutException:
            return False

    def refresh_page(self):
        self.driver.refresh()
