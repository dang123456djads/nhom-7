import pytest
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


BASE_URL = "https://the-internet.herokuapp.com"
ENTRY_AD_URL = f"{BASE_URL}/entry_ad"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


def open_entry_ad(driver):
    driver.get(ENTRY_AD_URL)
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "#content h3"))
    )


def wait_for_modal(driver):
    return WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "modal"))
    )


def wait_for_dismissal_request(driver):
    WebDriverWait(driver, 10).until(
        EC.invisibility_of_element_located((By.ID, "modal"))
    )
    WebDriverWait(driver, 10).until(
        lambda browser: browser.execute_script(
            "return window.jQuery && window.jQuery.active === 0"
        )
    )


def wait_for_modal_to_stay_hidden(driver):
    WebDriverWait(driver, 10).until(
        lambda browser: browser.execute_script(
            """
            const modal = document.getElementById('modal');
            return document.readyState === 'complete'
                && performance.now() > 1200
                && getComputedStyle(modal).display === 'none';
            """
        )
    )


def test_page_displays_entry_ad_description_and_reenable_link(driver):
    open_entry_ad(driver)

    assert driver.title == "The Internet"
    assert driver.find_element(By.CSS_SELECTOR, "#content h3").text == "Entry Ad"
    paragraphs = driver.find_elements(By.CSS_SELECTOR, "#content p")
    assert [paragraph.text for paragraph in paragraphs[:2]] == [
        "Displays an ad on page load.",
        "If closed, it will not appear on subsequent page loads.",
    ]
    assert driver.find_element(By.ID, "restart-ad").text == "click here"


def test_modal_appears_automatically_with_expected_content(driver):
    open_entry_ad(driver)

    modal = wait_for_modal(driver)
    assert modal.find_element(By.CSS_SELECTOR, ".modal-title h3").text.casefold() == (
        "this is a modal window"
    )
    assert modal.find_element(By.CSS_SELECTOR, ".modal-body").text == (
        "It's commonly used to encourage a user to take an action "
        "(e.g., give their e-mail address to sign up for something or "
        "disable their ad blocker)."
    )
    assert modal.find_element(By.CSS_SELECTOR, ".modal-footer p").text == "Close"
    assert not driver.find_element(By.ID, "page-footer").is_displayed()


def test_close_button_dismisses_modal_and_persists_after_reload(driver):
    open_entry_ad(driver)
    wait_for_modal(driver)

    driver.find_element(By.CSS_SELECTOR, "#modal .modal-footer p").click()
    wait_for_dismissal_request(driver)
    assert driver.find_element(By.ID, "page-footer").is_displayed()

    driver.refresh()
    wait_for_modal_to_stay_hidden(driver)


def test_clicking_underlay_dismisses_modal(driver):
    open_entry_ad(driver)
    wait_for_modal(driver)
    underlay = driver.find_element(By.CSS_SELECTOR, "#modal .underlay")
    bounds = underlay.rect

    ActionChains(driver).move_to_element_with_offset(
        underlay,
        15 - bounds["width"] / 2,
        15 - bounds["height"] / 2,
    ).click().perform()

    wait_for_dismissal_request(driver)
    assert driver.find_element(By.ID, "page-footer").is_displayed()


def test_clicking_inside_modal_does_not_dismiss_it(driver):
    open_entry_ad(driver)
    modal = wait_for_modal(driver)

    modal.find_element(By.CSS_SELECTOR, ".modal-body").click()

    assert modal.is_displayed()


def test_reenable_link_shows_modal_again(driver):
    open_entry_ad(driver)
    wait_for_modal(driver)
    driver.find_element(By.CSS_SELECTOR, "#modal .modal-footer p").click()
    wait_for_dismissal_request(driver)

    old_modal = driver.find_element(By.ID, "modal")
    driver.find_element(By.ID, "restart-ad").click()
    WebDriverWait(driver, 10).until(EC.staleness_of(old_modal))

    assert wait_for_modal(driver).is_displayed()


def test_dismissal_persists_across_page_navigation(driver):
    open_entry_ad(driver)
    wait_for_modal(driver)
    driver.find_element(By.CSS_SELECTOR, "#modal .modal-footer p").click()
    wait_for_dismissal_request(driver)

    driver.get(f"{BASE_URL}/")
    assert driver.find_element(By.TAG_NAME, "h1").text == "Welcome to the-internet"
    driver.get(ENTRY_AD_URL)
    wait_for_modal_to_stay_hidden(driver)