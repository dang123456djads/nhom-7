from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time

def run_test_challenging_dom():
    # Khởi tạo trình duyệt
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://the-internet.herokuapp.com/challenging_dom")
    print("=== BẮT ĐẦU KIỂM THỬ: /challenging_dom ===\n")

    try:
        # 1. Sử dụng By.TAG_NAME, By.NAME, By.CLASS_NAME cơ bản
        heading = driver.find_element(By.TAG_NAME, "h3")
        meta_tag = driver.find_element(By.NAME, "viewport")
        example_div = driver.find_element(By.CLASS_NAME, "example")
        print(f"[By.TAG_NAME & CLASS_NAME & NAME] Tiêu đề: '{heading.text}'")

        # 2. Định vị phần tử khó: 3 nút bấm có ID và Text nhảy ngẫu nhiên sau mỗi lần tải
        # Dùng By.CSS_SELECTOR dựa vào cấu trúc class cố định
        blue_btn = driver.find_element(By.CSS_SELECTOR, "a.button:not(.alert):not(.success)")
        red_btn = driver.find_element(By.CSS_SELECTOR, "a.button.alert")
        green_btn = driver.find_element(By.CSS_SELECTOR, "a.button.success")

        initial_blue_id = blue_btn.get_attribute("id")
        print(f"[By.CSS_SELECTOR] Nút Xanh Dương đang có ID động = '{initial_blue_id}', Text = '{blue_btn.text}'")

        # Dùng thử By.ID với ID vừa lấy được ở thời điểm hiện tại
        btn_by_id = driver.find_element(By.ID, initial_blue_id)
        print(f"[By.ID] Truy xuất lại nút Xanh bằng ID hiện tại thành công.")

        # 3. Kiểm thử refresh() và bắt ngoại lệ NoSuchElementException khi ID cũ bị thay đổi
        driver.refresh()
        time.sleep(1)
        try:
            # Tìm lại nút Xanh bằng ID cũ trước khi refresh -> Sẽ văng lỗi NoSuchElementException
            driver.find_element(By.ID, initial_blue_id)
        except NoSuchElementException:
            new_blue_btn = driver.find_element(By.CSS_SELECTOR, "a.button:not(.alert):not(.success)")
            print(f"[refresh & NoSuchElementException] ID cũ '{initial_blue_id}' đã hết hạn! ID mới sau refresh là: '{new_blue_btn.get_attribute('id')}'")

        # 4. Sử dụng find_elements (số nhiều) để đếm số cột và số dòng của Bảng (Table)
        headers = driver.find_elements(By.XPATH, "//table/thead/tr/th")
        rows = driver.find_elements(By.XPATH, "//table/tbody/tr")
        print(f"[find_elements] Bảng dữ liệu có {len(headers)} cột và {len(rows)} dòng.")

        # 5. Dùng By.XPATH nâng cao (Axes) để lấy dữ liệu và bấm nút trên một dòng chỉ định
        # Lấy giá trị cột 'Sit' (cột thứ 4) trên dòng có chữ 'Iuvaret3'
        cell_text = driver.find_element(By.XPATH, "//td[text()='Iuvaret3']/following-sibling::td[3]").text
        print(f"[By.XPATH] Giá trị cột 'Sit' tại dòng 'Iuvaret3' là: {cell_text}")

        # Click nút 'edit' nằm cùng dòng với chữ 'Apeirian5'
        edit_btn_row5 = driver.find_element(By.XPATH, "//tr[td[text()='Apeirian5']]//a[text()='edit']")
        edit_btn_row5.click()
        print(f"[By.XPATH] Đã click 'edit' ở dòng 'Apeirian5'. URL đổi thành: {driver.current_url}")

        # 6. Sử dụng By.LINK_TEXT và By.PARTIAL_LINK_TEXT
        first_delete_link = driver.find_element(By.LINK_TEXT, "delete")
        first_delete_link.click()
        print(f"[By.LINK_TEXT] Đã click 'delete' dòng đầu tiên. URL đổi thành: {driver.current_url}")

        footer_link = driver.find_element(By.PARTIAL_LINK_TEXT, "Elemental")
        print(f"[By.PARTIAL_LINK_TEXT] Tìm thấy link cuối trang: '{footer_link.text}'")

        # 7. Định vị khung vẽ Canvas (chứa số Answer động) bằng By.ID
        canvas = driver.find_element(By.ID, "canvas")
        print(f"[By.ID] Kích thước khung Canvas Answer: {canvas.size['width']}x{canvas.size['height']}")

        print("\n=> KẾT QUẢ: KIỂM THỬ /challenging_dom THÀNH CÔNG!")

    finally:
        time.sleep(2)
        driver.quit()

if __name__ == "__main__":
    run_test_challenging_dom()