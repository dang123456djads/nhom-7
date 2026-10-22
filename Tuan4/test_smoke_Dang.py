"""
Bài tập Selenium Python - Locating Elements (mục 4.1 -> 4.7, 7.1, 7.5, 8.2)
Trang: https://the-internet.herokuapp.com/add_remove_elements/
       https://the-internet.herokuapp.com/challenging_dom

Cài đặt:  pip install selenium
Chạy:     python bai_tap_locators.py
"""
import time

from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By

BASE = "https://the-internet.herokuapp.com"


def title(text):
    print("\n" + "=" * 60)
    print(text)
    print("=" * 60)


# ----------------------------------------------------------------------
# BÀI 1: /add_remove_elements/
# ----------------------------------------------------------------------
def bai_1(driver):
    title("BÀI 1: /add_remove_elements/")
    driver.get(BASE + "/add_remove_elements/")

    # 4.5 By Tag Name: tiêu đề h3
    h3 = driver.find_element(By.TAG_NAME, "h3")
    print("[TAG_NAME] h3 =", h3.text)

    # 4.1 By Id: div chứa các nút Delete được thêm vào
    container = driver.find_element(By.ID, "elements")
    print("[ID] div#elements có", len(container.find_elements(By.TAG_NAME, "button")), "nút")

    # 4.2 By Name: trang này chỉ có thẻ <meta name="viewport">
    meta = driver.find_element(By.NAME, "viewport")
    print("[NAME] meta viewport content =", meta.get_attribute("content"))

    # 4.3 By XPath: nút Add Element
    btn_add = driver.find_element(By.XPATH, "//button[text()='Add Element']")
    print("[XPATH] Tìm thấy nút:", btn_add.text)

    # 4.7 By CSS Selector: cũng là nút Add Element
    btn_add_css = driver.find_element(By.CSS_SELECTOR, "button[onclick='addElement()']")
    print("[CSS_SELECTOR] Cùng một nút?", btn_add == btn_add_css)

    # Bấm Add 3 lần
    for _ in range(3):
        btn_add.click()

    # 4.6 By Class Name + find_elements: đếm nút Delete
    deletes = driver.find_elements(By.CLASS_NAME, "added-manually")
    print("[CLASS_NAME] Số nút Delete sau khi thêm 3 lần:", len(deletes))

    # Xoá 1 nút bằng CSS selector, đếm lại
    driver.find_element(By.CSS_SELECTOR, "#elements .added-manually").click()
    print("[CSS_SELECTOR] Sau khi xoá 1 nút còn:",
          len(driver.find_elements(By.CLASS_NAME, "added-manually")))

    # 4.4 By Link Text / Partial Link Text: link ở footer
    link = driver.find_element(By.LINK_TEXT, "Elemental Selenium")
    print("[LINK_TEXT] href =", link.get_attribute("href"))
    link2 = driver.find_element(By.PARTIAL_LINK_TEXT, "Elemental")
    print("[PARTIAL_LINK_TEXT] text =", link2.text)

    # refresh: các nút Delete bị mất, tìm bằng find_element sẽ báo lỗi
    driver.refresh()
    time.sleep(1)
    print("[refresh] Số nút Delete sau refresh:",
          len(driver.find_elements(By.CLASS_NAME, "added-manually")))
    # 7.1 Exceptions: NoSuchElementException
    try:
        driver.find_element(By.CLASS_NAME, "added-manually")
    except NoSuchElementException:
        print("[NoSuchElementException] Không còn nút Delete nào sau khi refresh")


# ----------------------------------------------------------------------
# BÀI 2: /challenging_dom
# ----------------------------------------------------------------------
def lay_3_nut(driver):
    """Lấy 3 nút bên trái. Phải tìm lại mỗi lần vì trang vẽ lại DOM sau khi bấm."""
    # 4.7 By CSS Selector + find_elements
    return driver.find_elements(By.CSS_SELECTOR, "a.button")


