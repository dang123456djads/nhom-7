"""6.2 Page object classes: BasePage, LoginPage và một lớp <Trang>Page cho mỗi trang của team."""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from element import BasePageElement
from locators import (BASE_URL, AddRemoveElementsLocators, ChallengingDomLocators,
                      ContextMenuLocators, DisappearingElementsLocators,
                      DragAndDropLocators, EntryAdLocators, FloatingMenuLocators,
                      InfiniteScrollLocators, JavaScriptAlertsLocators,
                      LoginPageLocators, SecurePageLocators)


class BasePage:
    """Lớp cha của mọi trang: giữ driver, mọi thao tác tìm/bấm đều chờ bằng WebDriverWait."""
    PATH = ""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def mo_trang(self):
        self.driver.get(BASE_URL + self.PATH)
        return self

    @property
    def url(self):
        return self.driver.current_url

    def tim(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def tim_tat_ca(self, locator):
        return self.driver.find_elements(*locator)

    def bam(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def lay_chu(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def dang_hien_thi(self, locator, thoi_gian=5):
        try:
            WebDriverWait(self.driver, thoi_gian).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def cho_hop_thoai(self):
        return self.wait.until(EC.alert_is_present())

    def chay_js(self, script, *args):
        return self.driver.execute_script(script, *args)

    def chup_man_hinh(self, duong_dan):
        self.driver.save_screenshot(duong_dan)


# ---------- Đăng nhập ----------
class OTenDangNhap(BasePageElement):
    locator = LoginPageLocators.USERNAME


class OMatKhau(BasePageElement):
    locator = LoginPageLocators.PASSWORD


class LoginPage(BasePage):
    PATH = "/login"
    ten_dang_nhap = OTenDangNhap()
    mat_khau = OMatKhau()

    def dang_nhap(self, ten, mat_khau):
        self.ten_dang_nhap = ten
        self.mat_khau = mat_khau
        self.bam(LoginPageLocators.NUT_DANG_NHAP)
        return self

    def dang_nhap_thanh_cong(self, ten, mat_khau):
        self.dang_nhap(ten, mat_khau)
        self.wait.until(EC.url_contains("/secure"))
        return SecurePage(self.driver)

    @property
    def thong_bao(self):
        return self.lay_chu(LoginPageLocators.THONG_BAO)


class SecurePage(BasePage):
    PATH = "/secure"

    @property
    def tieu_de(self):
        return self.lay_chu(SecurePageLocators.TIEU_DE)

    def dang_xuat(self):
        self.bam(SecurePageLocators.NUT_DANG_XUAT)
        self.wait.until(EC.url_contains("/login"))
        return LoginPage(self.driver)


# ---------- T6: Xác định phần tử khó ----------
class AddRemoveElementsPage(BasePage):
    PATH = "/add_remove_elements/"

    def them_nut(self, so_lan):
        for _ in range(so_lan):
            self.bam(AddRemoveElementsLocators.NUT_THEM)
        return self

    def so_nut_xoa(self):
        return len(self.tim_tat_ca(AddRemoveElementsLocators.NUT_XOA))

    def xoa_nut_dau(self):
        nut = self.tim_tat_ca(AddRemoveElementsLocators.NUT_XOA)[0]
        nut.click()
        self.wait.until(EC.staleness_of(nut))  # chờ nút bị gỡ hẳn khỏi trang
        return self


class ChallengingDomPage(BasePage):
    PATH = "/challenging_dom"

    def id_nut_dau(self):
        return self.tim(ChallengingDomLocators.NUT_BEN_TRAI).get_attribute("id")

    def bam_nut_dau(self):
        nut = self.tim(ChallengingDomLocators.NUT_BEN_TRAI)
        nut.click()
        # Bấm xong trang vẽ lại nút mới: chờ nút cũ "stale" rồi mới tìm lại
        self.wait.until(EC.staleness_of(nut))
        return self


# ---------- T7: Hộp thoại JS & chuột phải ----------
class JavaScriptAlertsPage(BasePage):
    PATH = "/javascript_alerts"

    def mo_js_alert(self):
        self.bam(JavaScriptAlertsLocators.NUT_ALERT)
        return self.cho_hop_thoai()

    @property
    def ket_qua(self):
        return self.lay_chu(JavaScriptAlertsLocators.KET_QUA)


class ContextMenuPage(BasePage):
    PATH = "/context_menu"

    def chuot_phai_vao_o(self):
        o = self.tim(ContextMenuLocators.VUNG_CHUOT_PHAI)
        ActionChains(self.driver).context_click(o).perform()
        return self.cho_hop_thoai()


# ---------- T8: Cuộn trang & chụp màn hình ----------
class InfiniteScrollPage(BasePage):
    PATH = "/infinite_scroll"

    def so_doan_van(self):
        return len(self.tim_tat_ca(InfiniteScrollLocators.DOAN_VAN))

    def cuon_va_cho_doan_moi(self):
        self.tim(InfiniteScrollLocators.DOAN_VAN)
        truoc = self.so_doan_van()
        # Mỗi lần kiểm tra lại cuộn xuống đáy, đến khi có thêm đoạn văn mới
        self.wait.until(lambda d: self.chay_js(
            "window.scrollTo(0, document.body.scrollHeight);") or self.so_doan_van() > truoc)
        return self


class FloatingMenuPage(BasePage):
    PATH = "/floating_menu"

    def cuon_xuong_cuoi(self):
        self.tim(FloatingMenuLocators.MENU)
        self.chay_js("window.scrollTo(0, document.body.scrollHeight);")
        self.wait.until(lambda d: self.chay_js("return window.pageYOffset;") > 0)
        return self

    def menu_nam_trong_man_hinh(self):
        menu = self.tim(FloatingMenuLocators.MENU)
        tren = self.chay_js("return arguments[0].getBoundingClientRect().top;", menu)
        return menu.is_displayed() and 0 <= tren < self.chay_js("return window.innerHeight;")


# ---------- T9: Phần tử lúc có lúc không ----------
class EntryAdPage(BasePage):
    PATH = "/entry_ad"

    def quang_cao_hien(self, thoi_gian=5):
        return self.dang_hien_thi(EntryAdLocators.HOP_QUANG_CAO, thoi_gian)

    def dong_quang_cao(self):
        self.bam(EntryAdLocators.NUT_DONG)
        self.wait.until(EC.invisibility_of_element_located(EntryAdLocators.HOP_QUANG_CAO))
        return self


class DisappearingElementsPage(BasePage):
    PATH = "/disappearing_elements"

    def ten_cac_link(self):
        self.tim(DisappearingElementsLocators.LINK_MENU)
        return [a.text for a in self.tim_tat_ca(DisappearingElementsLocators.LINK_MENU)]

    def tai_lai(self):
        self.driver.refresh()
        return self


# ---------- T10: Kéo-thả HTML5 ----------
class DragAndDropPage(BasePage):
    PATH = "/drag_and_drop"

    def chu_cac_cot(self):
        return self.lay_chu(DragAndDropLocators.CHU_COT_A), self.lay_chu(DragAndDropLocators.CHU_COT_B)

    def keo_a_sang_b(self):
        nguon = self.tim(DragAndDropLocators.COT_A)
        dich = self.tim(DragAndDropLocators.COT_B)
        ActionChains(self.driver).drag_and_drop(nguon, dich).perform()
        return self
