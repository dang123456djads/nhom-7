
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time

# 1. Khoi tao trinh duyet
driver = webdriver.Chrome()

try:
    # 2. Mo trang web
    driver.get("https://the-internet.herokuapp.com/add_remove_elements/")

    driver.maximize_window()
    time.sleep(2)

    print("Da mo trang Add/Remove Elements")

    # 3. Tim nut Add Element bang XPath
    add_button = driver.find_element(
        By.XPATH, "//button[text()='Add Element']"
    )

    # 4. Click Add Element 5 lan
    for i in range(5):
        add_button.click()
        print(f"Da them phan tu thu {i + 1}")

    time.sleep(1)

    # 5. Tim tat ca cac nut Delete bang Class Name
    delete_buttons = driver.find_elements(
        By.CLASS_NAME, "added-manually"
    )

    print("So nut Delete hien tai:", len(delete_buttons))

    # 6. Kiem tra so luong phan tu
    assert len(delete_buttons) == 5, "So luong phan tu khong dung!"

    print("Kiem tra them phan tu: PASS")

    # 7. Xoa lan luot cac nut Delete
    for i in range(5):

        # Tim lai danh sach sau moi lan xoa
        delete_buttons = driver.find_elements(
            By.CSS_SELECTOR, "button.added-manually"
        )

        # Xoa phan tu dau tien
        delete_buttons[0].click()

        print(f"Da xoa phan tu thu {i + 1}")

    time.sleep(1)

    # 8. Kiem tra sau khi xoa
    remaining_buttons = driver.find_elements(
        By.TAG_NAME, "button"
    )

    print("So nut con lai:", len(remaining_buttons))

    assert len(remaining_buttons) == 1, "Xoa phan tu that bai!"

    print("Kiem tra xoa phan tu: PASS")

    # 9. Thu nghiem NoSuchElementException
    try:
        driver.find_element(
            By.CLASS_NAME, "added-manually"
        )

    except NoSuchElementException:
        print("Khong tim thay nut Delete - dung nhu mong doi")

    # 10. Refresh trang
    driver.refresh()
    time.sleep(2)

    # 11. Kiem tra sau khi refresh
    buttons_after_refresh = driver.find_elements(
        By.CLASS_NAME, "added-manually"
    )

    assert len(buttons_after_refresh) == 0

    print("Refresh trang thanh cong: PASS")

finally:
    # 12. Dong trinh duyet
    driver.quit()
