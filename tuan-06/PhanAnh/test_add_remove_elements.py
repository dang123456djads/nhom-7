from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time

def run_test_add_remove():
    # Khởi tạo trình duyệt
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://the-internet.herokuapp.com/add_remove_elements/")
    print("=== BẮT ĐẦU KIỂM THỬ: /add_remove_elements/ ===\n")

    try:
        # 1. Sử dụng By.ID, By.TAG_NAME, By.NAME
        content_box = driver.find_element(By.ID, "content")
        heading = driver.find_element(By.TAG_NAME, "h3")
        meta_viewport = driver.find_element(By.NAME, "viewport")
        print(f"[By.ID & TAG_NAME & NAME] Tiêu đề trang: '{heading.text}'")

        # 2. Sử dụng By.LINK_TEXT và By.PARTIAL_LINK_TEXT (link ở chân trang)
        footer_link = driver.find_element(By.LINK_TEXT, "Elemental Selenium")
        partial_link = driver.find_element(By.PARTIAL_LINK_TEXT, "Elemental")
        print(f"[By.LINK_TEXT] Đường dẫn footer: {footer_link.get_attribute('href')}")

        # 3. Bắt ngoại lệ NoSuchElementException khi nút Delete chưa được tạo
        try:
            driver.find_element(By.CLASS_NAME, "added-manually")
        except NoSuchElementException:
            print("[NoSuchElementException] Bắt lỗi thành công: Nút 'Delete' chưa xuất hiện trên DOM.")

        # 4. Định vị phần tử khó: Nút "Add Element" (không có ID, Name, Class) bằng By.XPATH
        add_button = driver.find_element(By.XPATH, "//button[text()='Add Element']")
        
        # Click 3 lần để tạo 3 nút Delete
        so_lan_click = 3
        for _ in range(so_lan_click):
            add_button.click()
            time.sleep(0.3)
        print(f"[By.XPATH] Đã click nút 'Add Element' {so_lan_click} lần.")

        # 5. Dùng find_elements (số nhiều) và By.CLASS_NAME để đếm các nút Delete sinh ra
        delete_buttons = driver.find_elements(By.CLASS_NAME, "added-manually")
        print(f"[find_elements & By.CLASS_NAME] Số nút 'Delete' hiện có: {len(delete_buttons)}")
        assert len(delete_buttons) == so_lan_click, "Số lượng nút Delete không khớp!"

        # 6. Dùng By.CSS_SELECTOR để xóa nút Delete đầu tiên
        first_delete_btn = driver.find_element(By.CSS_SELECTOR, "#elements > button.added-manually:first-child")
        first_delete_btn.click()
        time.sleep(0.5)

        remaining_btns = driver.find_elements(By.CLASS_NAME, "added-manually")
        print(f"[By.CSS_SELECTOR] Đã xóa 1 nút. Số nút 'Delete' còn lại: {len(remaining_btns)}")

        # 7. Dùng refresh() để làm mới trang và kiểm tra các phần tử động biến mất
        driver.refresh()
        time.sleep(1)
        btns_after_refresh = driver.find_elements(By.CLASS_NAME, "added-manually")
        print(f"[refresh] Số nút 'Delete' sau khi tải lại trang: {len(btns_after_refresh)}")
        assert len(btns_after_refresh) == 0, "Lỗi: Các nút Delete chưa được xóa sau khi refresh!"

        print("\n=> KẾT QUẢ: KIỂM THỬ /add_remove_elements/ THÀNH CÔNG!")

    finally:
        time.sleep(2)
        driver.quit()

if __name__ == "__main__":
    run_test_add_remove()