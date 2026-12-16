from selenium import webdriver

def test_open_website():
    # Bước 1: Khởi tạo và mở trình duyệt Google Chrome
    driver = webdriver.Chrome()
    
    try:
        # Bước 2: Điều hướng trình duyệt truy cập vào trang web kiểm thử mẫu
        driver.get("https://the-internet.herokuapp.com/")
        
        # Bước 3: Lấy tiêu đề trang và kiểm tra (assert) xem từ "The Internet" có nằm trong tiêu đề không
        assert "The Internet" in driver.title
        print("\n--> Kiểm thử thành công: Trang web đã mở đúng!")
        
    finally:
        # Bước 4: Đóng trình duyệt sau khi kiểm thử xong để dọn dẹp tài nguyên
        driver.quit()