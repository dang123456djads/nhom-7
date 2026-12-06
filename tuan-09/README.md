# Tuần 9 – Phân chia thư mục theo thành viên

Mỗi thành viên chỉ làm trong thư mục của mình để tránh xung đột (conflict) khi gộp vào `week-09`.

| Thành viên | Thư mục            | Nhánh riêng       |
|------------|--------------------|-------------------|
| Phan Anh   | `tuan-09/PhanAnh/` | `t09-PhanAnh`     |
| Nguyên     | `tuan-09/Nguyen/`  | `t09-Nguyen`      |
| Quân       | `tuan-09/Quan/`    | `t09-Quan`        |
| Trường     | `tuan-09/Truong/`  | `t09-truongdzai`  |
| Đăng       | `tuan-09/Dang/`    | `t09-Dang`        |

## Cấu trúc mỗi thư mục

```
tuan-09/<Ten>/
├── test_*.py   # bài kiểm thử của mình
├── anh/        # ảnh chụp kết quả chạy
└── notes.md    # ghi chú: đã làm gì, cách chạy, phần AI gợi ý
```

## Cách làm

```bash
git fetch origin
git checkout week-09
git pull
git checkout -b t09-<Ten>      # tạo nhánh riêng từ week-09
# ... đặt code vào tuan-09/<Ten>/ ...
git add tuan-09/<Ten>/
git commit -m "T09: <mô tả>"
git push -u origin t09-<Ten>
```

Sau đó mở Pull Request: **base: `week-09` ← compare: `t09-<Ten>`** (không chọn `main`).

## Lưu ý

- Không commit `__pycache__/`, `.venv/`, `.vs/`.
- Không dùng `git push --force`, không sửa thẳng trên `week-09` hay `main`.
- Chạy thử: `pytest -v tuan-09/<Ten>/`
