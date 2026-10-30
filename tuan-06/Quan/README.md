# Selenium Web Testing

## 1. Giới thiệu

Dự án thực hiện kiểm thử tự động bằng Python và Selenium WebDriver trên hai trang web thuộc The Internet:

- **Trang 1:** Add/Remove Elements  
  https://the-internet.herokuapp.com/add_remove_elements/
- **Trang 2:** Challenging DOM  
  https://the-internet.herokuapp.com/challenging_dom

Mục tiêu là thực hành tìm kiếm phần tử trên trang web, kiểm tra các chức năng cơ bản và xử lý ngoại lệ khi không tìm thấy phần tử.

## 2. Công nghệ sử dụng

- Ngôn ngữ: Python
- Thư viện kiểm thử: `unittest`
- Công cụ tự động hóa trình duyệt: Selenium WebDriver
- Trình duyệt: Google Chrome
- Môi trường lập trình: Visual Studio Code

## 3. Cấu trúc thư mục

```text
selenium-testing/
├── test_add_remove_elements.py
├── test_challenging_dom.py
└── README.md
```

## 4. Nội dung kiểm thử

### 4.1. Add/Remove Elements

File: `test_add_remove_elements.py`

Các trường hợp kiểm thử:

- Kiểm tra tiêu đề trang.
- Kiểm tra phần tử nội dung bằng ID.
- Kiểm tra chức năng thêm một phần tử.
- Kiểm tra chức năng thêm nhiều phần tử.
- Kiểm tra chức năng xóa phần tử.
- Kiểm tra trạng thái sau khi làm mới trang.
- Kiểm tra ngoại lệ `NoSuchElementException` khi tìm phần tử không tồn tại.

### 4.2. Challenging DOM

File: `test_challenging_dom.py`

Các trường hợp kiểm thử:

- Kiểm tra tiêu đề trang.
- Kiểm tra sự tồn tại của các nút.
- Kiểm tra số lượng hàng và ô trong bảng dữ liệu.
- Kiểm tra các liên kết `edit` và `delete`.
- Kiểm tra thao tác nhấn nút.
- Kiểm tra trang sau khi làm mới.
- Kiểm tra ngoại lệ `NoSuchElementException`.

## 5. Các phương thức và bộ định vị được sử dụng

| Thành phần | Mục đích |
|---|---|
| `find_element()` | Tìm một phần tử đầu tiên phù hợp |
| `find_elements()` | Tìm tất cả phần tử phù hợp |
| `By.ID` | Định vị theo thuộc tính ID |
| `By.NAME` | Định vị theo thuộc tính name |
| `By.XPATH` | Định vị bằng biểu thức XPath |
| `By.LINK_TEXT` | Định vị liên kết theo toàn bộ nội dung |
| `By.PARTIAL_LINK_TEXT` | Định vị liên kết theo một phần nội dung |
| `By.TAG_NAME` | Định vị theo tên thẻ HTML |
| `By.CLASS_NAME` | Định vị theo tên lớp CSS |
| `By.CSS_SELECTOR` | Định vị bằng bộ chọn CSS |
| `refresh()` | Tải lại trang web |
| `NoSuchElementException` | Ngoại lệ khi không tìm thấy phần tử |

## 6. Cài đặt môi trường

### Bước 1: Kiểm tra Python

Mở Terminal trong VS Code:

```bash
python --version
```

### Bước 2: Cài đặt Selenium

```bash
python -m pip install selenium
```

### Bước 3: Kiểm tra trình duyệt

Cài đặt Google Chrome và bảo đảm máy tính có thể mở trình duyệt. Selenium 4 có Selenium Manager hỗ trợ quản lý driver tự động trong các môi trường tương thích.

## 7. Cách chạy kiểm thử

Chạy file kiểm thử thứ nhất:

```bash
python -m unittest -v test_add_remove_elements.py
```

Chạy file kiểm thử thứ hai:

```bash
python -m unittest -v test_challenging_dom.py
```

Chạy toàn bộ các bài kiểm thử trong thư mục:

```bash
python -m unittest discover -v
```

## 8. Kết quả mong đợi

Khi thực thi, chương trình sẽ mở Chrome, truy cập trang web, thực hiện các thao tác kiểm thử và hiển thị kết quả trong Terminal.

- `OK`: Các kiểm thử đã chạy thành công.
- `FAIL`: Một điều kiện kiểm thử không được đáp ứng.
- `ERROR`: Phát sinh lỗi trong quá trình thực thi.
- `skipped`: Một kiểm thử được bỏ qua theo điều kiện trong chương trình.

Kết quả thực tế phụ thuộc vào cấu trúc trang web, môi trường Python, Selenium và khả năng truy cập Internet.

## 9. Kết luận

Bài thực hành giúp làm quen với Selenium WebDriver, các phương pháp định vị phần tử HTML và cách xây dựng kiểm thử tự động bằng `unittest`. Qua hai trang web, người thực hiện có thể thực hành thao tác với nút, liên kết, bảng dữ liệu, làm mới trang và xử lý ngoại lệ khi tìm phần tử.

