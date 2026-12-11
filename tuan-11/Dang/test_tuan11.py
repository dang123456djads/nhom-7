"""6.1 Test case: test chỉ gọi hàm của Page rồi assert, không có locator hay find_element.

Chạy: pytest test_tuan11.py -v --html=bao_cao/lan_1.html --self-contained-html
"""
import os

import pytest

from page import (AddRemoveElementsPage, ChallengingDomPage, ContextMenuPage,
                  DisappearingElementsPage, DragAndDropPage, EntryAdPage,
                  FloatingMenuPage, InfiniteScrollPage, JavaScriptAlertsPage)

# Tài khoản mẫu do chính trang the-internet.herokuapp.com/login công bố công khai
TEN_DUNG = "tomsmith"
MAT_KHAU_DUNG = "SuperSecretPassword!"
ANH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "anh")


# ---------- Đăng nhập ----------
def test_dang_nhap_thanh_cong(login_page):
    secure_page = login_page.dang_nhap_thanh_cong(TEN_DUNG, MAT_KHAU_DUNG)

    assert secure_page.url.endswith("/secure")
    assert secure_page.tieu_de == "Secure Area"


@pytest.mark.parametrize("ten, mat_khau, thong_bao_loi", [
    ("sai_ten", MAT_KHAU_DUNG, "Your username is invalid!"),
    (TEN_DUNG, "sai_mat_khau", "Your password is invalid!"),
])
def test_dang_nhap_that_bai(login_page, ten, mat_khau, thong_bao_loi):
    login_page.dang_nhap(ten, mat_khau)

    assert login_page.url.endswith("/login")
    assert thong_bao_loi in login_page.thong_bao


def test_dang_xuat(login_page):
    secure_page = login_page.dang_nhap_thanh_cong(TEN_DUNG, MAT_KHAU_DUNG)
    login_page = secure_page.dang_xuat()

    assert "You logged out of the secure area!" in login_page.thong_bao


# ---------- T6: Xác định phần tử khó ----------
def test_them_va_xoa_nut(driver):
    trang = AddRemoveElementsPage(driver).mo_trang()

    trang.them_nut(3)
    assert trang.so_nut_xoa() == 3

    trang.xoa_nut_dau()
    assert trang.so_nut_xoa() == 2


def test_id_nut_doi_sau_khi_bam(driver):
    trang = ChallengingDomPage(driver).mo_trang()
    id_cu = trang.id_nut_dau()

    trang.bam_nut_dau()
    assert trang.id_nut_dau() != id_cu


# ---------- T7: Hộp thoại JS & chuột phải ----------
def test_js_alert(driver):
    trang = JavaScriptAlertsPage(driver).mo_trang()
    hop_thoai = trang.mo_js_alert()

    assert hop_thoai.text == "I am a JS Alert"
    hop_thoai.accept()
    assert trang.ket_qua == "You successfully clicked an alert"


def test_chuot_phai_hien_alert(driver):
    trang = ContextMenuPage(driver).mo_trang()
    hop_thoai = trang.chuot_phai_vao_o()

    assert hop_thoai.text == "You selected a context menu"
    hop_thoai.accept()


# ---------- T8: Cuộn trang & chụp màn hình ----------
def test_cuon_vo_tan_tai_them_doan_van(driver):
    trang = InfiniteScrollPage(driver).mo_trang()
    trang.cuon_va_cho_doan_moi()
    ban_dau = trang.so_doan_van()

    trang.cuon_va_cho_doan_moi()
    assert trang.so_doan_van() > ban_dau


def test_menu_noi_van_trong_man_hinh_khi_cuon(driver):
    trang = FloatingMenuPage(driver).mo_trang()
    trang.cuon_xuong_cuoi()

    assert trang.menu_nam_trong_man_hinh()
    trang.chup_man_hinh(os.path.join(ANH, "t08_menu_noi_khi_cuon.png"))


# ---------- T9: Phần tử lúc có lúc không ----------
def test_quang_cao_hien_va_dong_duoc(driver):
    trang = EntryAdPage(driver).mo_trang()
    assert trang.quang_cao_hien()

    trang.dong_quang_cao()
    assert not trang.quang_cao_hien(1)


def test_cac_link_co_dinh_luon_co(driver):
    trang = DisappearingElementsPage(driver).mo_trang()

    for _ in range(3):
        ten = trang.ten_cac_link()
        assert ten[:4] == ["Home", "About", "Contact Us", "Portfolio"]
        trang.tai_lai()


# ---------- T10: Kéo-thả ----------
def test_keo_a_sang_b(driver):
    trang = DragAndDropPage(driver).mo_trang()
    assert trang.chu_cac_cot() == ("A", "B")

    trang.keo_a_sang_b()
    assert trang.chu_cac_cot() == ("B", "A")
