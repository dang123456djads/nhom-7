import pytest
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://the-internet.herokuapp.com/context_menu"


def test_chuot_phai_hien_alert(driver):
    driver.get(URL)

    # Ô vuông nét đứt cần bấm chuột phải
    hot_spot = driver.find_element(By.ID, "hot-spot")

    # Dùng ActionChains để bấm chuột phải (context_click) rồi perform()
    ActionChains(driver).context_click(hot_spot).perform()
    print("Da bam chuot phai vao o hot-spot")

    # Trang bắt sự kiện chuột phải và bật alert -> chờ alert xuất hiện
    alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
    print("Hop thoai hien noi dung:", alert.text)
    assert alert.text == "You selected a context menu"

    alert.accept()

    # Sau khi đóng alert, không còn hộp thoại nào
    assert not EC.alert_is_present()(driver)
    print("Da dong hop thoai")


def test_chuot_trai_khong_hien_alert(driver):
    driver.get(URL)

    hot_spot = driver.find_element(By.ID, "hot-spot")

    # Bấm chuột trái bình thường thì trang không bật alert
    ActionChains(driver).click(hot_spot).perform()
    print("Da bam chuot trai vao o hot-spot")

    # Chờ 2 giây không thấy alert -> TimeoutException
    with pytest.raises(TimeoutException):
        WebDriverWait(driver, 2).until(EC.alert_is_present())
    print("Khong co hop thoai - dung nhu mong doi")


def test_chuot_phai_ngoai_o_khong_hien_alert(driver):
    driver.get(URL)

    # Bấm chuột phải vào tiêu đề (nằm ngoài ô hot-spot)
    tieu_de = driver.find_element(By.TAG_NAME, "h3")
    ActionChains(driver).context_click(tieu_de).perform()
    print("Da bam chuot phai vao tieu de:", tieu_de.text)

    with pytest.raises(TimeoutException):
        WebDriverWait(driver, 2).until(EC.alert_is_present())
    print("Khong co hop thoai - dung nhu mong doi")
