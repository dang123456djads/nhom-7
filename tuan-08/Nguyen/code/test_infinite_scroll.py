"""
Kiểm thử trang Infinite Scroll (cuộn vô hạn).
Trang: https://the-internet.herokuapp.com/infinite_scroll

Mỗi lần cuộn xuống cuối trang, trang sẽ tự tải thêm một đoạn văn mới.
Mỗi đoạn văn có class "jscroll-added".

Chạy: pytest -v -s test_infinite_scroll.py
"""

import os

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from conftest import SCREENSHOT_DIR

URL = "https://the-internet.herokuapp.com/infinite_scroll"


# ----------------------- Hàm hỗ trợ -----------------------
def get_paragraphs(driver):
    """Lấy danh sách các đoạn văn đang có trên trang."""
    return driver.find_elements(By.CLASS_NAME, "jscroll-added")


def is_loading(driver):
    """Trong lúc tải đoạn mới, trang có thêm phần tử class "jscroll-loading"."""
    return len(driver.find_elements(By.CLASS_NAME, "jscroll-loading")) > 0


def open_page(driver):
    """Mở trang và chờ đến khi có ít nhất 1 đoạn văn và tải xong."""
    driver.get(URL)
    WebDriverWait(driver, 10).until(
        lambda d: len(get_paragraphs(d)) > 0 and not is_loading(d)
    )


def scroll_to_bottom(driver):
    """Mục 8.3 Scroll: cuộn xuống cuối trang bằng JavaScript."""
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")


def scroll_and_wait(driver):
    """Cuộn xuống cuối trang rồi chờ có thêm đoạn văn mới (và tải xong)."""
    count_before = len(get_paragraphs(driver))
    scroll_to_bottom(driver)
    WebDriverWait(driver, 10).until(
        lambda d: len(get_paragraphs(d)) > count_before and not is_loading(d)
    )
    return count_before, len(get_paragraphs(driver))


# ----------------------- Test case -----------------------
def test_01_open_page(driver):
    """TC01: Mở đúng trang Infinite Scroll."""
    open_page(driver)

    assert driver.current_url == URL

    title = driver.find_element(By.TAG_NAME, "h3")
    assert title.is_displayed()
    assert title.text == "Infinite Scroll"


def test_02_content_is_displayed(driver):
    """TC02: Khi mới mở trang, các đoạn văn có chữ và hiển thị."""
    open_page(driver)

    paragraphs = get_paragraphs(driver)
    print("\nSố đoạn văn ban đầu:", len(paragraphs))

    for p in paragraphs:
        assert p.is_displayed()
        assert p.text != ""


def test_03_scroll_loads_more(driver):
    """TC03: Cuộn xuống cuối trang thì có thêm đoạn văn mới."""
    open_page(driver)

    before, after = scroll_and_wait(driver)
    print(f"\nSố đoạn văn: {before} -> {after}")

    assert after > before


def test_04_scroll_many_times(driver):
    """TC04: Cuộn 3 lần, lần nào cũng tải thêm đoạn văn mới."""
    open_page(driver)

    for i in range(1, 4):
        before, after = scroll_and_wait(driver)
        print(f"\nLần cuộn {i}: {before} -> {after} đoạn")
        assert after > before


def test_05_screenshot(driver):
    """TC05: Chụp màn hình cửa sổ và chụp riêng 1 đoạn văn (WebElement)."""
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)
    open_page(driver)
    scroll_and_wait(driver)

    # Mục 8.7 Screenshot: chụp cửa sổ trình duyệt
    window_file = os.path.join(SCREENSHOT_DIR, "infinite_scroll_window.png")
    driver.save_screenshot(window_file)

    # Mục 7.20 WebElement: chụp riêng đoạn văn mới nhất
    newest = get_paragraphs(driver)[-1]
    driver.execute_script("arguments[0].scrollIntoView();", newest)
    element_file = os.path.join(SCREENSHOT_DIR, "infinite_scroll_paragraph.png")
    newest.screenshot(element_file)

    assert os.path.exists(window_file)
    assert os.path.exists(element_file)
