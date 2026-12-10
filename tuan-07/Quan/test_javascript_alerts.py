"""T7 - Hộp thoại JavaScript"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE = "https://the-internet.herokuapp.com"


def open_alert(driver, wait, js_function):
    """Bấm nút mở hộp thoại, chờ nó xuất hiện rồi trả về đối tượng alert."""
    locator = (By.CSS_SELECTOR, f"button[onclick='{js_function}()']")
    wait.until(EC.element_to_be_clickable(locator)).click()
    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Nội dung hộp thoại:", alert.text)
    return alert


def check_result(driver, expected):
    actual = driver.find_element(By.ID, "result").text
    print("Kết quả:", actual)
    assert actual == expected, f"Mong đợi '{expected}', nhận được '{actual}'"


def test_javascript_alerts(driver, wait):
    driver.get(f"{BASE}/javascript_alerts")

    # 1. Alert: chỉ có nút OK
    open_alert(driver, wait, "jsAlert").accept()
    check_result(driver, "You successfully clicked an alert")

    # 2. Confirm: bấm OK
    open_alert(driver, wait, "jsConfirm").accept()
    check_result(driver, "You clicked: Ok")

    # 3. Confirm: bấm Cancel
    open_alert(driver, wait, "jsConfirm").dismiss()
    check_result(driver, "You clicked: Cancel")

    # 4. Prompt: nhập chữ rồi bấm OK
    alert = open_alert(driver, wait, "jsPrompt")
    alert.send_keys("Selenium")
    alert.accept()
    check_result(driver, "You entered: Selenium")

    # 5. Prompt: bấm Cancel
    open_alert(driver, wait, "jsPrompt").dismiss()
    check_result(driver, "You entered: null")


if __name__ == "__main__":
    driver = webdriver.Chrome()
    try:
        test_javascript_alerts(driver, WebDriverWait(driver, 10))
        print("T7 alerts: PASS")
    finally:
        driver.quit()
