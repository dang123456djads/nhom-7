"""Test trang Disappearing Elements bằng Selenium.

Cài đặt: pip install selenium
Chạy:    python test_disappearing_elements.py
Yêu cầu: Đã cài Google Chrome. Selenium 4 có thể tự quản lý ChromeDriver.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException

URL = "https://the-internet.herokuapp.com/disappearing_elements"
WAIT_SECONDS = 10
REFRESH_ROUNDS = 5


def test_disappearing_elements():
    driver = None

    try:
        driver = webdriver.Chrome()
        driver.maximize_window()
        wait = WebDriverWait(driver, WAIT_SECONDS)

        driver.get(URL)

        for round_number in range(1, REFRESH_ROUNDS + 1):
            # Chờ liên kết Home hiển thị trước khi kiểm tra.
            wait.until(
                EC.visibility_of_element_located((By.LINK_TEXT, "Home"))
            )

            # Lấy tất cả liên kết trong danh sách menu.
            links = driver.find_elements(
                By.CSS_SELECTOR, ".example ul li a"
            )
            link_names = [link.text.strip() for link in links]

            # Đếm số lượng liên kết bằng len().
            link_count = len(links)

            # Tìm liên kết Home chính xác bằng LINK_TEXT.
            home_links = driver.find_elements(By.LINK_TEXT, "Home")
            home_count = len(home_links)

            # Gallery có thể xuất hiện hoặc biến mất giữa các lần tải.
            gallery_links = driver.find_elements(By.LINK_TEXT, "Gallery")
            gallery_count = len(gallery_links)

            assert home_count == 1, "Liên kết Home phải xuất hiện đúng một lần."
            assert link_count >= 4, "Trang phải có ít nhất 4 liên kết menu."

            print(f"\nLần kiểm tra {round_number}:")
            print(f"Danh sách liên kết: {link_names}")
            print(f"Tổng số liên kết: {link_count}")
            print(f"Home: {home_count}; Gallery: {gallery_count}")

            # Tải lại trang để quan sát các liên kết thay đổi.
            if round_number < REFRESH_ROUNDS:
                driver.refresh()

        print("\nPASS: Đã kiểm tra liên kết qua các lần tải lại.")
        print("=== TEST DISAPPEARING ELEMENTS: PASSED ===")

    except AssertionError as error:
        print(f"FAIL: Kiểm tra không đạt: {error}")
    except TimeoutException:
        print(
            f"FAIL: Không tìm thấy trạng thái mong đợi trong "
            f"{WAIT_SECONDS} giây."
        )
    except WebDriverException as error:
        print(f"WEBDRIVER ERROR: {error}")
    finally:
        if driver is not None:
            driver.quit()
            print("Đã đóng trình duyệt.")


if __name__ == "__main__":
    test_disappearing_elements()
