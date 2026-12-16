# Danh sách Test Case cho Chức năng Đăng nhập (The Internet)

## Test Case 1: Đăng nhập thành công
- **Mục tiêu:** Kiểm tra đăng nhập với tài khoản hợp lệ.
- **Các bước thực hiện:**
  1. Truy cập trang `https://the-internet.herokuapp.com/login`
  2. Nhập `tomsmith` vào ô Username.
  3. Nhập `SuperSecretPassword!` vào ô Password.
  4. Nhấn nút Login.
- **Dữ liệu vào:** Username = `tomsmith`, Password = `SuperSecretPassword!`
- **Kết quả mong đợi:** Đăng nhập thành công, chuyển hướng tới trang `/secure` và hiển thị thông báo "You logged into a secure area!".

---

## Test Case 2: Đăng nhập thất bại - Sai Mật khẩu
- **Mục tiêu:** Kiểm tra hệ thống báo lỗi khi nhập đúng tên đăng nhập nhưng sai mật khẩu.
- **Các bước thực hiện:**
  1. Truy cập trang `https://the-internet.herokuapp.com/login`
  2. Nhập `tomsmith` vào ô Username.
  3. Nhập mật khẩu cá nhân `truong123` vào ô Password.
- **Dữ liệu vào:** Username = `tomsmith`, Password = `truong123`
- **Kết quả mong đợi:** Đăng nhập thất bại và hiển thị thông báo lỗi "Your password is invalid!".

---

## Test Case 3: Đăng nhập thất bại - Sai Tên đăng nhập
- **Mục tiêu:** Kiểm tra hệ thống báo lỗi khi nhập tên đăng nhập không tồn tại.
- **Các bước thực hiện:**
  1. Truy cập trang `https://the-internet.herokuapp.com/login`
  2. Nhập tên cá nhân `truongdzai` vào ô Username.
  3. Nhập `SuperSecretPassword!` vào ô Password.
- **Dữ liệu vào:** Username = `truongdzai`, Password = `SuperSecretPassword!`
- **Kết quả mong đợi:** Đăng nhập thất bại và hiển thị thông báo lỗi "Your username is invalid!".