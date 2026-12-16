# Tuần 7 – Phan Anh

Nhánh: `t07-PhanAnh`

## Đã làm

-

## Cách chạy

```bash
pytest -v tuan-07/PhanAnh/
```

## Kết quả

Ảnh trong `tuan-07/PhanAnh/anh/`

## Phần có AI gợi ý (giải thích lại được)

-

# Ghi chú Tuần 7 - Chờ đúng lúc (Waits)

- **Vì sao không nên dùng lệnh `time.sleep` để chờ?**
  Vì `time.sleep(n)` ép chương trình dừng cứng đúng `n` giây bất kể trang web đã tải xong hay chưa. Nếu trang tải xong sau 1 giây, bài test vẫn phải chờ lãng phí thêm `n-1` giây (làm chậm bộ test). Ngược lại, nếu mạng chậm mất `n+2` giây, bài test vẫn bị lỗi.
- **Chờ “phần tử hiển thị” khác chờ “phần tử bấm được” thế nào?**
  - `visibility_of_element_located` (hiển thị): Chỉ kiểm tra phần tử đã xuất hiện trên giao diện và có kích thước > 0 hay chưa (dùng để đọc chữ, kiểm tra thông báo).
  - `element_to_be_clickable` (bấm được): Vừa phải hiển thị, vừa phải ở trạng thái **enabled** (không bị vô hiệu hóa/disabled) thì mới click được (dùng cho nút bấm, link).
- **Làm sao bấm OK trên hộp thoại alert?**
  Dùng lệnh chuyển ngữ cảnh sang alert rồi gọi `accept()`:
  `driver.switch_to.alert.accept()`

## 2. Nhận xét thí nghiệm có và không có lệnh chờ

- **Không dùng lệnh chờ:** Trên trang `/dynamic_loading/1`, sau khi bấm Start, dòng chữ `Hello World!` mất vài giây mới hiện ra. Code chạy ngay lập tức nên không đọc được chữ (ra chuỗi rỗng), gây sai lệch kết quả.
- **Có dùng lệnh chờ tường minh (`WebDriverWait`):** Chương trình tự động đợi đúng lúc dòng chữ hiển thị rồi mới đọc, chạy ổn định 100% và không tốn thời gian chờ dư thừa.
