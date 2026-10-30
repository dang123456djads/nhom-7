Trong bài tập thực hành tuần 4, em đã cài đặt được Selenium để kiểm thử tự động trên trình duyệt Chrome. Ban đầu em thử chạy với lệnh py test_smoke.py thì chương trình không chạy, sau đó em tìm hiểu và chạy thử lệnh python -m pytest -v test_smoke.py thì đã chạy thành công bài kiểm thử. 
Bài kiểm thử này em dùng để mở trang web The Internet , kiểm tra tiêu đề trang và nội dung tiêu đề chính. Kết quả trả ra là passed 15.77s. Qua bài tập này em đã biết cách sử dụng các lệnh cơ bản để tự động kiểm thử trên trình duyệt
- tiếp theo em thử sửa câu lệnh: assert driver.title == "The Internet" thành assert driver.title == "Trang web của tôi". Chạy chương trình kết quả là 1 failed và thông báo lỗi AssertionError ở dòng 18 do tiêu đề thực tế của trang web không khớp. Sau khi nhập đúng tiêu đề trang web thì chương trình hoạt động bình thường.
<!-- CÂU HỎI SAU KHI ĐỌC TÀI LIÊU: -->
Tại sao cần sử dụng pytest để chạy bài kiểm thử thay vì chạy trực tiếp file Python?

Khi kiểm thử trên các trang web phức tạp, Selenium có thể xử lý như thế nào khi phần tử chưa tải xong hoặc nội dung trang thay đổi.

<!-- Sử dụng AI hỗ trợ học tập -->
Em sử dụng AI để hỗ trợ tìm hiểu cách chạy các bài kiểm thử Selenium bằng pytest, và giải thích kết quả.