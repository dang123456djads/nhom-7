import os

import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    # Khởi tạo Chrome; đặt biến môi trường HEADLESS=1 để chạy không hiện cửa sổ
    options = webdriver.ChromeOptions()
    if os.environ.get("HEADLESS") == "1":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1366,768")

    driver = webdriver.Chrome(options=options)
    yield driver

    # Đóng trình duyệt sau mỗi bài test
    driver.quit()
