import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

class TestAddRemoveElements:
    @pytest.fixture(autouse=True)
    def setup_method(self):
        # Khởi tạo webdriver (sử dụng Chrome)
        options = webdriver.ChromeOptions()
        options.add_argument('--headless') # Chạy ngầm nếu không có UI
        self.driver = webdriver.Chrome(options=options)
        self.driver.implicitly_wait(5)
        yield
        self.driver.quit()

    def test_add_and_remove(self):
        # Mở trang web
        self.driver.get("https://the-internet.herokuapp.com/add_remove_elements/")

        # Tìm nút 'Add Element'
        add_btn = self.driver.find_element(By.XPATH, "//button[text()='Add Element']")
        
        # Thêm 2 elements
        add_btn.click()
        add_btn.click()

        # Tìm các nút 'Delete' vừa được tạo
        delete_btns = self.driver.find_elements(By.CLASS_NAME, "added-manually")
        assert len(delete_btns) == 2, "Chưa thêm đủ số lượng nút Delete"

        # Click để xóa 1 element
        delete_btns[0].click()

        # Kiểm tra xem nếu xóa hết thì còn nút Delete không
        delete_btns[1].click()
        try:
            self.driver.find_element(By.CSS_SELECTOR, "button.added-manually")
            assert False
        except NoSuchElementException:
            assert True

        # Làm mới trang
        self.driver.refresh()