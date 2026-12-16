# Tuần 8 – Trường

Nhánh: `t08-truongdzai`

## Đã làm
- Viết test case bằng lời cho chức năng 3 (`testcases_truongdzai.md`): 1 trường hợp đúng, 2 trường hợp sai.
- Viết 3 bài kiểm thử trong `test_chucnang3_truongdzai.py`: đăng nhập đúng, sai tên đăng nhập, sai mật khẩu.
- Chờ bằng `WebDriverWait` + `EC.visibility_of_element_located`, không dùng `time.sleep`.
- Chạy lại toàn bộ bài kiểm thử 3 lần để tìm bài lỗi hoặc không ổn định.

## Cách chạy
```bash
pytest -v tuan-08/Truong/
```

## Kết quả
Ảnh trong `tuan-08/Truong/anh/`
- Chạy file tuần 8: 3 passed.

## Phần có AI gợi ý (giải thích lại được)
- AI gợi ý tách hàm `dang_nhap(driver, user, pwd)` dùng chung. Mình hiểu: tách hàm giúp không lặp code, và chỉ cần đổi dữ liệu đầu vào là tạo được trường hợp sai.
- AI gợi ý dùng `visibility_of_element_located` thay vì `presence_of_element_located`, vì thông báo phải hiện ra trên màn hình thì mới đọc được chữ.
- Đã tự kiểm tra: đối chiếu chữ thông báo với kết quả thật khi chạy.

## Bài kiểm thử còn lỗi hoặc chưa ổn định
| Bài | Hiện tượng | Dự đoán nguyên nhân |
|---|---|---|
| (chưa có) | Chạy 3 lần đều passed | Chưa phát hiện lỗi |