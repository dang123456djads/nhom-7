# Tuần 6 – Đăng

Nhánh: `t06-Dang`

## Đã làm
Bài 1 – Add/Remove Elements: Qua bài thực hành này em đã biết cách sử dụng Selenium để thêm và xóa các phần tử trên trang web. Chương trình đã thêm thành công 5 phần tử, sau đó xóa hết và kiểm tra lại kết quả. Em cũng đã sử dụng find_elements(), refresh() và xử lý ngoại lệ NoSuchElementException. Kết quả chạy chương trình đều PASS và đạt yêu cầu.

Bài 2 – Challenging DOM: Qua bài này em đã thực hành được nhiều cách tìm kiếm phần tử khác nhau như ID, Name, XPath, Link Text, Tag Name, Class Name và CSS Selector. Em đã tìm được 3 nút, 10 dòng dữ liệu trong bảng cùng 10 liên kết Edit và Delete, và em cũng hiểu hơn cách xử lý khi không tìm thấy phần tử và kiểm tra lại dữ liệu sau khi tải lại trang. Kết quả thực hiện đều PASS.

## Cách chạy
```bash
python test_add_remove.py
python test_challenging_dom.py
```

## Kết quả
Ảnh trong `tuan-06/Dang/anh/`

## Phần có AI gợi ý (giải thích lại được)
AI hỗ trợ viết các câu lệnh định vị phần tử bằng XPath, CSS Selector, ID, Class Name và Link Text.
AI gợi ý cách sử dụng try-except kết hợp với NoSuchElementException để xử lý trường hợp không tìm thấy phần tử.

