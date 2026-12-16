import os

from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By

from conftest import ANH

URL = "https://the-internet.herokuapp.com/drag_and_drop"

# JavaScript giả lập kéo-thả HTML5: tạo các sự kiện dragstart → dragenter → dragover → drop → dragend
JS_KEO_THA = """
var nguon = arguments[0], dich = arguments[1];
var du_lieu = new DataTransfer();
function phat(phan_tu, loai) {
    phan_tu.dispatchEvent(new DragEvent(loai, {bubbles: true, cancelable: true, dataTransfer: du_lieu}));
}
phat(nguon, 'dragstart');
phat(dich, 'dragenter');
phat(dich, 'dragover');
phat(dich, 'drop');
phat(nguon, 'dragend');
"""


def chu_cac_cot(driver):
    a = driver.find_element(By.ID, "column-a").text
    b = driver.find_element(By.ID, "column-b").text
    return a, b


def test_keo_a_sang_b_bang_action_chains(driver):
    driver.get(URL)
    assert chu_cac_cot(driver) == ("A", "B")

    cot_a = driver.find_element(By.ID, "column-a")
    cot_b = driver.find_element(By.ID, "column-b")
    ActionChains(driver).drag_and_drop(cot_a, cot_b).perform()

    print("Sau khi keo bang ActionChains:", chu_cac_cot(driver))
    assert chu_cac_cot(driver) == ("B", "A")
    driver.save_screenshot(os.path.join(ANH, "drag_and_drop_sau_khi_keo.png"))


def test_keo_tha_bang_javascript_hai_lan(driver):
    driver.get(URL)
    cot_a = driver.find_element(By.ID, "column-a")
    cot_b = driver.find_element(By.ID, "column-b")

    # Lần 1: kéo A sang B -> hai cột đổi chữ
    driver.execute_script(JS_KEO_THA, cot_a, cot_b)
    print("Sau lan keo 1:", chu_cac_cot(driver))
    assert chu_cac_cot(driver) == ("B", "A")

    # Lần 2: kéo ngược lại -> trở về như ban đầu
    driver.execute_script(JS_KEO_THA, cot_b, cot_a)
    print("Sau lan keo 2:", chu_cac_cot(driver))
    assert chu_cac_cot(driver) == ("A", "B")
