import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://the-internet.herokuapp.com/context_menu"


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


def test_right_click_hot_spot_opens_alert(driver):
    wait = WebDriverWait(driver, 10)

    # Tim khu vuc co the mo context menu.
    hot_spot = wait.until(
        EC.visibility_of_element_located((By.ID, "hot-spot"))
    )

    # Click chuot phai vao hot spot.
    ActionChains(driver).context_click(hot_spot).perform()

    # Cho Alert xuat hien, kiem tra noi dung va dong bang OK.
    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    assert alert.text == "You selected a context menu"
    alert.accept()
