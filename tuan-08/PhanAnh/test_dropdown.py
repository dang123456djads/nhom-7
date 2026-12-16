import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

URL = "https://the-internet.herokuapp.com/dropdown"

# Fixture gom phần mở và đóng trình duyệt dùng chung cho các bài test
@pytest.fixture
def driver():
    drv = webdriver.Chrome()
    drv.get(URL)
    yield drv
    drv.quit()

def test_chon_option_1_theo_text(driver):
    """TC01: Chọn Option 1 theo chữ hiển thị (visible text)"""
    select = Select(driver.find_element(By.ID, "dropdown"))
    select.select_by_visible_text("Option 1")
    
    assert select.first_selected_option.text == "Option 1"

def test_chon_option_2_theo_value(driver):
    """TC02: Chọn Option 2 theo giá trị (value)"""
    select = Select(driver.find_element(By.ID, "dropdown"))
    select.select_by_value("2")
    
    assert select.first_selected_option.text == "Option 2"

def test_kiem_tra_mac_dinh(driver):
    """TC03: Kiểm tra giá trị mặc định ban đầu"""
    select = Select(driver.find_element(By.ID, "dropdown"))
    
    # Nếu muốn cố ý làm lỗi để xem báo cáo hiển thị lỗi thế nào,
    # hãy sửa "Please select an option" thành "Option 1" rồi chạy lại.
    assert select.first_selected_option.text == "Please select an option"