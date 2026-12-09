"""
Kiểm thử trang Floating Menu (menu nổi).
Trang: https://the-internet.herokuapp.com/floating_menu

Menu có id="menu" gồm 4 link: Home, News, Contact, About.
Khi cuộn trang xuống, menu luôn đi theo và nằm ở phía trên cửa sổ.

Chạy: pytest -v -s test_floating_menu.py
"""

import os

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from conftest import SCREENSHOT_DIR

URL = "https://the-internet.herokuapp.com/floating_menu"


# ----------------------- Hàm hỗ trợ -----------------------
def scroll_to_bottom(driver):
    """Mục 8.3 Scroll: cuộn xuống cuối trang bằng JavaScript."""
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")


def menu_in_window(driver):
    """Trả về True nếu menu đang nằm trong phần cửa sổ nhìn thấy được.

    getBoundingClientRect().top là khoảng cách từ menu tới mép trên cửa sổ.
    Giá trị từ 0 đến chiều cao cửa sổ nghĩa là menu đang được nhìn thấy.
    """
    menu = driver.find_element(By.ID, "menu")
    top = driver.execute_script(
        "return arguments[0].getBoundingClientRect().top;", menu
    )
    window_height = driver.execute_script("return window.innerHeight;")
    return 0 <= top < window_height


def scroll_and_wait_menu(driver):
    """Cuộn xuống cuối trang rồi chờ menu chạy theo vào cửa sổ."""
    scroll_to_bottom(driver)
    WebDriverWait(driver, 10).until(menu_in_window)


# ----------------------- Test case -----------------------
def test_01_open_page(driver):
    """TC01: Mở đúng trang Floating Menu."""
    driver.get(URL)

    assert driver.current_url == URL

    title = driver.find_element(By.TAG_NAME, "h3")
    assert title.is_displayed()
    assert title.text == "Floating Menu"


def test_02_menu_has_4_links(driver):
    """TC02: Menu hiển thị và có đủ 4 link."""
    driver.get(URL)

    menu = driver.find_element(By.ID, "menu")
    assert menu.is_displayed()

    links = driver.find_elements(By.CSS_SELECTOR, "#menu a")
    names = [link.text for link in links]
    print("\nCác link trong menu:", names)

    assert names == ["Home", "News", "Contact", "About"]


def test_03_menu_follows_when_scroll(driver):
    """TC03: Cuộn xuống cuối trang, menu vẫn hiển thị trong cửa sổ."""
    driver.get(URL)

    scroll_and_wait_menu(driver)

    scroll_y = driver.execute_script("return window.pageYOffset;")
    print("\nĐã cuộn xuống:", scroll_y, "px")

    assert scroll_y > 0                 # trang đã thật sự cuộn
    assert driver.find_element(By.ID, "menu").is_displayed()
    assert menu_in_window(driver)       # menu nằm trong cửa sổ


def test_04_click_link_after_scroll(driver):
    """TC04: Đang ở cuối trang vẫn bấm được link News, URL đổi thành #news."""
    driver.get(URL)
    scroll_and_wait_menu(driver)

    driver.find_element(By.LINK_TEXT, "News").click()

    assert driver.current_url == URL + "#news"


def test_05_screenshot(driver):
    """TC05: Chụp màn hình cửa sổ và chụp riêng menu (WebElement)."""
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)
    driver.get(URL)
    scroll_and_wait_menu(driver)

    # Mục 8.7 Screenshot: chụp cửa sổ trình duyệt khi đã cuộn xuống cuối
    window_file = os.path.join(SCREENSHOT_DIR, "floating_menu_window.png")
    driver.save_screenshot(window_file)

    # Mục 7.20 WebElement: chụp riêng phần menu
    menu = driver.find_element(By.ID, "menu")
    menu_file = os.path.join(SCREENSHOT_DIR, "floating_menu_element.png")
    menu.screenshot(menu_file)

    assert os.path.exists(window_file)
    assert os.path.exists(menu_file)
