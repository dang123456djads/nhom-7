from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://the-internet.herokuapp.com/dynamic_loading/1"

def thi_nghiem_khong_cho():
    print("--- 1. CHẠY KHÔNG DÙNG LỆNH CHỜ ---")
    driver = webdriver.Chrome()
    driver.get(URL)

    # Bấm nút Start
    driver.find_element(By.CSS_SELECTOR, "#start button").click()

    # Đọc ngay dòng chữ kết quả mà không chờ
    ket_qua = driver.find_element(By.ID, "finish").text
    print(f"Kết quả đọc được ngay: '{ket_qua}'")
    # Nhận xét: Phần tử #finish đã có trong DOM nhưng đang bị ẩn (display: none)
    # nên .text trả về chuỗi rỗng '' hoặc gây lỗi nếu phần tử chưa kịp xuất hiện.

    driver.quit()

def thi_nghiem_co_cho_tuong_minh():
    print("\n--- 2. CHẠY CÓ CHỜ TƯỜNG MINH (Explicit Wait) ---")
    driver = webdriver.Chrome()
    driver.get(URL)

    # Bấm nút Start
    driver.find_element(By.CSS_SELECTOR, "#start button").click()

    # Chờ tối đa 10 giây cho tới khi phần tử #finish HIỂN THỊ trên màn hình
    wait = WebDriverWait(driver, 10)
    phan_tu_ket_qua = wait.until(
        EC.visibility_of_element_located((By.ID, "finish"))
    )

    print(f"Kết quả đọc được sau khi chờ: '{phan_tu_ket_qua.text}'")
    driver.quit()

if __name__ == "__main__":
    thi_nghiem_khong_cho()
    thi_nghiem_co_cho_tuong_minh()