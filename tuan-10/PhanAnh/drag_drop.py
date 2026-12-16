import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_drag_and_drop_action_chains(driver):
    print("\n--- Bắt đầu test_drag_and_drop_action_chains ---")
    driver.get("https://the-internet.herokuapp.com/drag_and_drop")

    col_a = driver.find_element(By.ID, "column-a")
    col_b = driver.find_element(By.ID, "column-b")

    print("Trước khi kéo-thả -> Cột A:", col_a.text, "| Cột B:", col_b.text)

    # Kéo thả bằng ActionChains
    actions = ActionChains(driver)
    actions.drag_and_drop(col_a, col_b).perform()

    print("Sau khi kéo-thả (ActionChains) -> Cột A:", col_a.text, "| Cột B:", col_b.text)
    assert col_a.text == "B" and col_b.text == "A"
    print("Kết quả ActionChains: PASS")


def test_drag_and_drop_execute_script(driver):
    print("\n--- Bắt đầu test_drag_and_drop_execute_script ---")
    driver.get("https://the-internet.herokuapp.com/drag_and_drop")

    col_a = driver.find_element(By.ID, "column-a")
    col_b = driver.find_element(By.ID, "column-b")

    print("Trước khi kéo-thả -> Cột A:", col_a.text, "| Cột B:", col_b.text)

    # Mô phỏng kéo-thả HTML5 bằng execute_script (JavaScript)
    js_drag_and_drop = """
    const source = arguments[0];
    const target = arguments[1];
    const dataTransfer = new DataTransfer();
    source.dispatchEvent(new DragEvent('dragstart', { dataTransfer }));
    target.dispatchEvent(new DragEvent('drop', { dataTransfer }));
    source.dispatchEvent(new DragEvent('dragend', { dataTransfer }));
    """
    driver.execute_script(js_drag_and_drop, col_a, col_b)

    print("Sau khi kéo-thả (execute_script) -> Cột A:", col_a.text, "| Cột B:", col_b.text)
    assert col_a.text == "B" and col_b.text == "A"
    print("Kết quả execute_script: PASS")


if __name__ == "__main__":
    pytest.main(["-s", __file__])