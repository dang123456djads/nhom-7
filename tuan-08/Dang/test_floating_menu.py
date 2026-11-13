import os

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from conftest import ANH

URL = "https://the-internet.herokuapp.com/floating_menu"


def vi_tri_cuon(driver):
    return driver.execute_script("return window.pageYOffset;")


def vi_tri_menu_tren_man_hinh(driver, menu):
    # Khoảng cách từ mép trên cửa sổ đến menu (tính theo vùng đang nhìn thấy)
    return driver.execute_script("return arguments[0].getBoundingClientRect().top;", menu)


def test_menu_luon_hien_khi_cuon(driver):
    driver.get(URL)

    menu = driver.find_element(By.ID, "menu")
    assert menu.is_displayed()
    print("Vi tri menu luc dau:", vi_tri_menu_tren_man_hinh(driver, menu))

    # Cuộn xuống cuối trang (nội dung trang rất dài)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    WebDriverWait(driver, 5).until(lambda d: vi_tri_cuon(d) > 0)
    print("Da cuon xuong, vi tri cuon =", vi_tri_cuon(driver))

    # Menu "nổi": vẫn hiển thị và vẫn nằm trong vùng nhìn thấy của cửa sổ
    chieu_cao_cua_so = driver.execute_script("return window.innerHeight;")
    tren = vi_tri_menu_tren_man_hinh(driver, menu)
    print(f"Vi tri menu sau khi cuon: {tren} (chieu cao cua so: {chieu_cao_cua_so})")
    assert menu.is_displayed()
    assert 0 <= tren < chieu_cao_cua_so

    # Chụp toàn màn hình và chụp riêng menu
    driver.save_screenshot(os.path.join(ANH, "floating_menu_sau_khi_cuon.png"))
    menu.screenshot(os.path.join(ANH, "floating_menu_phan_tu_menu.png"))
    print("Da chup man hinh trang va menu")


def test_bam_link_trong_menu_sau_khi_cuon(driver):
    driver.get(URL)

    # Menu có 4 liên kết
    links = driver.find_elements(By.CSS_SELECTOR, "#menu a")
    ten_links = [a.text for a in links]
    print("Cac link trong menu:", ten_links)
    assert ten_links == ["Home", "News", "Contact", "About"]

    # Cuộn xuống giữa trang rồi bấm từng link trong menu
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 2);")
    for ten in ["News", "Contact", "About"]:
        driver.find_element(By.LINK_TEXT, ten).click()
        print(f"Bam {ten} -> URL: {driver.current_url}")
        # Link trong menu chỉ đổi phần neo (#...) của địa chỉ trang
        assert driver.current_url.endswith("#" + ten.lower())
