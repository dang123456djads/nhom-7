from urllib.parse import urlsplit

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


BASE_URL = "https://the-internet.herokuapp.com"
URL = f"{BASE_URL}/disappearing_elements"
REQUIRED_LINKS = [
    ("Home", "/"),
    ("About", "/about/"),
    ("Contact Us", "/contact-us/"),
    ("Portfolio", "/portfolio/"),
]


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


def open_disappearing_elements(driver):
    driver.get(URL)
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "#content h3"))
    )


def menu_links(driver):
    return WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "#content ul li a")
        )
    )


def assert_valid_menu(driver):
    links = menu_links(driver)
    labels = [link.text.strip() for link in links]

    assert len(labels) in (4, 5)
    assert labels[:4] == [label for label, _ in REQUIRED_LINKS]
    assert labels[4:] in ([], ["Gallery"])

    expected_links = dict(REQUIRED_LINKS)
    if "Gallery" in labels:
        expected_links["Gallery"] = "/gallery/"

    assert {
        link.text.strip(): urlsplit(link.get_attribute("href")).path
        for link in links
    } == expected_links


def test_page_heading_and_description(driver):
    open_disappearing_elements(driver)

    assert driver.title == "The Internet"
    assert driver.find_element(By.CSS_SELECTOR, "#content h3").text == (
        "Disappearing Elements"
    )
    assert driver.find_element(By.CSS_SELECTOR, "#content p").text == (
        "This example demonstrates when elements on a page change by "
        "disappearing/reappearing on each page load."
    )


def test_menu_contains_expected_links_and_optional_gallery(driver):
    open_disappearing_elements(driver)

    assert_valid_menu(driver)


def test_reload_keeps_menu_within_supported_variants(driver):
    open_disappearing_elements(driver)

    for _ in range(5):
        previous_link = menu_links(driver)[0]
        driver.refresh()
        WebDriverWait(driver, 10).until(EC.staleness_of(previous_link))
        assert_valid_menu(driver)


def test_home_link_navigates_to_the_home_page(driver):
    open_disappearing_elements(driver)
    assert_valid_menu(driver)

    driver.find_element(
        By.CSS_SELECTOR, "#content ul li a[href='/']"
    ).click()

    WebDriverWait(driver, 10).until(EC.url_to_be(f"{BASE_URL}/"))
    assert driver.find_element(By.TAG_NAME, "h1").text == (
        "Welcome to the-internet"
    )