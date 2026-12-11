from pages.base_page import BasePage
from locators.locators import EntryAdLocators


class EntryAdPage(BasePage):
    URL = "https://the-internet.herokuapp.com/entry_ad"

    def load(self):
        self.open(self.URL)

    def is_modal_displayed(self):
        return self.find_visible(EntryAdLocators.MODAL).is_displayed()

    def close_modal(self):
        self.click(EntryAdLocators.CLOSE_BTN)
        return self.wait_invisible(EntryAdLocators.MODAL)
