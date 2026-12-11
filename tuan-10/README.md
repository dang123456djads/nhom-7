# Tuần 10 – Phân chia thư mục theo thành viên

Mỗi thành viên chỉ làm trong thư mục của mình để tránh xung đột (conflict) khi gộp vào `week-10`.

| Thành viên | Thư mục            | Nhánh riêng       |
|------------|--------------------|-------------------|
| Phan Anh   | `tuan-10/PhanAnh/` | `t10-PhanAnh`     |
| Nguyên     | `tuan-10/Nguyen/`  | `t10-Nguyen`      |
| Quân       | `tuan-10/Quan/`    | `t10-Quan`        |
| Trường     | `tuan-10/Truong/`  | `t10-truongdzai`  |
| Đăng       | `tuan-10/Dang/`    | `t10-Dang`        |

## Cấu trúc mỗi thư mục

```
tuan-10/<Ten>/
├── test_*.py   # bài kiểm thử của mình
├── anh/        # ảnh chụp kết quả chạy
└── notes.md    # ghi chú: đã làm gì, cách chạy, phần AI gợi ý
```

## Cách làm

```bash
git fetch origin
git checkout week-10
git pull
git checkout -b t10-<Ten>      # tạo nhánh riêng từ week-10
# ... đặt code vào tuan-10/<Ten>/ ...
git add tuan-10/<Ten>/
git commit -m "T10: <mô tả>"
git push -u origin t10-<Ten>
```

Sau đó mở Pull Request: **base: `week-10` ← compare: `t10-<Ten>`** (không chọn `main`).

## Lưu ý

- Không commit `__pycache__/`, `.venv/`, `.vs/`.
- Không dùng `git push --force`, không sửa thẳng trên `week-10` hay `main`.
- Chạy thử: `pytest -v tuan-10/<Ten>/`
