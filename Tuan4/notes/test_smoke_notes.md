BÀI THỰC HÀNH TUẦN 4 – SELENIUM SMOKE TEST

1. Cài đặt môi trường
- Sử dụng Python 3.14.8.
- Cài đặt thư viện Selenium bằng pip.
- Sử dụng Visual Studio Code để viết và chạy chương trình Python.
- Kiểm tra Selenium hoạt động bằng cách chạy chương trình và mở trình duyệt Chrome.

2. Thực hiện Smoke Test
- Tạo file test_smoke.py.
- Sử dụng Selenium WebDriver để khởi động trình duyệt Chrome.
- Truy cập website: https://the-internet.herokuapp.com/
- Kiểm tra tiêu đề của trang bằng thuộc tính driver.title.
- Sau khi chạy chương trình, Chrome mở thành công website The Internet.
- Kết quả: Smoke Test chạy thành công.

3. Thử tạo lỗi
- Thay đổi dòng:
  driver.title

  thành:

  driver.titl

- Chạy lại chương trình.
- Chương trình phát sinh lỗi AttributeError vì WebDriver không có thuộc tính có tên "titl".
- Lỗi xảy ra do viết sai tên thuộc tính.

4. Cách khắc phục
- Đổi lại "driver.titl" thành "driver.title".
- Chạy lại chương trình.
- Kết quả: chương trình hoạt động bình thường và mở được website The Internet.

5. Nhận xét
Qua bài thực hành, em đã biết cách cài đặt Selenium, tạo WebDriver, mở trình duyệt Chrome, truy cập một website bằng Selenium và kiểm tra tiêu đề trang. Ngoài ra, em cũng thực hành cố tình tạo lỗi và xác định nguyên nhân của lỗi thông qua thông báo của Python.