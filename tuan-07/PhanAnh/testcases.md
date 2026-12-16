# Test Cases - Chức năng 2: Đăng nhập (Login)

## TC01: Đăng nhập thành công với tài khoản hợp lệ

- **Điều kiện tiên quyết:** Người dùng đang ở trang Đăng nhập (`/login`).
- **Các bước thực hiện:**
  1. Nhập Username hợp lệ: `tomsmith`
  2. Nhập Password hợp lệ: `SuperSecretPassword!`
  3. Bấm nút `Login`.
- **Kết quả mong đợi:** Chuyển sang trang `/secure`, hiển thị thông báo thành công `"You logged into a secure area!"`.

## TC02: Đăng nhập thất bại khi nhập sai mật khẩu (Trường hợp nhập sai)

- **Điều kiện tiên quyết:** Người dùng đang ở trang Đăng nhập (`/login`).
- **Các bước thực hiện:**
  1. Nhập Username hợp lệ: `tomsmith`
  2. Nhập Password sai: `MatKhauSai123`
  3. Bấm nút `Login`.
- **Kết quả mong đợi:** Vẫn ở trang `/login`, hiển thị thông báo lỗi `"Your password is invalid!"`.

## TC03: Đăng nhập thất bại khi bỏ trống Username và Password (Trường hợp thao tác sai)

- **Điều kiện tiên quyết:** Người dùng đang ở trang Đăng nhập (`/login`).
- **Các bước thực hiện:**
  1. Không nhập gì vào ô Username và Password.
  2. Bấm nút `Login`.
- **Kết quả mong đợi:** Vẫn ở trang `/login`, hiển thị thông báo lỗi `"Your username is invalid!"`.
