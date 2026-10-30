
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time

# 1. Khoi tao trinh duyet
driver = webdriver.Chrome()

try:
    # 2. Mo trang web
    driver.get("https://the-internet.herokuapp.com/challenging_dom")

    driver.maximize_window()
    time.sleep(2)

    print("Da mo trang Challenging DOM")

    # 3. Tim phan tu bang ID
    content = driver.find_element(By.ID, "content")
    print("Tim thay phan tu ID:", content.get_attribute("id"))

    # 4. Tim tieu de bang Tag Name
    heading = driver.find_element(By.TAG_NAME, "h3")
    print("Tieu de:", heading.text)

    # 5. Tim cac nut bang Class Name
    buttons = driver.find_elements(By.CLASS_NAME, "button")

    print("So nut tim duoc:", len(buttons))

    for button in buttons:
        print("Ten nut:", button.text)

    # 6. Tim nut dau tien bang CSS Selector
    first_button = driver.find_element(
        By.CSS_SELECTOR, "a.button"
    )

    print("Nut dau tien:", first_button.text)

    # 7. Tim bang du lieu bang XPath
    # Luu y: Bang khong co ID table1
    table = driver.find_element(
        By.XPATH, "//table"
    )

    print("Da tim thay bang du lieu")

    # 8. Tim tat ca cac dong trong bang
    rows = driver.find_elements(
        By.XPATH, "//table/tbody/tr"
    )

    print("So dong trong bang:", len(rows))

    for row in rows:
        print("Du lieu:", row.text)

    # 9. Tim lien ket Edit bang Link Text
    edit_links = driver.find_elements(
        By.LINK_TEXT, "edit"
    )

    print("So lien ket Edit:", len(edit_links))

    # 10. Tim lien ket Delete bang Partial Link Text
    delete_links = driver.find_elements(
        By.PARTIAL_LINK_TEXT, "delete"
    )

    print("So lien ket Delete:", len(delete_links))

    # 11. Tim phan tu bang NAME
    try:
        name_element = driver.find_element(
            By.NAME, "username"
        )

        print("Tim thay phan tu NAME:", name_element)

    except NoSuchElementException:
        print("Khong co phan tu NAME=username tren trang")

    # 12. Kiem tra ket qua
    assert len(buttons) == 3, "So nut khong dung!"
    assert len(rows) == 10, "So dong trong bang khong dung!"
    assert len(edit_links) == 10, "So link Edit khong dung!"
    assert len(delete_links) == 10, "So link Delete khong dung!"

    print("Kiem tra cac Locator: PASS")

    # 13. Refresh trang
    driver.refresh()
    time.sleep(2)

    # 14. Kiem tra lai sau khi refresh
    rows_after_refresh = driver.find_elements(
        By.CSS_SELECTOR, "table tbody tr"
    )

    print("So dong sau khi refresh:", len(rows_after_refresh))

    assert len(rows_after_refresh) == 10

    print("Refresh va kiem tra du lieu: PASS")

finally:
    # 15. Dong trinh duyet
    driver.quit()
