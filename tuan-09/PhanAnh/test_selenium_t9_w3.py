from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


def test_entry_ad():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://the-internet.herokuapp.com/entry_ad")

        # 1. Chờ quảng cáo (modal) hiển thị
        modal = wait.until(EC.visibility_of_element_located((By.ID, "modal")))
        print("Entry Ad đã hiển thị:", modal.is_displayed())

        # 2. Nhấn nút Close để đóng quảng cáo
        close_btn = driver.find_element(By.CSS_SELECTOR, ".modal-footer p")
        close_btn.click()

        # 3. Chờ quảng cáo biến mất hoàn toàn
        is_closed = wait.until(EC.invisibility_of_element_located((By.ID, "modal")))
        print("Entry Ad đã đóng:", is_closed)

    finally:
        driver.quit()


def test_disappearing_elements():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 5)

    try:
        driver.get("https://the-internet.herokuapp.com/disappearing_elements")

        # Kiểm tra tối đa 5 lần refresh để thấy sự thay đổi của phần tử
        for attempt in range(1, 6):
            # Đếm số lượng phần tử menu hiện có
            menu_items = driver.find_elements(By.CSS_SELECTOR, ".example ul li")
            print(f"Lần {attempt} - Số lượng phần tử tìm thấy: {len(menu_items)}")

            try:
                # Kiểm tra nút 'Gallery' có hiển thị không bằng By.LINK_TEXT
                gallery = wait.until(
                    EC.visibility_of_element_located((By.LINK_TEXT, "Gallery"))
                )
                print(" -> Tìm thấy nút 'Gallery':", gallery.text)
            except TimeoutException:
                print(" -> Nút 'Gallery' không xuất hiện ở lần tải này.")

            # Làm mới trang để kiểm tra lại
            driver.refresh()

    finally:
        driver.quit()


if __name__ == "__main__":
    print("--- Bắt đầu test Entry Ad ---")
    test_entry_ad()
    print("\n--- Bắt đầu test Disappearing Elements ---")
    test_disappearing_elements()