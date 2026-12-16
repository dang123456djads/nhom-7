"""6.4 Locators: tất cả cách tìm phần tử nằm ở đây, mỗi trang một lớp.

Giao diện web đổi thì chỉ sửa file này, không phải sửa test.
"""
from selenium.webdriver.common.by import By

BASE_URL = "https://the-internet.herokuapp.com"


# ---------- Đăng nhập ----------
class LoginPageLocators:
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    NUT_DANG_NHAP = (By.CSS_SELECTOR, "button[type='submit']")
    THONG_BAO = (By.ID, "flash")


class SecurePageLocators:
    TIEU_DE = (By.TAG_NAME, "h2")
    NUT_DANG_XUAT = (By.CSS_SELECTOR, "a[href='/logout']")


# ---------- T6: Xác định phần tử khó ----------
class AddRemoveElementsLocators:
    NUT_THEM = (By.XPATH, "//button[text()='Add Element']")
    NUT_XOA = (By.CSS_SELECTOR, "#elements button.added-manually")


class ChallengingDomLocators:
    NUT_BEN_TRAI = (By.CSS_SELECTOR, "div.large-2.columns a.button")


# ---------- T7: Hộp thoại JS & chuột phải ----------
class JavaScriptAlertsLocators:
    NUT_ALERT = (By.XPATH, "//button[text()='Click for JS Alert']")
    KET_QUA = (By.ID, "result")


class ContextMenuLocators:
    VUNG_CHUOT_PHAI = (By.ID, "hot-spot")


# ---------- T8: Cuộn trang & chụp màn hình ----------
class InfiniteScrollLocators:
    DOAN_VAN = (By.CSS_SELECTOR, ".jscroll-added")


class FloatingMenuLocators:
    MENU = (By.ID, "menu")


# ---------- T9: Phần tử lúc có lúc không ----------
class EntryAdLocators:
    HOP_QUANG_CAO = (By.CSS_SELECTOR, "#modal .modal")
    NUT_DONG = (By.CSS_SELECTOR, "#modal .modal-footer p")


class DisappearingElementsLocators:
    LINK_MENU = (By.CSS_SELECTOR, "div.example ul li a")


# ---------- T10: Kéo-thả ----------
class DragAndDropLocators:
    COT_A = (By.ID, "column-a")
    COT_B = (By.ID, "column-b")
    CHU_COT_A = (By.CSS_SELECTOR, "#column-a header")
    CHU_COT_B = (By.CSS_SELECTOR, "#column-b header")
