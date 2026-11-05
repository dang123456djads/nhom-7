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


def open_prompt(driver):
    driver.get(f"{BASE}/javascript_alerts")
    driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']").click()
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    return driver.switch_to.alert


def test_prompt_send_keys(driver):
    alert = open_prompt(driver)
    alert.send_keys("Xin chao")
    alert.accept()
    assert driver.find_element(By.ID, "result").text == "You entered: Xin chao"


def test_prompt_dismiss(driver):
    # Trường hợp sai: bấm Cancel, không nhập gì
    alert = open_prompt(driver)
    alert.dismiss()
    assert driver.find_element(By.ID, "result").text == "You entered: null"