import pytest
from selenium.common.exceptions import NoAlertPresentException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://the-internet.herokuapp.com/javascript_alerts"


def bam_nut_va_cho_alert(driver, ten_nut):
    # Bấm nút theo chữ hiển thị (XPath) rồi chờ hộp thoại JS xuất hiện (Explicit Wait)
    driver.find_element(By.XPATH, f"//button[text()='{ten_nut}']").click()
    alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
    print(f"Hop thoai hien noi dung: {alert.text}")
    return alert


def ket_qua(driver):
    # Dòng kết quả hiện dưới các nút sau khi đóng hộp thoại
    return driver.find_element(By.ID, "result").text


def test_js_alert_accept(driver):
    driver.get(URL)

    alert = bam_nut_va_cho_alert(driver, "Click for JS Alert")
    assert alert.text == "I am a JS Alert"

    # alert() chỉ có nút OK -> accept()
    alert.accept()
    print("Ket qua:", ket_qua(driver))
    assert ket_qua(driver) == "You successfully clicked an alert"


def test_js_confirm_accept(driver):
    driver.get(URL)

    alert = bam_nut_va_cho_alert(driver, "Click for JS Confirm")
    assert alert.text == "I am a JS Confirm"

    # Bấm OK
    alert.accept()
    print("Ket qua:", ket_qua(driver))
    assert ket_qua(driver) == "You clicked: Ok"


def test_js_confirm_dismiss(driver):
    driver.get(URL)

    alert = bam_nut_va_cho_alert(driver, "Click for JS Confirm")

    # Bấm Cancel -> dismiss()
    alert.dismiss()
    print("Ket qua:", ket_qua(driver))
    assert ket_qua(driver) == "You clicked: Cancel"


def test_js_prompt_nhap_chu(driver):
    driver.get(URL)

    alert = bam_nut_va_cho_alert(driver, "Click for JS Prompt")
    assert alert.text == "I am a JS prompt"

    # Gõ chữ vào ô nhập của prompt rồi bấm OK
    alert.send_keys("Dang")
    alert.accept()
    print("Ket qua:", ket_qua(driver))
    assert ket_qua(driver) == "You entered: Dang"


def test_js_prompt_dismiss(driver):
    driver.get(URL)

    alert = bam_nut_va_cho_alert(driver, "Click for JS Prompt")

    # Bấm Cancel thì prompt trả về null
    alert.dismiss()
    print("Ket qua:", ket_qua(driver))
    assert ket_qua(driver) == "You entered: null"


def test_khong_con_alert_sau_khi_dong(driver):
    driver.get(URL)

    bam_nut_va_cho_alert(driver, "Click for JS Alert").accept()

    # Hộp thoại đã đóng: chuyển sang alert lần nữa phải báo lỗi
    with pytest.raises(NoAlertPresentException):
        driver.switch_to.alert.text
    print("Khong con hop thoai nao - dung nhu mong doi")
