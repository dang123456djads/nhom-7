import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_javascript_alerts(driver):
    print("\n--- Bắt đầu test_javascript_alerts ---")
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    wait = WebDriverWait(driver, 10)

    # 1. JS Alert (chỉ có nút OK -> dùng accept)
    driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()
    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("JS Alert text:", alert.text)
    alert.accept()
    result = driver.find_element(By.ID, "result").text
    print("Kết quả sau JS Alert:", result)
    assert result == "You successfully clicked an alert"

    # 2. JS Confirm (có OK và Cancel -> dùng dismiss để bấm Cancel)
    driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()
    wait.until(EC.alert_is_present())
    confirm = driver.switch_to.alert
    print("JS Confirm text:", confirm.text)
    confirm.dismiss()
    result = driver.find_element(By.ID, "result").text
    print("Kết quả sau JS Confirm (Cancel):", result)
    assert result == "You clicked: Cancel"

    # 3. JS Prompt (nhập chữ -> dùng send_keys và accept)
    driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']").click()
    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("JS Prompt text:", prompt.text)
    prompt.send_keys("Selenium Python")
    prompt.accept()
    result = driver.find_element(By.ID, "result").text
    print("Kết quả sau JS Prompt:", result)
    assert result == "You entered: Selenium Python"


def test_context_menu(driver):
    print("\n--- Bắt đầu test_context_menu ---")
    driver.get("https://the-internet.herokuapp.com/context_menu")
    wait = WebDriverWait(driver, 10)

    # Click chuột phải vào ô #hot-spot bằng ActionChains
    hot_spot = driver.find_element(By.ID, "hot-spot")
    actions = ActionChains(driver)
    actions.context_click(hot_spot).perform()
    print("Đã click chuột phải vào #hot-spot")

    # Chờ alert xuất hiện, đọc text và bấm OK
    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    alert_text = alert.text
    print("Context Menu Alert text:", alert_text)
    assert alert_text == "You selected a context menu"
    alert.accept()
    print("Đã đóng alert thành công: PASS")


if __name__ == "__main__":
    pytest.main(["-s", __file__])