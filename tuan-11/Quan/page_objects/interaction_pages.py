import re

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from .base_page import BasePage
from .locators import (
    AddRemoveLocators,
    ChallengingDOMLocators,
    ContextMenuLocators,
    DragAndDropLocators,
    JavaScriptAlertsLocators,
)


class AddRemoveElementsPage(BasePage):
    def load(self):
        return self.open(AddRemoveLocators.URL)

    def add_elements(self, count=1):
        for _ in range(count):
            self.click(AddRemoveLocators.ADD)

    def delete_count(self):
        return len(self.find_all(AddRemoveLocators.DELETE))

    def delete_element(self, index=0):
        self.find_all(AddRemoveLocators.DELETE)[index].click()


class ChallengingDOMPage(BasePage):
    def load(self):
        return self.open(ChallengingDOMLocators.URL)

    def left_button_ids(self):
        return [button.get_attribute("id") for button in self.find_all(
            ChallengingDOMLocators.LEFT_BUTTONS
        )]

    def click_left_button(self, index=0):
        self.find_all(ChallengingDOMLocators.LEFT_BUTTONS)[index].click()

    def table_is_displayed(self):
        return self.find(ChallengingDOMLocators.TABLE).is_displayed()

    def click_table_action(self, row_text, action):
        locator = (
            By.XPATH,
            f"//tr[td[normalize-space()='{row_text}']]//a[normalize-space()='{action}']",
        )
        self.click(locator)

    def canvas_is_displayed(self):
        return self.find(ChallengingDOMLocators.CANVAS).is_displayed()

    def canvas_answer(self):
        match = re.search(
            r"canvas\.strokeText\('Answer:\s*(\d+)'",
            self.driver.page_source,
        )
        return match.group(1) if match else None


class ContextMenuPage(BasePage):
    ALERT_TEXT = "You selected a context menu"

    def load(self):
        return self.open(ContextMenuLocators.URL)

    def right_click_hot_spot(self):
        hot_spot = self.wait_visible(ContextMenuLocators.HOT_SPOT)
        ActionChains(self.driver).context_click(hot_spot).perform()
        self.wait.until(EC.alert_is_present())
        alert = self.driver.switch_to.alert
        text = alert.text
        alert.accept()
        return text


class JavaScriptAlertsPage(BasePage):
    def load(self):
        return self.open(JavaScriptAlertsLocators.URL)

    def button_count(self):
        return len(self.wait.until(
            EC.presence_of_all_elements_located(JavaScriptAlertsLocators.BUTTONS)
        ))

    def trigger(self, button_text, action="accept", text=None):
        locator = (
            By.XPATH,
            f"//button[normalize-space()='{button_text}']",
        )
        self.click(locator)
        self.wait.until(EC.alert_is_present())
        alert = self.driver.switch_to.alert
        alert_text = alert.text
        if text is not None:
            alert.send_keys(text)
        if action == "accept":
            alert.accept()
        elif action == "dismiss":
            alert.dismiss()
        else:
            raise ValueError(f"Unsupported alert action: {action}")
        return alert_text

    def result(self, expected):
        return self.wait_text(JavaScriptAlertsLocators.RESULT, expected)


class DragAndDropPage(BasePage):
    def load(self):
        self.open(DragAndDropLocators.URL)
        self.wait_visible(DragAndDropLocators.HEADING)
        self.wait_visible((By.ID, DragAndDropLocators.BOX_A))
        return self

    def box_label(self, box_id):
        return self.find((By.CSS_SELECTOR, f"#{box_id} header")).text.strip()

    def drag_box(self, source_id, target_id):
        source = self.find((By.ID, source_id))
        target = self.find((By.ID, target_id))
        ActionChains(self.driver).click_and_hold(source).move_to_element(
            target
        ).release().perform()

    def wait_for_labels(self, expected):
        self.wait.until(
            lambda browser: {
                DragAndDropLocators.BOX_A: self.box_label(
                    DragAndDropLocators.BOX_A
                ),
                DragAndDropLocators.BOX_B: self.box_label(
                    DragAndDropLocators.BOX_B
                ),
            } == expected
        )
