# Tuần 7 – Phân chia thư mục theo thành viên

Mỗi thành viên chỉ làm trong thư mục của mình để tránh xung đột (conflict) khi gộp vào `week-07`.

| Thành viên | Thư mục            | Nhánh riêng       |
|------------|--------------------|-------------------|
| Phan Anh   | `tuan-07/PhanAnh/` | `t07-PhanAnh`     |
| Nguyên     | `tuan-07/Nguyen/`  | `t07-Nguyen`      |
| Quân       | `tuan-07/Quan/`    | `t07-Quan`        |
| Trường     | `tuan-07/Truong/`  | `t07-truongdzai`  |
| Đăng       | `tuan-07/Dang/`    | `t07-Dang`        |

## Cấu trúc mỗi thư mục

```
tuan-07/<Ten>/
├── test_*.py   # bài kiểm thử của mình
├── anh/        # ảnh chụp kết quả chạy
└── notes.md    # ghi chú: đã làm gì, cách chạy, phần AI gợi ý
```

## Cách làm

```bash
git fetch origin
git checkout week-07
git pull
git checkout -b t07-<Ten>      # tạo nhánh riêng từ week-07
# ... đặt code vào tuan-07/<Ten>/ ...
git add tuan-07/<Ten>/
git commit -m "T07: <mô tả>"
git push -u origin t07-<Ten>
```

Sau đó mở Pull Request: **base: `week-07` ← compare: `t07-<Ten>`** (không chọn `main`).

## Lưu ý

- Không commit `__pycache__/`, `.venv/`, `.vs/`.
- Không dùng `git push --force`, không sửa thẳng trên `week-07` hay `main`.
- Chạy thử: `pytest -v tuan-07/<Ten>/`
