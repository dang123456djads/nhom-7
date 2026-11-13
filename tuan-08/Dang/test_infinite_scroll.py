import os

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from conftest import ANH

URL = "https://the-internet.herokuapp.com/infinite_scroll"
DOAN_VAN = (By.CSS_SELECTOR, ".jscroll-added")


def so_doan_van(driver):
    # Mỗi lần trang tải thêm sẽ chèn một khối có class "jscroll-added"
    return len(driver.find_elements(*DOAN_VAN))


def vi_tri_cuon(driver):
    # Lấy vị trí cuộn dọc hiện tại của trang bằng JavaScript
    return driver.execute_script("return window.pageYOffset;")


def cuon_xuong_day(driver):
    # Cuộn tới cuối trang bằng JavaScript (trả về None để dùng trong điều kiện chờ)
    driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight);")


def test_cuon_xuong_tai_them_noi_dung(driver):
    driver.get(URL)

    # Chờ khối văn bản đầu tiên được tải
    WebDriverWait(driver, 10).until(EC.presence_of_element_located(DOAN_VAN))
    ban_dau = so_doan_van(driver)
    print("So doan van ban dau:", ban_dau)

    # Cuộn xuống cuối trang 3 lần, mỗi lần chờ trang tải thêm đoạn mới.
    # Khối mới được chèn trước rồi mới có nội dung (trang chưa cao thêm ngay),
    # nên trong lúc chờ cứ mỗi lần kiểm tra lại cuộn xuống đáy một lần nữa.
    for lan in range(1, 4):
        truoc = so_doan_van(driver)
        WebDriverWait(driver, 10).until(lambda d: cuon_xuong_day(d) or so_doan_van(d) > truoc)
        print(f"Lan cuon {lan}: {so_doan_van(driver)} doan van, vi tri cuon = {vi_tri_cuon(driver)}")

    # Số đoạn phải tăng thêm ít nhất 3, trang đã cuộn khỏi đầu
    assert so_doan_van(driver) >= ban_dau + 3
    assert vi_tri_cuon(driver) > 0

    # Cuộn vô tận không đổi địa chỉ trang
    print("URL hien tai:", driver.current_url)
    assert driver.current_url.endswith("/infinite_scroll")

    # Chụp toàn màn hình sau khi cuộn
    driver.save_screenshot(os.path.join(ANH, "infinite_scroll_sau_khi_cuon.png"))

    # Lấy đoạn cuối đã có chữ (khối mới nhất có thể vẫn đang "Loading..."),
    # đưa vào giữa màn hình rồi chụp riêng phần tử đó
    da_tai = [p for p in driver.find_elements(*DOAN_VAN) if "Loading" not in p.text]
    doan_cuoi = da_tai[-1]
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", doan_cuoi)
    assert doan_cuoi.is_displayed()
    doan_cuoi.screenshot(os.path.join(ANH, "infinite_scroll_doan_cuoi.png"))
    print("Da chup man hinh trang va doan van cuoi")


def test_cuon_len_dau_trang(driver):
    driver.get(URL)
    WebDriverWait(driver, 10).until(EC.presence_of_element_located(DOAN_VAN))

    # Cuộn xuống rồi cuộn ngược lên đầu trang
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    WebDriverWait(driver, 5).until(lambda d: vi_tri_cuon(d) > 0)
    print("Vi tri sau khi cuon xuong:", vi_tri_cuon(driver))

    driver.execute_script("window.scrollTo(0, 0);")
    WebDriverWait(driver, 5).until(lambda d: vi_tri_cuon(d) == 0)
    print("Vi tri sau khi cuon len:", vi_tri_cuon(driver))

    # Về đầu trang thì tiêu đề phải hiển thị
    tieu_de = driver.find_element(By.TAG_NAME, "h3")
    assert tieu_de.is_displayed()
    assert tieu_de.text == "Infinite Scroll"
    print("Tieu de hien thi:", tieu_de.text)
