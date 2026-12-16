"""6.3 Page elements: ô nhập dạng descriptor.

    login_page.ten_dang_nhap = "tomsmith"   # __set__: chờ ô hiện, xoá chữ cũ, gõ chữ mới
    login_page.ten_dang_nhap                # __get__: đọc giá trị đang có trong ô
"""
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePageElement:
    locator = None  # lớp con gán một tuple (By, giá trị) lấy từ locators.py

    def __set__(self, page, value):
        o_nhap = WebDriverWait(page.driver, 10).until(EC.visibility_of_element_located(self.locator))
        o_nhap.clear()
        o_nhap.send_keys(value)

    def __get__(self, page, owner):
        o_nhap = WebDriverWait(page.driver, 10).until(EC.presence_of_element_located(self.locator))
        return o_nhap.get_attribute("value")
