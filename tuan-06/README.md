# Tuần 6 – Phân chia thư mục theo thành viên

Mỗi thành viên chỉ làm trong thư mục của mình để tránh xung đột (conflict) khi gộp vào `week-06`.

| Thành viên | Thư mục            | Nhánh riêng       |
|------------|--------------------|-------------------|
| Phan Anh   | `tuan-06/PhanAnh/` | `t06-PhanAnh`     |
| Nguyên     | `tuan-06/Nguyen/`  | `t06-Nguyen`      |
| Quân       | `tuan-06/Quan/`    | `t06-Quan`        |
| Trường     | `tuan-06/Truong/`  | `t06-truongdzai`  |
| Đăng       | `tuan-06/Dang/`    | `t06-Dang`        |

## Cấu trúc mỗi thư mục

```
tuan-06/<Ten>/
├── test_*.py   # bài kiểm thử của mình
├── anh/        # ảnh chụp kết quả chạy
└── notes.md    # ghi chú: đã làm gì, cách chạy, phần AI gợi ý
```

## Cách làm

```bash
git fetch origin
git checkout week-06
git pull
git checkout t06-<Ten>      # hoặc: git checkout -b t06-<Ten> nếu chưa có nhánh
git merge week-06           # lấy cấu trúc thư mục mới về nhánh riêng
# ... đặt code vào tuan-06/<Ten>/ ...
git add tuan-06/<Ten>/
git commit -m "T06: <mô tả>"
git push
```

Sau đó mở Pull Request: **base: `week-06` ← compare: `t06-<Ten>`** (không chọn `main`).

## Lưu ý

- Không commit `__pycache__/`, `.venv/`, `.vs/`.
- Chạy thử: `pytest -v tuan-06/<Ten>/`
