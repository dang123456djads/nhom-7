from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)

    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def wait_invisible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    def click(self, locator):
        self.find_visible(locator).click()

    def type_text(self, locator, text):
        el = self.find_visible(locator)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator):
        return self.find_visible(locator).text

    def get_alert(self):
        self.wait.until(EC.alert_is_present())
        return self.driver.switch_to.alert
