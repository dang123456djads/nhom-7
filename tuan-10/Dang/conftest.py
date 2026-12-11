import os

import pytest
from selenium import webdriver

# Thư mục lưu ảnh chụp màn hình
ANH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "anh")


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


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Hook pytest: chạy sau mỗi giai đoạn của test để lấy kết quả (report)
    outcome = yield
    report = outcome.get_result()

    # Nếu test bị FAIL ở phần thân test thì tự chụp màn hình trình duyệt lại
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            os.makedirs(ANH, exist_ok=True)
            duong_dan = os.path.join(ANH, f"LOI_{item.name}.png")
            driver.save_screenshot(duong_dan)
            print(f"\nTest loi -> da chup man hinh: {duong_dan}")
