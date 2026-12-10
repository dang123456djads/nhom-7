"""T8 - Menu nổi & chụp màn hình"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from conftest import SHOTS

BASE = "https://the-internet.herokuapp.com"
SCROLL_BOTTOM = "window.scrollTo(0, document.body.scrollHeight);"


def test_floating_menu(driver):
    wait = WebDriverWait(driver, 10)
    driver.get(f"{BASE}/floating_menu")
    menu = wait.until(EC.visibility_of_element_located((By.ID, "menu")))

    driver.execute_script(SCROLL_BOTTOM)

    # is_displayed() không cho biết phần tử có nằm trong khung nhìn hay không,
    # nên kiểm tra thêm bằng toạ độ
    wait.until(lambda d: d.execute_script(
        "const r = arguments[0].getBoundingClientRect();"
        "return r.top >= 0 && r.bottom <= window.innerHeight;", menu))
    assert menu.is_displayed()

    for name in ["home", "news", "contact", "about"]:
        link = (By.CSS_SELECTOR, f"#menu a[href='#{name}']")
        wait.until(EC.element_to_be_clickable(link)).click()
        wait.until(EC.url_contains(f"#{name}"))
        assert driver.current_url.endswith(f"#{name}")

    assert driver.save_screenshot(str(SHOTS / "floating_menu.png"))
    assert menu.screenshot(str(SHOTS / "menu_only.png"))
