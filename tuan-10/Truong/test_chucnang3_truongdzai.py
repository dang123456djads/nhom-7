import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE = "https://the-internet.herokuapp.com"


@pytest.fixture
def driver():
    d = webdriver.Chrome()
    yield d
    d.quit()


def dang_nhap(driver, user, pwd):
    driver.get(f"{BASE}/login")
    driver.find_element(By.ID, "username").send_keys(user)
    driver.find_element(By.ID, "password").send_keys(pwd)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    return WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )


def test_dang_nhap_dung(driver):
    flash = dang_nhap(driver, "tomsmith", "SuperSecretPassword!")
    assert "You logged into a secure area!" in flash.text


def test_sai_ten_dang_nhap(driver):
    # Trường hợp sai
    flash = dang_nhap(driver, "khongtontai", "SuperSecretPassword!")
    assert "Your username is invalid!" in flash.text


def test_sai_mat_khau(driver):
    # Trường hợp sai
    flash = dang_nhap(driver, "tomsmith", "saimatkhau")
    assert "Your password is invalid!" in flash.text