import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


@pytest.fixture
def driver(request):
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver

    # Hook kiểm tra nếu test bị lỗi (fail) sẽ tự động chụp màn hình
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        file_name = f"failed_{request.node.name}.png"
        driver.save_screenshot(file_name)
        print(f"[FAIL] Đã chụp màn hình lỗi: {file_name}")
    driver.quit()


# Pytest hook để lưu trạng thái pass/fail của test case
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


def test_infinite_scroll(driver):
    print("\n--- Bắt đầu test_infinite_scroll ---")
    driver.get("https://the-internet.herokuapp.com/infinite_scroll")
    print("URL hiện tại:", driver.current_url)

    # Đếm số đoạn văn ban đầu
    initial_paragraphs = driver.find_elements(By.CSS_SELECTOR, ".jscroll-added")
    print("Số đoạn ban đầu:", len(initial_paragraphs))

    # Cuộn xuống cuối trang bằng execute_script
    for i in range(3):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        print(f"Đã cuộn xuống lần {i + 1}...")
        time.sleep(1.5)  # Chờ nội dung mới tải xong

    # Kiểm tra số đoạn sau khi cuộn
    loaded_paragraphs = driver.find_elements(By.CSS_SELECTOR, ".jscroll-added")
    print("Số đoạn sau khi cuộn:", len(loaded_paragraphs))
    assert len(loaded_paragraphs) > len(initial_paragraphs)
    print("Kết quả kiểm tra số đoạn tăng thêm: PASS")

    # Chụp toàn bộ màn hình
    driver.save_screenshot("infinite_scroll_full.png")
    print("Đã lưu ảnh toàn màn hình: infinite_scroll_full.png")


def test_floating_menu(driver):
    print("\n--- Bắt đầu test_floating_menu ---")
    driver.get("https://the-internet.herokuapp.com/floating_menu")
    print("URL hiện tại:", driver.current_url)

    # Cuộn xuống giữa trang
    driver.execute_script("window.scrollTo(0, 1000);")
    print("Đã cuộn trang xuống 1000px.")
    time.sleep(0.5)

    # Kiểm tra menu nổi vẫn hiển thị sau khi cuộn
    menu = driver.find_element(By.ID, "menu")
    is_visible = menu.is_displayed()
    print("Menu nổi có hiển thị không:", is_visible)
    assert is_visible, "Floating menu phải luôn hiển thị khi cuộn!"

    # Chụp ảnh riêng phần tử menu
    menu.screenshot("floating_menu_element.png")
    print("Đã lưu ảnh phần tử menu: floating_menu_element.png")

    # Nhấn vào một mục trong menu và kiểm tra current_url thay đổi
    home_link = driver.find_element(By.LINK_TEXT, "Home")
    home_link.click()
    print("URL sau khi click Home:", driver.current_url)
    assert "#home" in driver.current_url
    print("Kết quả kiểm tra điều hướng #home: PASS")