import os

import pytest
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from conftest import ANH

URL = "https://the-internet.herokuapp.com/entry_ad"
HOP_QUANG_CAO = (By.ID, "modal")
TIEU_DE = (By.CSS_SELECTOR, "#modal .modal-title h3")
NUT_DONG = (By.CSS_SELECTOR, "#modal .modal-footer p")


def test_quang_cao_hien_va_dong_duoc(driver):
    driver.get(URL)

    # Quảng cáo hiện ra sau một lúc (không cố định) -> chờ đến khi nhìn thấy
    hop = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(HOP_QUANG_CAO))
    tieu_de = driver.find_element(*TIEU_DE).text
    print("Tieu de quang cao:", tieu_de)
    assert hop.is_displayed()
    assert tieu_de == "THIS IS A MODAL WINDOW"
    driver.save_screenshot(os.path.join(ANH, "entry_ad_quang_cao_hien.png"))

    # Bấm Close -> chờ hộp quảng cáo ẩn hẳn
    driver.find_element(*NUT_DONG).click()
    WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(HOP_QUANG_CAO))
    assert not driver.find_element(*HOP_QUANG_CAO).is_displayed()
    print("Da dong quang cao")


def test_bam_click_here_thi_quang_cao_hien_lai(driver):
    driver.get(URL)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(HOP_QUANG_CAO))
    driver.find_element(*NUT_DONG).click()
    WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(HOP_QUANG_CAO))

    # Link "click here" bật lại quảng cáo; tải lại trang thì quảng cáo hiện ra lần nữa
    driver.find_element(By.ID, "restart-ad").click()
    driver.refresh()
    hop = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(HOP_QUANG_CAO))
    assert hop.is_displayed()
    print("Bam click here + tai lai trang: quang cao hien lai")


def test_quang_cao_da_dong_thi_khong_hien_nua(driver):
    driver.get(URL)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(HOP_QUANG_CAO))
    driver.find_element(*NUT_DONG).click()
    WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(HOP_QUANG_CAO))

    # Quảng cáo đã ẩn: chờ nó hiện trong 2 giây sẽ bị TimeoutException
    with pytest.raises(TimeoutException):
        WebDriverWait(driver, 2).until(EC.visibility_of_element_located(HOP_QUANG_CAO))
    print("Quang cao da an -> cho hien thi bi TimeoutException")
