# Tuần 8 – Phân chia thư mục theo thành viên

Mỗi thành viên chỉ làm trong thư mục của mình để tránh xung đột (conflict) khi gộp vào `week-08`.

| Thành viên | Thư mục            | Nhánh riêng       |
|------------|--------------------|-------------------|
| Phan Anh   | `tuan-08/PhanAnh/` | `t08-PhanAnh`     |
| Nguyên     | `tuan-08/Nguyen/`  | `t08-Nguyen`      |
| Quân       | `tuan-08/Quan/`    | `t08-Quan`        |
| Trường     | `tuan-08/Truong/`  | `t08-truongdzai`  |
| Đăng       | `tuan-08/Dang/`    | `t08-Dang`        |

## Cấu trúc mỗi thư mục

```
tuan-08/<Ten>/
├── test_*.py   # bài kiểm thử của mình
├── anh/        # ảnh chụp kết quả chạy
└── notes.md    # ghi chú: đã làm gì, cách chạy, phần AI gợi ý
```

## Cách làm

```bash
git fetch origin
git checkout week-08
git pull
git checkout -b t08-<Ten>      # tạo nhánh riêng từ week-08
# ... đặt code vào tuan-08/<Ten>/ ...
git add tuan-08/<Ten>/
git commit -m "T08: <mô tả>"
git push -u origin t08-<Ten>
```

Sau đó mở Pull Request: **base: `week-08` ← compare: `t08-<Ten>`** (không chọn `main`).

## Lưu ý

- Không commit `__pycache__/`, `.venv/`, `.vs/`.
- Không dùng `git push --force`, không sửa thẳng trên `week-08` hay `main`.
- Chạy thử: `pytest -v tuan-08/<Ten>/`
