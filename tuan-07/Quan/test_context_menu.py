"""T7 - Chuột phải (context menu)"""
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE = "https://the-internet.herokuapp.com"


def test_context_menu(driver, wait):
    driver.get(f"{BASE}/context_menu")
    box = wait.until(EC.visibility_of_element_located((By.ID, "hot-spot")))

    # Chuột phải vào khung; perform() mới thực sự chạy chuỗi hành động
    ActionChains(driver).context_click(box).perform()

    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Nội dung hộp thoại:", alert.text)
    assert alert.text == "You selected a context menu"
    alert.accept()


if __name__ == "__main__":
    driver = webdriver.Chrome()
    try:
        test_context_menu(driver, WebDriverWait(driver, 10))
        print("T7 context menu: PASS")
    finally:
        driver.quit()
