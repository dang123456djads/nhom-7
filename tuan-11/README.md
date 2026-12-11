# Tuần 11 – Phân chia thư mục theo thành viên

Mỗi thành viên chỉ làm trong thư mục của mình để tránh xung đột (conflict) khi gộp vào `week-11`.

| Thành viên | Thư mục            | Nhánh riêng       |
|------------|--------------------|-------------------|
| Phan Anh   | `tuan-11/PhanAnh/` | `t11-PhanAnh`     |
| Nguyên     | `tuan-11/Nguyen/`  | `t11-Nguyen`      |
| Quân       | `tuan-11/Quan/`    | `t11-Quan`        |
| Trường     | `tuan-11/Truong/`  | `t11-truongdzai`  |
| Đăng       | `tuan-11/Dang/`    | `t11-Dang`        |

## Cấu trúc mỗi thư mục

```
tuan-11/<Ten>/
├── test_*.py   # bài kiểm thử của mình
├── anh/        # ảnh chụp kết quả chạy
└── notes.md    # ghi chú: đã làm gì, cách chạy, phần AI gợi ý
```

## Cách làm

```bash
git fetch origin
git checkout week-11
git pull
git checkout -b t11-<Ten>      # tạo nhánh riêng từ week-11
# ... đặt code vào tuan-11/<Ten>/ ...
git add tuan-11/<Ten>/
git commit -m "T11: <mô tả>"
git push -u origin t11-<Ten>
```

Sau đó mở Pull Request: **base: `week-11` ← compare: `t11-<Ten>`** (không chọn `main`).

## Lưu ý

- Không commit `__pycache__/`, `.venv/`, `.vs/`.
- Không dùng `git push --force`, không sửa thẳng trên `week-11` hay `main`.
- Chạy thử: `pytest -v tuan-11/<Ten>/`
