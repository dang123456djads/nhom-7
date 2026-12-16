from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

LOGIN_URL = "https://the-internet.herokuapp.com/login"

def test_tc01_dang_nhap_thanh_cong():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)
    try:
        driver.get(LOGIN_URL)

        # Chờ ô username hiển thị rồi mới nhập
        wait.until(EC.visibility_of_element_located((By.ID, "username"))).send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

        # Chờ nút Login bấm được rồi mới click
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))).click()

        # Chờ thông báo thành công xuất hiện
        flash_msg = wait.until(EC.visibility_of_element_located((By.ID, "flash"))).text
        assert "You logged into a secure area!" in flash_msg
        print("TC01 PASSED: Đăng nhập thành công.")
    finally:
        driver.quit()

def test_tc02_sai_mat_khau():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)
    try:
        driver.get(LOGIN_URL)

        wait.until(EC.visibility_of_element_located((By.ID, "username"))).send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("MatKhauSai123")
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))).click()

        flash_msg = wait.until(EC.visibility_of_element_located((By.ID, "flash"))).text
        assert "Your password is invalid!" in flash_msg
        print("TC02 PASSED: Báo lỗi đúng khi nhập sai mật khẩu.")
    finally:
        driver.quit()

def test_tc03_bo_trong_thong_tin():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)
    try:
        driver.get(LOGIN_URL)

        # Không nhập gì, bấm thẳng nút Login
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))).click()

        flash_msg = wait.until(EC.visibility_of_element_located((By.ID, "flash"))).text
        assert "Your username is invalid!" in flash_msg
        print("TC03 PASSED: Báo lỗi đúng khi bỏ trống thông tin.")
    finally:
        driver.quit()

if __name__ == "__main__":
    test_tc01_dang_nhap_thanh_cong()
    test_tc02_sai_mat_khau()
    test_tc03_bo_trong_thong_tin()