import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE = "https://the-internet.herokuapp.com"


# ---------- Page Object: gom locator của trang đăng nhập vào 1 chỗ ----------
class LoginPage:
    URL = f"{BASE}/login"
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH = (By.ID, "flash")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)
        self.wait.until(EC.visibility_of_element_located(self.USERNAME))
        return self

    def login(self, user, pwd):
        self.driver.find_element(*self.USERNAME).send_keys(user)
        self.driver.find_element(*self.PASSWORD).send_keys(pwd)
        self.wait.until(EC.element_to_be_clickable(self.SUBMIT)).click()
        return self

    def flash_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.FLASH)).text


# ---------- Fixture: mở và luôn đóng trình duyệt ----------
@pytest.fixture
def driver():
    d = webdriver.Chrome()          # Selenium 4 tự tải ChromeDriver
    yield d
    d.quit()


# ---------- Các bài kiểm thử ----------
def test_login_success(driver):
    page = LoginPage(driver).open().login("tomsmith", "SuperSecretPassword!")
    assert "You logged into a secure area!" in page.flash_text()
    assert "/secure" in driver.current_url


def test_login_wrong_password(driver):
    # Trường hợp sai: đúng tên, sai mật khẩu
    page = LoginPage(driver).open().login("tomsmith", "saimatkhau")
    assert "Your password is invalid!" in page.flash_text()
    assert "/login" in driver.current_url


def test_login_wrong_username(driver):
    # Trường hợp sai: tên đăng nhập không tồn tại
    page = LoginPage(driver).open().login("khongtontai", "SuperSecretPassword!")
    assert "Your username is invalid!" in page.flash_text()
    assert "/login" in driver.current_url