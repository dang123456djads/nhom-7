import re
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

class TestChallengingDOM:
    @pytest.fixture(autouse=True)
    def setup_method(self):
        options = webdriver.ChromeOptions()
        options.add_argument('--headless')
        self.driver = webdriver.Chrome(options=options)
        self.driver.implicitly_wait(5)
        yield
        self.driver.quit()

    def test_three_left_buttons(self):
        self.driver.get("https://the-internet.herokuapp.com/challenging_dom")

        # Lấy danh sách 3 nút bấm bên trái
        buttons = self.driver.find_elements(By.CSS_SELECTOR, "div.large-2.columns a.button")
        assert len(buttons) == 3, "Không tìm đủ 3 nút bấm bên trái"

        # Lấy ID ban đầu của nút thứ nhất
        initial_button_id = buttons[0].get_attribute("id")

        # Thao tác click vào nút đầu tiên
        buttons[0].click()

        # Tìm lại nút bấm sau khi trang bị reset/refresh
        updated_buttons = self.driver.find_elements(By.XPATH, "//div[@class='large-2 columns']/a")
        new_button_id = updated_buttons[0].get_attribute("id")

        # Xác nhận ID đã bị thay đổi ngẫu nhiên sau khi bấm
        assert initial_button_id != new_button_id, "ID của nút bấm không thay đổi sau khi click!"

    def test_table_edit_and_delete(self):
        self.driver.get("https://the-internet.herokuapp.com/challenging_dom")

        # Tìm thẻ bảng
        table = self.driver.find_element(By.TAG_NAME, "table")
        assert table.is_displayed()

        # Tìm nút 'edit' và 'delete' đại diện cho dòng chứa văn bản 'Iuvaret2'
        edit_button = self.driver.find_element(By.XPATH, "//tr[td[text()='Iuvaret2']]//a[text()='edit']")
        delete_button = self.driver.find_element(By.XPATH, "//tr[td[text()='Iuvaret2']]//a[text()='delete']")

        assert edit_button.is_displayed()
        assert delete_button.is_displayed()

        # Click nút edit và kiểm tra URL gắn thêm thẻ hash #edit
        edit_button.click()
        assert self.driver.current_url.endswith("#edit")

        # Click nút delete và kiểm tra URL gắn thêm thẻ hash #delete
        delete_button.click()
        assert self.driver.current_url.endswith("#delete")

    def test_canvas_content(self):
        self.driver.get("https://the-internet.herokuapp.com/challenging_dom")

        #Tìm thẻ canvas
        canvas_element = self.driver.find_element(By.ID, "canvas")
        assert canvas_element.is_displayed()

        # Kiểm tra xem mã nguồn JavaScript trên trang có sinh ra câu lệnh vẽ dòng chữ 'Answer: <dãy_số>' không
        page_source = self.driver.page_source
        match = re.search(r"canvas\.strokeText\('Answer:\s*(\d+)'", page_source)
        
        assert match is not None, "Không tìm thấy nội dung 'Answer: dãy_số' được vẽ lên Canvas"
        
        # Trích xuất dãy số và xác nhận đó là số hợp lệ
        answer_number = match.group(1)
        assert answer_number.isdigit(), "Dãy số Answer trên Canvas không đúng định dạng số"