import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture
def driver():
    # Bước 1: Khởi tạo WebDriver Chrome và quản lý driver tự động
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.implicitly_wait(10)
    
    yield driver
    
    # Bước 8: Đóng trình duyệt và dọn dẹp tài nguyên sau khi test xong
    driver.quit()

def test_web_form_submission(driver):
    # Bước 2: Điều hướng tới trang web mẫu chính thức của Selenium
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")

    # Bước 3: Lấy thông tin trình duyệt và xác nhận tiêu đề trang
    assert "Web form" in driver.title

    # Bước 4: Định vị ô nhập liệu bằng name="my-text"
    text_box = driver.find_element(By.NAME, "my-text")
    submit_button = driver.find_element(By.CSS_SELECTOR, "button")

    # Bước 5 & 6: Tương tác nhập dữ liệu và click nút Submit
    text_box.send_keys("Selenium Testing")
    submit_button.click()

    # Bước 7: Xác thực thông báo xác nhận xuất hiện sau khi submit
    message = driver.find_element(By.ID, "message")
    assert message.text == "Received!"