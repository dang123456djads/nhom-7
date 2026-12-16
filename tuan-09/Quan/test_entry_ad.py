"""Test trang Entry Ad bằng Selenium.

Cài đặt: pip install selenium
Chạy:    python test_entry_ad.py
Yêu cầu: Đã cài Google Chrome. Selenium 4 có thể tự quản lý ChromeDriver.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException

URL = "https://the-internet.herokuapp.com/entry_ad"
WAIT_SECONDS = 10


def test_entry_ad():
    driver = None

    try:
        driver = webdriver.Chrome()
        driver.maximize_window()
        wait = WebDriverWait(driver, WAIT_SECONDS)

        # Xóa cookie cũ để quảng cáo có cơ hội hiển thị lại.
        driver.get("https://the-internet.herokuapp.com")
        driver.delete_all_cookies()

        # Mở trang Entry Ad.
        driver.get(URL)

        # Chờ quảng cáo xuất hiện và hiển thị.
        modal_locator = (By.ID, "modal")
        wait.until(EC.visibility_of_element_located(modal_locator))
        print("PASS: Quảng cáo đã xuất hiện và đang hiển thị.")

        # Nút Close nằm trong phần modal-footer.
        close_button = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "#modal .modal-footer p")
            )
        )
        close_button.click()
        print("Đã click nút Close.")

        # Chờ quảng cáo biến mất.
        wait.until(EC.invisibility_of_element_located(modal_locator))
        print("PASS: Quảng cáo đã biến mất sau khi đóng.")
        print("=== TEST ENTRY AD: PASSED ===")

    except TimeoutException:
        print(
            f"FAIL: Không đạt được trạng thái mong đợi trong "
            f"{WAIT_SECONDS} giây."
        )
    except WebDriverException as error:
        print(f"WEBDRIVER ERROR: {error}")
    finally:
        if driver is not None:
            driver.quit()
            print("Đã đóng trình duyệt.")


if __name__ == "__main__":
    test_entry_ad()
