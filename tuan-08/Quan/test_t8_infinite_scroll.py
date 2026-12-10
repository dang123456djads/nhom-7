"""T8 - Cuộn vô hạn & chụp màn hình"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from conftest import SHOTS

BASE = "https://the-internet.herokuapp.com"
PARAGRAPHS = (By.CSS_SELECTOR, ".jscroll-added")
SCROLL_BOTTOM = "window.scrollTo(0, document.body.scrollHeight);"


def test_infinite_scroll(driver):
    wait = WebDriverWait(driver, 10)
    driver.get(f"{BASE}/infinite_scroll")

    # Cuộn 3 lần, lần nào cũng phải có thêm đoạn văn mới
    for lan in range(1, 4):
        old = len(driver.find_elements(*PARAGRAPHS))

        def loaded_more(d):
            d.execute_script(SCROLL_BOTTOM)
            return len(d.find_elements(*PARAGRAPHS)) > old

        wait.until(loaded_more)
        print(f"Lần {lan}: {len(driver.find_elements(*PARAGRAPHS))} đoạn")

    # Chụp cả cửa sổ và chụp riêng một phần tử
    last = driver.find_elements(*PARAGRAPHS)[-1]
    assert last.is_displayed()
    assert driver.save_screenshot(str(SHOTS / "infinite_scroll.png"))
    assert last.screenshot(str(SHOTS / "last_paragraph.png"))
