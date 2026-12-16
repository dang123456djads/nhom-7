import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://the-internet.herokuapp.com/javascript_alerts"


@pytest.fixture
def driver():
    """Tao va dong Chrome cho moi test case."""
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    browser = webdriver.Chrome(options=options)
    browser.get(URL)
    try:
        yield browser
    finally:
        browser.quit()


def click_button(driver, button_text):
    """Cho nut hien thi va co the click, sau do click nut theo ten."""
    wait = WebDriverWait(driver, 10)
    button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, f"//button[normalize-space()='{button_text}']")
        )
    )
    button.click()
    return wait


def check_result(wait, driver, expected_text):
    """Cho ket qua cap nhat va kiem tra noi dung chinh xac."""
    wait.until(
        EC.text_to_be_present_in_element((By.ID, "result"), expected_text)
    )
    result = driver.find_element(By.ID, "result")
    assert result.text == expected_text


def test_quantity_of_buttons(driver):
    
    wait = WebDriverWait(driver, 10)

    buttons = wait.until(
        EC.presence_of_all_elements_located((By.TAG_NAME, "button"))
    )
    assert len(buttons) == 3


def test_js_alert_button(driver):
    
    wait = click_button(driver, "Click for JS Alert")

    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    assert alert.text == "I am a JS Alert"
    alert.accept()

    check_result(wait, driver, "You successfully clicked an alert")


def test_js_confirm_accept(driver):
    
    wait = click_button(driver, "Click for JS Confirm")

    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    assert alert.text == "I am a JS Confirm"
    alert.accept()

    check_result(wait, driver, "You clicked: Ok")


def test_js_confirm_dismiss(driver):
    
    wait = click_button(driver, "Click for JS Confirm")

    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    assert alert.text == "I am a JS Confirm"
    alert.dismiss()

    check_result(wait, driver, "You clicked: Cancel")


def test_js_prompt_accept_with_text(driver):
    
    wait = click_button(driver, "Click for JS Prompt")

    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    assert alert.text == "I am a JS prompt"
    alert.send_keys("Hello World")
    alert.accept()

    check_result(wait, driver, "You entered: Hello World")


def test_js_prompt_dismiss(driver):
    
    wait = click_button(driver, "Click for JS Prompt")

    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    assert alert.text == "I am a JS prompt"
    alert.dismiss()

    check_result(wait, driver, "You entered: null")
