import time

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .base_page import BasePage
from .locators import FloatingMenuLocators, InfiniteScrollLocators


class FloatingMenuPage(BasePage):
    EXPECTED_LABELS = ["Home", "News", "Contact", "About"]
    TIMEOUT = 10
    TOLERANCE_PX = 2

    def load(self):
        return self.open(FloatingMenuLocators.URL)

    def heading(self):
        return self.wait_visible(FloatingMenuLocators.HEADING).text

    def menu(self):
        menus = self.find_all(FloatingMenuLocators.MENU)
        assert len(menus) == 1, f"Expected one menu, found {len(menus)}"
        return menus[0]

    def menu_links(self):
        return self.find_all(FloatingMenuLocators.LINKS)

    def menu_position(self, menu=None):
        menu = menu or self.menu()
        return self.driver.execute_script(
            "const r = arguments[0].getBoundingClientRect();"
            "return {top:r.top, bottom:r.bottom, page_top:r.top+window.pageYOffset,"
            "scroll_y:window.pageYOffset, viewport:window.innerHeight};",
            menu,
        )

    @staticmethod
    def in_viewport(position):
        return position["top"] >= 0 and position["bottom"] <= position["viewport"]

    def wait_for_menu_in_viewport(self, menu=None):
        menu = menu or self.menu()
        previous_top = {"value": None}

        def condition(browser):
            position = self.menu_position(menu)
            settled = (
                previous_top["value"] is not None
                and abs(position["top"] - previous_top["value"]) < 0.5
            )
            previous_top["value"] = position["top"]
            return position if self.in_viewport(position) and settled else False

        return WebDriverWait(
            self.driver,
            self.TIMEOUT,
            poll_frequency=0.2,
            ignored_exceptions=[StaleElementReferenceException],
        ).until(condition, message="Menu did not settle in the viewport")

    def scroll_to(self, y):
        return self.driver.execute_script(
            "window.scrollTo(0, arguments[0]); return window.pageYOffset;", y
        )

    def page_height(self):
        return self.driver.execute_script("return document.body.scrollHeight;")

    def click_link(self, label):
        links = [link for link in self.menu_links() if link.text.strip() == label]
        assert len(links) == 1, f"Expected one {label} link, found {len(links)}"
        links[0].click()


class InfiniteScrollPage(BasePage):
    TIMEOUT = 20
    STABLE_SECONDS = 1.5

    def __init__(self, driver, timeout=TIMEOUT):
        super().__init__(driver, timeout)

    def load(self):
        return self.open(InfiniteScrollLocators.URL)

    def paragraphs(self):
        return self.find_all(InfiniteScrollLocators.PARAGRAPH)

    def is_loading(self):
        return bool(self.find_all(InfiniteScrollLocators.LOADING))

    def wait_for_stable_count(self, min_count=1):
        state = {"count": -1, "since": None}

        def condition(browser):
            count = len(self.paragraphs())
            now = time.monotonic()
            if count != state["count"] or self.is_loading():
                state["count"] = count
                state["since"] = now
                return False
            if count >= min_count and now - state["since"] >= self.STABLE_SECONDS:
                return count
            return False

        return self.wait.until(
            condition, message=f"Paragraph count did not stabilize at {min_count}+"
        )

    def scroll_to_bottom(self):
        return self.driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
            "return {y:window.pageYOffset, viewport:window.innerHeight,"
            "height:document.documentElement.scrollHeight};"
        )

    def scroll_y(self):
        return self.driver.execute_script("return window.pageYOffset;")

    def page_height(self):
        return self.driver.execute_script(
            "return document.documentElement.scrollHeight;"
        )

    def scroll_and_wait_for_more(self, previous_count):
        self.scroll_to_bottom()
        self.wait.until(
            lambda browser: len(self.paragraphs()) > previous_count
            and not self.is_loading(),
            message=f"No content loaded after {previous_count} paragraphs",
        )
        return self.paragraphs()

    def is_in_viewport(self, element):
        return self.driver.execute_script(
            "const r=arguments[0].getBoundingClientRect();"
            "return r.bottom>0 && r.top<window.innerHeight;",
            element,
        )

    def wait_for_page(self):
        self.wait_visible(InfiniteScrollLocators.HEADING)
        return self.wait_for_stable_count()