def bai_2(driver):
    title("BÀI 2: /challenging_dom")
    driver.get(BASE + "/challenging_dom")

    # 4.5 By Tag Name
    print("[TAG_NAME] h3 =", driver.find_element(By.TAG_NAME, "h3").text)

    # --- Ba nút bên trái ---
    buttons = lay_3_nut(driver)
    print("[CSS_SELECTOR] Số nút:", len(buttons))

    # 4.6 By Class Name (chỉ nhận MỘT tên class, không được viết "button alert")
    btn_blue = driver.find_element(By.CLASS_NAME, "button")
    btn_red = driver.find_element(By.CLASS_NAME, "alert")
    btn_green = driver.find_element(By.CLASS_NAME, "success")
    print("[CLASS_NAME] Xanh:", btn_blue.text, "| Đỏ:", btn_red.text, "| Xanh lá:", btn_green.text)

    # 4.3 By XPath: tìm theo vị trí
    btn_2 = driver.find_element(By.XPATH, "(//a[contains(@class,'button')])[2]")
    print("[XPATH] Nút thứ 2 =", btn_2.text)

    # id của nút thay đổi sau mỗi lần bấm -> không nên dùng By.ID cho nút
    ids_truoc = [b.get_attribute("id") for b in lay_3_nut(driver)]
    btn_blue.click()
    ids_sau = [b.get_attribute("id") for b in lay_3_nut(driver)]
    print("[ID] id trước khi bấm:", ids_truoc)
    print("[ID] id sau khi bấm  :", ids_sau)

    # 4.1 By Id: canvas có id cố định
    canvas = driver.find_element(By.ID, "canvas")
    print("[ID] canvas kích thước:", canvas.size)

    # --- Bảng ---
    table = driver.find_element(By.TAG_NAME, "table")
    headers = [th.text for th in table.find_elements(By.CSS_SELECTOR, "thead th")]
    print("[CSS_SELECTOR] Tiêu đề cột:", headers)

    rows = table.find_elements(By.CSS_SELECTOR, "tbody tr")
    print("[CSS_SELECTOR] Số dòng:", len(rows))

    # 4.3 By XPath: ô dòng 3, cột 2 (XPath trong Selenium dùng XPath 1.0 của trình duyệt)
    cell = driver.find_element(By.XPATH, "//table/tbody/tr[3]/td[2]")
    print("[XPATH] Dòng 3 cột 2 =", cell.text)

    # XPath theo nội dung: lấy cả dòng chứa 'Iuvaret5'
    row = driver.find_element(By.XPATH, "//td[text()='Iuvaret5']/parent::tr")
    print("[XPATH] Dòng chứa Iuvaret5:", [td.text for td in row.find_elements(By.TAG_NAME, "td")])

    # 4.4 By Link Text / Partial Link Text: link edit và delete
    edits = driver.find_elements(By.LINK_TEXT, "edit")
    dels = driver.find_elements(By.PARTIAL_LINK_TEXT, "del")
    print("[LINK_TEXT] Số link edit:", len(edits), "| [PARTIAL_LINK_TEXT] Số link delete:", len(dels))
    print("[LINK_TEXT] href link edit đầu tiên:", edits[0].get_attribute("href"))

    # 4.2 By Name: trang này chỉ có meta viewport
    print("[NAME] viewport =", driver.find_element(By.NAME, "viewport").get_attribute("content"))

    # 7.5 + 7.1: refresh rồi thử tìm phần tử không tồn tại
    driver.refresh()
    time.sleep(1)
    ids_refresh = [b.get_attribute("id") for b in lay_3_nut(driver)]
    print("[refresh] id sau khi refresh:", ids_refresh)
    try:
        driver.find_element(By.ID, "khong_ton_tai")
    except NoSuchElementException:
        print("[NoSuchElementException] Không tìm thấy id='khong_ton_tai'")


if __name__ == "__main__":
    driver = webdriver.Chrome()   # Selenium 4.6+ tự tải chromedriver
    driver.maximize_window()
    try:
        bai_1(driver)
        bai_2(driver)
    finally:
        time.sleep(2)
        driver.quit()