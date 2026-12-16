from urllib.parse import urlsplit

from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from .base_page import BasePage
from .locators import (
    DisappearingElementsLocators as DisappearingLocators,
    EntryAdLocators as EntryLocators,
    LoginLocators,
)


class LoginPage(BasePage):
    def load(self):
        return self.open(LoginLocators.URL)

    def sign_in(self, username, password):
        self.wait_visible(LoginLocators.USERNAME).send_keys(username)
        self.find(LoginLocators.PASSWORD).send_keys(password)
        self.click(LoginLocators.SUBMIT)
        self.wait.until(EC.url_contains("/secure"))
        return self

    def message(self):
        return self.wait_visible(LoginLocators.FLASH).text.strip()

    def is_logged_in(self):
        return bool(self.find_all(LoginLocators.LOGOUT))

    def sign_out(self):
        self.click(LoginLocators.LOGOUT)
        self.wait.until(EC.url_contains("/login"))


class EntryAdPage(BasePage):
    def load(self):
        return self.open(EntryLocators.URL)

    def heading(self):
        return self.wait_visible(EntryLocators.HEADING).text

    def modal(self):
        return self.wait_visible(EntryLocators.MODAL)

    def modal_content(self):
        modal = self.modal()
        return (
            modal.find_element(*EntryLocators.MODAL_TITLE).text.casefold(),
            modal.find_element(*EntryLocators.MODAL_BODY).text,
            self.find(EntryLocators.MODAL_CLOSE).text,
        )

    def dismiss_modal(self):
        self.click(EntryLocators.MODAL_CLOSE)
        self.wait.until(EC.invisibility_of_element_located(EntryLocators.MODAL))
        self.wait.until(
            lambda browser: browser.execute_script(
                "return window.jQuery && window.jQuery.active === 0"
            )
        )

    def wait_for_hidden_modal(self):
        self.wait.until(
            lambda browser: browser.execute_script(
                """
                const modal = document.getElementById('modal');
                return document.readyState === 'complete'
                    && performance.now() > 1200
                    && getComputedStyle(modal).display === 'none';
                """
            )
        )

    def click_underlay(self):
        underlay = self.find(EntryLocators.UNDERLAY)
        bounds = underlay.rect
        ActionChains(self.driver).move_to_element_with_offset(
            underlay,
            15 - bounds["width"] / 2,
            15 - bounds["height"] / 2,
        ).click().perform()
        self.wait.until(EC.invisibility_of_element_located(EntryLocators.MODAL))

    def click_inside_modal(self):
        self.modal().find_element(*EntryLocators.MODAL_BODY).click()

    def footer_is_visible(self):
        return self.find(EntryLocators.FOOTER).is_displayed()

    def restart_link_text(self):
        return self.find(EntryLocators.RESTART).text

    def restart_link_is_displayed(self):
        return self.find(EntryLocators.RESTART).is_displayed()

class DisappearingElementsPage(BasePage):
    REQUIRED_LINKS = [
        ("Home", "/"),
        ("About", "/about/"),
        ("Contact Us", "/contact-us/"),
        ("Portfolio", "/portfolio/"),
    ]

    def load(self):
        return self.open(DisappearingLocators.URL)

    def heading(self):
        return self.wait_visible(DisappearingLocators.HEADING).text

    def description(self):
        return self.find(DisappearingLocators.DESCRIPTION).text

    def links(self):
        return self.wait.until(
            EC.presence_of_all_elements_located(DisappearingLocators.LINKS)
        )

    def menu(self):
        links = self.links()
        labels = [link.text.strip() for link in links]
        assert len(labels) in (4, 5)
        assert labels[:4] == [label for label, _ in self.REQUIRED_LINKS]
        assert labels[4:] in ([], ["Gallery"])

        expected = dict(self.REQUIRED_LINKS)
        if "Gallery" in labels:
            expected["Gallery"] = "/gallery/"
        actual = {
            link.text.strip(): urlsplit(link.get_attribute("href")).path
            for link in links
        }
        assert actual == expected
        return labels

    def refresh_and_wait(self):
        previous_link = self.links()[0]
        self.driver.refresh()
        self.wait.until(EC.staleness_of(previous_link))

    def click_home(self):
        self.find((By.CSS_SELECTOR, "a[href='/']")).click()
