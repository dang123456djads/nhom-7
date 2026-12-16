from pages.base_page import BasePage
from locators.locators import AlertsLocators


class AlertsPage(BasePage):
    URL = "https://the-internet.herokuapp.com/javascript_alerts"

    def load(self):
        self.open(self.URL)

    def trigger_js_alert_and_accept(self):
        self.click(AlertsLocators.JS_ALERT_BTN)
        alert = self.get_alert()
        text = alert.text
        alert.accept()
        return text

    def trigger_js_confirm_and_dismiss(self):
        self.click(AlertsLocators.JS_CONFIRM_BTN)
        alert = self.get_alert()
        text = alert.text
        alert.dismiss()
        return text

    def trigger_js_prompt_and_send(self, input_text):
        self.click(AlertsLocators.JS_PROMPT_BTN)
        alert = self.get_alert()
        alert.send_keys(input_text)
        alert.accept()

    def get_result(self):
        return self.get_text(AlertsLocators.RESULT_TEXT)
