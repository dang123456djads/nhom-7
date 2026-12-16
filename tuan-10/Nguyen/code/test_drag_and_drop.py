"""Kịch bản kiểm thử trang Drag and Drop bằng pytest và Selenium.

TC01: Mở trang, kiểm tra tiêu đề và hai ô A/B ban đầu.
TC02-TC03: Kéo từng ô sang ô còn lại, xác nhận nội dung được hoán đổi.
TC04: Thả ô vào chính nó, nội dung không thay đổi.
TC05: Sau khi tải lại trang, hai ô trở về trạng thái A/B ban đầu.
"""

import pytest
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL = "https://the-internet.herokuapp.com/drag_and_drop"
TIMEOUT = 10
BOX_A = "column-a"
BOX_B = "column-b"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")

    browser = webdriver.Chrome(options=options)
    try:
        browser.get(URL)
        WebDriverWait(browser, TIMEOUT).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "#content h3"))
        )
        WebDriverWait(browser, TIMEOUT).until(
            EC.visibility_of_element_located((By.ID, BOX_A))
        )
        yield browser
    finally:
        browser.quit()


def box_label(driver, box_id):
    return driver.find_element(By.CSS_SELECTOR, f"#{box_id} header").text.strip()


def drag_box(driver, source_id, target_id):
    source = driver.find_element(By.ID, source_id)
    target = driver.find_element(By.ID, target_id)
    ActionChains(driver).click_and_hold(source).move_to_element(target).release().perform()


def wait_for_labels(driver, expected):
    WebDriverWait(driver, TIMEOUT).until(
        lambda browser: {
            BOX_A: box_label(browser, BOX_A),
            BOX_B: box_label(browser, BOX_B),
        }
        == expected
    )


def test_page_shows_title_and_two_draggable_boxes(driver):
    """TC01 - Trang hiển thị đúng tiêu đề và hai ô kéo-thả ban đầu."""
    assert driver.title == "The Internet"
    assert driver.find_element(By.CSS_SELECTOR, "#content h3").text == "Drag and Drop"
    assert box_label(driver, BOX_A) == "A"
    assert box_label(driver, BOX_B) == "B"
    assert driver.find_element(By.ID, BOX_A).get_attribute("draggable") == "true"
    assert driver.find_element(By.ID, BOX_B).get_attribute("draggable") == "true"


@pytest.mark.parametrize(
    ("source_id", "target_id"),
    [(BOX_A, BOX_B), (BOX_B, BOX_A)],
)
def test_dragging_one_box_onto_the_other_swaps_labels(
    driver, source_id, target_id
):
    """TC02-TC03 - Kéo A sang B hoặc B sang A sẽ hoán đổi nhãn."""
    drag_box(driver, source_id, target_id)

    wait_for_labels(driver, {BOX_A: "B", BOX_B: "A"})

    for box_id in (BOX_A, BOX_B):
        box = driver.find_element(By.ID, box_id)
        assert box.value_of_css_property("opacity") == "1"
        assert "over" not in box.get_attribute("class").split()


def test_dropping_box_onto_itself_does_not_change_labels(driver):
    """TC04 - Thả một ô vào chính nó không làm thay đổi nội dung."""
    drag_box(driver, BOX_A, BOX_A)

    assert box_label(driver, BOX_A) == "A"
    assert box_label(driver, BOX_B) == "B"


def test_reload_restores_the_original_labels(driver):
    """TC05 - Tải lại trang sau khi hoán đổi sẽ khôi phục A và B."""
    drag_box(driver, BOX_A, BOX_B)
    wait_for_labels(driver, {BOX_A: "B", BOX_B: "A"})

    driver.refresh()
    WebDriverWait(driver, TIMEOUT).until(
        EC.visibility_of_element_located((By.ID, BOX_A))
    )
    wait_for_labels(driver, {BOX_A: "A", BOX_B: "B"})