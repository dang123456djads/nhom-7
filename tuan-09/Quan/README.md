# Selenium Python – Kiểm thử Entry Ad và Disappearing Elements

## 1. Giới thiệu

Project gồm 2 chương trình kiểm thử tự động website bằng **Python** và **Selenium WebDriver**. Mỗi chương trình chạy độc lập, tự mở trình duyệt Google Chrome, thực hiện kiểm tra và đóng trình duyệt sau khi hoàn tất.

Hai trang được kiểm thử:

- **Entry Ad:** https://the-internet.herokuapp.com/entry_ad
- **Disappearing Elements:** https://the-internet.herokuapp.com/disappearing_elements

## 2. Cấu trúc project

```text
Selenium_Project/
├── test_entry_ad.py
├── test_disappearing_elements.py
└── README.md
```

## 3. Yêu cầu môi trường

- Python 3 đã được cài đặt.
- Google Chrome đã được cài đặt.
- Selenium phiên bản 4.
- Có kết nối Internet để truy cập website kiểm thử. Selenium Manager có thể tự quản lý ChromeDriver trong các phiên bản Selenium 4 hiện đại; nếu môi trường không tự tải được driver, cần cài đặt/cấu hình ChromeDriver tương thích với phiên bản Chrome.

## 4. Cài đặt

Mở Terminal tại thư mục project và chạy lệnh:

```bash
python -m pip install selenium
```

Kiểm tra Selenium đã được cài đặt:

```bash
python -m pip show selenium
```

## 5. Nội dung kiểm thử

### 5.1. Test Entry Ad – `test_entry_ad.py`

**Mục tiêu:** Kiểm tra quảng cáo bật lên có hiển thị và có thể đóng được hay không.

**Các bước thực hiện:**

1. Khởi tạo Chrome và thiết lập thời gian chờ tối đa 10 giây bằng `WebDriverWait`.
2. Truy cập trang chủ và xóa cookie để quảng cáo có cơ hội hiển thị lại.
3. Mở trang Entry Ad.
4. Dùng `EC.visibility_of_element_located` để chờ hộp quảng cáo hiển thị.
5. Dùng `EC.element_to_be_clickable` kết hợp CSS Selector để tìm và nhấn nút **Close**.
6. Dùng `EC.invisibility_of_element_located` để chờ hộp quảng cáo biến mất.
7. Đóng trình duyệt trong khối `finally`.

**Các lệnh Selenium chính:**

- `WebDriverWait(driver, 10)`: chờ tối đa 10 giây.
- `EC.visibility_of_element_located`: chờ phần tử hiển thị.
- `EC.element_to_be_clickable`: chờ phần tử có thể nhấn.
- `EC.invisibility_of_element_located`: chờ phần tử biến mất hoặc không còn hiển thị.
- `By.ID`, `By.CSS_SELECTOR`: xác định phần tử trên trang.

### 5.2. Test Disappearing Elements – `test_disappearing_elements.py`

**Mục tiêu:** Kiểm tra danh sách liên kết trên trang qua nhiều lần tải lại và quan sát liên kết có thể xuất hiện hoặc biến mất.

**Các bước thực hiện:**

1. Khởi tạo Chrome và mở trang Disappearing Elements.
2. Dùng Explicit Wait để chờ liên kết **Home** hiển thị.
3. Dùng `find_elements()` để lấy danh sách liên kết trong menu.
4. Dùng `len()` để đếm tổng số liên kết.
5. Dùng `By.LINK_TEXT` để tìm chính xác liên kết **Home** và **Gallery**.
6. Dùng `driver.refresh()` để tải lại trang và lặp lại quá trình kiểm tra 5 lần.
7. Đóng trình duyệt trong khối `finally`.

**Lưu ý:** Liên kết **Gallery** có thể xuất hiện hoặc không xuất hiện giữa các lần tải lại. Vì vậy, chương trình ghi nhận số lượng Gallery để quan sát, không yêu cầu Gallery luôn phải tồn tại. Chương trình kiểm tra Home xuất hiện đúng một lần và danh sách menu có ít nhất 4 liên kết.

**Các lệnh Selenium chính:**

- `WebDriverWait(driver, 10)`: chờ tối đa 10 giây.
- `EC.visibility_of_element_located`: chờ liên kết Home hiển thị.
- `find_elements()`: tìm tất cả phần tử phù hợp với locator.
- `By.LINK_TEXT`: tìm liên kết theo nội dung chữ chính xác.
- `driver.refresh()`: tải lại trang.
- `len()`: đếm số phần tử tìm được.

## 6. Cách chạy chương trình

Chạy riêng bài kiểm thử Entry Ad:

```bash
python test_entry_ad.py
```

Chạy riêng bài kiểm thử Disappearing Elements:

```bash
python test_disappearing_elements.py
```

Mỗi file sẽ tự mở một cửa sổ Chrome, thực hiện bài kiểm thử tương ứng và tự đóng trình duyệt khi kết thúc.

## 7. Xử lý ngoại lệ

Hai chương trình sử dụng `try-except-finally` để xử lý các tình huống có thể phát sinh:

- `TimeoutException`: không đạt được điều kiện chờ trong thời gian tối đa.
- `WebDriverException`: lỗi liên quan đến WebDriver hoặc trình duyệt.
- `AssertionError` (trong bài Disappearing Elements): kết quả kiểm tra không thỏa mãn điều kiện đã đặt.
- `finally`: đảm bảo gọi `driver.quit()` để đóng trình duyệt nếu driver đã được khởi tạo.

## 8. Kết quả mong đợi

- **Entry Ad:** quảng cáo hiển thị, nhấn Close thành công và hộp quảng cáo biến mất.
- **Disappearing Elements:** chương trình in ra danh sách liên kết và số lượng liên kết ở mỗi lần kiểm tra; liên kết Gallery được ghi nhận theo trạng thái thực tế sau từng lần tải lại.

Kết quả được hiển thị trực tiếp trong Terminal dưới dạng thông báo `PASS` hoặc `FAIL`.
