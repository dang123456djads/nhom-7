from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pytest

@pytest.fixture
def driver():
    browser = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    browser.implicitly_wait(10)
    yield browser
    browser.quit()

# Test 1: Đăng nhập thành công (Bắt buộc dùng tài khoản mẫu tomsmith của hệ thống)
def test_login_success(driver):
    driver.get("https://the-internet.herokuapp.com/login")
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    flash_message = driver.find_element(By.ID, "flash").text
    assert "You logged into a secure area!" in flash_message
    print("\n--> Test 1 Passed: Đăng nhập thành công!")

# Test 2: Sai mật khẩu (Dùng mật khẩu cá nhân truong123 của bạn)
def test_login_wrong_password(driver):
    driver.get("https://the-internet.herokuapp.com/login")
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("truong123")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    flash_message = driver.find_element(By.ID, "flash").text
    assert "Your password is invalid!" in flash_message
    print("\n--> Test 2 Passed: Sai mật khẩu báo lỗi chính xác!")

# Test 3: Sai tên đăng nhập (Dùng tên cá nhân truongdzai của bạn)
def test_login_wrong_username(driver):
    driver.get("https://the-internet.herokuapp.com/login")
    driver.find_element(By.ID, "username").send_keys("truongdzai")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    
    flash_message = driver.find_element(By.ID, "flash").text
    assert "Your username is invalid!" in flash_message
    print("\n--> Test 3 Passed: Sai tên đăng nhập báo lỗi chính xác!")