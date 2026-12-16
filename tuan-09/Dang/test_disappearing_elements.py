import os

from selenium.webdriver.common.by import By

from conftest import ANH

URL = "https://the-internet.herokuapp.com/disappearing_elements"
LINK_CO_DINH = ["Home", "About", "Contact Us", "Portfolio"]
LINK_LUC_CO_LUC_KHONG = "Gallery"


def ten_cac_link(driver):
    return [a.text for a in driver.find_elements(By.CSS_SELECTOR, "ul li a")]


def test_cac_link_co_dinh_luon_co(driver):
    driver.get(URL)

    # Tải lại trang nhiều lần: 4 link cố định lần nào cũng phải có
    for lan in range(1, 6):
        ten = ten_cac_link(driver)
        print(f"Lan {lan}: {ten}")
        for link in LINK_CO_DINH:
            assert driver.find_element(By.LINK_TEXT, link).is_displayed()
        driver.refresh()


def test_link_gallery_luc_co_luc_khong(driver):
    driver.get(URL)

    # find_elements trả về danh sách rỗng khi không có -> dùng len() để đếm, không bị lỗi
    so_lan_co = 0
    for lan in range(1, 11):
        gallery = driver.find_elements(By.LINK_TEXT, LINK_LUC_CO_LUC_KHONG)
        assert len(gallery) in (0, 1)
        so_lan_co += len(gallery)
        # Menu chỉ có 4 hoặc 5 link
        assert len(ten_cac_link(driver)) == 4 + len(gallery)
        print(f"Lan {lan}: Gallery {'co' if gallery else 'khong co'}")
        driver.refresh()

    print(f"Gallery xuat hien {so_lan_co}/10 lan")
    driver.save_screenshot(os.path.join(ANH, "disappearing_elements_menu.png"))
