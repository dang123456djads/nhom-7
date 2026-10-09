
from selenium import webdriver

#Khởi động trình duyệt
driver = webdriver.Chrome()

try:
    #Truy cập website "The Internet"
    driver.get("https://the-internet.herokuapp.com/")

		#Kiểm tra tiêu đề trang
    title = driver.titl
    print("Tiêu đề trang:", title)

		#Xác nhận smoke test
    assert title == "The Internet", "Tiêu đề trang không chính xác!"

    print("Smoke Test chạy thành công!")

		#Giữ trình duyệt mở để quan sát kết quả
    input("Nhấn Enter để đóng trình duyệt...")

finally:
    driver.quit()