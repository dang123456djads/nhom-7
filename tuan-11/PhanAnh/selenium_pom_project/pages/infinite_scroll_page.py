import time
from pages.base_page import BasePage
from locators.locators import InfiniteScrollLocators


class InfiniteScrollPage(BasePage):
    URL = "https://the-internet.herokuapp.com/infinite_scroll"

    def load(self):
        self.open(self.URL)

    def get_paragraph_count(self):
        return len(self.find_all(InfiniteScrollLocators.PARAGRAPHS))

    def scroll_down(self, times=3):
        for _ in range(times):
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(1.5)
