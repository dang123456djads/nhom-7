"""T10 - Kéo-thả HTML5 (Drag and Drop)"""
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://the-internet.herokuapp.com/drag_and_drop"

# Giả lập các sự kiện kéo-thả HTML5 bằng JavaScript
HTML5_DND_JS = """
const source = arguments[0], target = arguments[1];
const dataTransfer = new DataTransfer();
function fire(element, type) {
  element.dispatchEvent(new DragEvent(type,
    {bubbles: true, cancelable: true, dataTransfer: dataTransfer}));
}
fire(source, 'dragstart');
fire(target, 'dragenter');
fire(target, 'dragover');
fire(target, 'drop');
fire(source, 'dragend');
"""


def headers(driver):
    """Tiêu đề hai cột theo thứ tự (trái, phải)."""
    return (driver.find_element(By.ID, "column-a").text,
            driver.find_element(By.ID, "column-b").text)


def main():
    driver = webdriver.Chrome()
    try:
        wait = WebDriverWait(driver, 5)
        driver.get(URL)

        source = driver.find_element(By.ID, "column-a")
        target = driver.find_element(By.ID, "column-b")
        before = headers(driver)
        swapped = (before[1], before[0])
        print("Ban đầu:", before)

        # Cách 1: ActionChains
        ActionChains(driver).drag_and_drop(source, target).perform()
        try:
            wait.until(lambda d: headers(d) == swapped)
            print("ActionChains hoạt động:", headers(driver))
        except TimeoutException:
            # Một số trình duyệt/driver không kích hoạt được sự kiện HTML5
            print("ActionChains không đổi được cột, chuyển sang JavaScript")
            driver.execute_script(HTML5_DND_JS, source, target)
            wait.until(lambda d: headers(d) == swapped)

        # Cách 2: execute_script, kéo lần nữa để đổi về như cũ
        driver.execute_script(HTML5_DND_JS, source, target)
        wait.until(lambda d: headers(d) == before)
        print("Sau khi kéo bằng JavaScript:", headers(driver))
        print("T10: PASS")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
