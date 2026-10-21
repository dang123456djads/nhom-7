# Ghi chú Tuần 5 - KiemThuNhomCristianoSiuuu

## 1. Trả lời câu hỏi đọc tài liệu
* **Với ô tên đăng nhập ở trang /login, nên xác định bằng cách nào là ổn định nhất, vì sao?**
  - Nên xác định bằng **`id`** (`By.ID, "username"`), vì ID trong HTML thường là duy nhất trên trang web, ít bị thay đổi khi giao diện cập nhật nên test script chạy rất ổn định và nhanh.

* **Muốn nhập chữ vào một ô thì dùng lệnh gì?**
  - Dùng phương thức **`.send_keys("nội_dung")`** sau khi đã tìm được phần tử bằng `find_element`.

* **Làm thế nào để biết ID của một ô nhập trên trang bằng Chrome DevTools?**
  - Nhấp chuột phải vào ô nhập trên trang web -> chọn **Inspect (Kiểm tra)**. Cửa sổ DevTools mở ra, nhìn vào thẻ HTML (`<input>`) tương ứng để xem thuộc tính `id="..."`.

* **Nếu kết quả thực tế khác mong đợi thì pytest báo gì?**
  - pytest sẽ báo lỗi **`AssertionError`**, hiển thị dòng code bị lỗi và chỉ rõ sự khác biệt giữa kết quả thực tế và kết quả mong đợi.

## 2. Ghi chú về AI
- Đã sử dụng AI để hỗ trợ viết cấu trúc Pytest Fixture `@pytest.fixture` giúp tái sử dụng trình duyệt cho cả 3 bài test hiệu quả hơn.