import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

class TestW3TruongDzai:
    @pytest.fixture(autouse=True)
    def setup_method(self):
        # Cấu hình khởi tạo WebDriver
        options = webdriver.ChromeOptions()
        # options.add_argument('--headless')  # Chạy ẩn trình duyệt
        self.driver = webdriver.Chrome(options=options)
        self.driver.implicitly_wait(5)
        yield
        self.driver.quit()

    def test_link_and_advanced_locators(self):
        # 1. Kiểm tra By.LINK_TEXT và By.PARTIAL_LINK_TEXT trên trang chủ
        self.driver.get("https://the-internet.herokuapp.com/")
        
        link_full = self.driver.find_element(By.LINK_TEXT, "Add/Remove Elements")
        link_part = self.driver.find_element(By.PARTIAL_LINK_TEXT, "Challenging")
        assert link_full.is_displayed()
        assert link_part.is_displayed()
        
        # Click chuyển sang trang Challenging DOM
        link_part.click()
        assert "challenging_dom" in self.driver.current_url

        # 2. Kiểm tra By.ID, By.TAG_NAME, By.CSS_SELECTOR trên trang Challenging DOM
        canvas_elem = self.driver.find_element(By.ID, "canvas")
        assert canvas_elem.is_displayed()

        tables = self.driver.find_elements(By.TAG_NAME, "table")
        assert len(tables) > 0

        # Tương tác với bảng sử dụng Xpath kết hợp
        edit_btn = self.driver.find_element(By.XPATH, "//tr[td[text()='Iuvaret2']]//a[text()='edit']")
        assert edit_btn.is_displayed()
        edit_btn.click()
        assert self.driver.current_url.endswith("#edit")

    def test_add_remove_and_exceptions(self):
        # 3. Kiểm tra trang /add_remove_elements/ với CLASS_NAME, find_elements, refresh và NoSuchElementException
        self.driver.get("https://the-internet.herokuapp.com/add_remove_elements/")

        # Thêm phần tử
        add_btn = self.driver.find_element(By.XPATH, "//button[text()='Add Element']")
        add_btn.click()
        add_btn.click()

        # Dùng find_elements và By.CLASS_NAME để lấy danh sách nút Delete
        delete_buttons = self.driver.find_elements(By.CLASS_NAME, "added-manually")
        assert len(delete_buttons) == 2

        # Xóa 1 phần tử
        delete_buttons[0].click()

        # Làm mới trang bằng phương thức refresh()
        self.driver.refresh()

        # Kiểm tra ngoại lệ NoSuchElementException khi phần tử không còn tồn tại sau khi refresh
        with pytest.raises(NoSuchElementException):
            self.driver.find_element(By.CLASS_NAME, "added-manually")
            