# Hướng dẫn cài đặt và chạy dự án

## 1. Dự án này cần gì?

Đây là bộ kiểm thử giao diện tự động bằng Python, pytest và Selenium. Các bài
test mở trang thật trên `https://the-internet.herokuapp.com`, thao tác như người
dùng và kiểm tra kết quả.

Bạn cần:

- Python đã cài và dùng được lệnh `python`.
- Google Chrome nếu chạy trình duyệt trên máy.
- Kết nối Internet để truy cập trang kiểm thử và để Selenium Manager tải driver
phù hợp khi cần.
- Hoặc một Selenium Grid đang chạy nếu muốn dùng Remote WebDriver.

Kho mã hiện chưa có `requirements.txt` hay cấu hình đóng gói dependency. Cài
pytest và Selenium trực tiếp bằng pip.

## 2. Mở đúng thư mục

Mở PowerShell tại thư mục chứa `README.md`, `conftest.py`, `page_objects/` và
`tests/`. Có thể kiểm tra bằng:

```powershell
Get-Location
Get-ChildItem
```

Chạy lệnh pytest từ thư mục này để pytest tìm được `conftest.py` và package
`page_objects`.

## 3. Cài môi trường

Tạo môi trường ảo (khuyến nghị):

```powershell
python -m venv .venv
```

Cài dependency bằng Python trong môi trường ảo:

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install pytest selenium
```

Cách này không cần bật script kích hoạt môi trường trong PowerShell. Nếu đã
kích hoạt `.venv`, có thể thay `.\.venv\Scripts\python.exe` bằng `python`.

## 4. Chạy kiểm thử

Chạy toàn bộ test, có hiển thị tên từng test:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Chạy một file:

```powershell
.\.venv\Scripts\python.exe -m pytest -v tests\test_login.py
```

Chạy các test có tên phù hợp với biểu thức:

```powershell
.\.venv\Scripts\python.exe -m pytest -v -k "scroll"
```

Chạy Chrome không mở cửa sổ:

```powershell
.\.venv\Scripts\python.exe -m pytest -v --headless
```

Kết hợp headless và chỉ chạy một file:

```powershell
.\.venv\Scripts\python.exe -m pytest -v --headless tests\test_login.py
```

## 5. Chạy qua Selenium Grid

Khởi động Selenium Grid riêng, rồi truyền URL endpoint của Grid:

```powershell
.\.venv\Scripts\python.exe -m pytest -v --remote-url http://localhost:4444/wd/hub
```

Có thể kết hợp với `--headless` nếu cấu hình node của Grid hỗ trợ:

```powershell
.\.venv\Scripts\python.exe -m pytest -v --remote-url http://localhost:4444/wd/hub --headless
```

Không truyền `--remote-url` thì fixture `driver` tạo Chrome cục bộ. Khi truyền
tham số này, test dùng `webdriver.Remote`; vì vậy endpoint phải truy cập được
và Grid phải có node phù hợp với Chrome.

## 6. Hiểu kết quả và ảnh chụp

- `PASSED`: các bước và điều kiện kiểm tra của test đều thành công.
- `FAILED`: một bước thao tác hoặc assertion không đạt; xem traceback để biết
  file, test và dòng lỗi.
- `ERROR`: lỗi trong quá trình chuẩn bị/chạy test, chẳng hạn không tạo được
  WebDriver.
- Nếu test thất bại sau khi chạy phần thân test và fixture `driver` còn dùng
  được, `conftest.py` cố chụp ảnh vào `screenshots\failed\`. Đường dẫn/kết quả
  chụp xuất hiện trong phần báo cáo pytest.
- Hai file `test_floating_menu.py` và `test_infinite_scroll.py` cũng tự lưu ảnh
  kiểm thử vào `screenshots\` khi chạy các test chụp ảnh.
- Thư mục `screenshots\` được tạo khi fixture `screenshot_dir` được dùng; không
  phải lần chạy nào cũng tạo thư mục này.

## 7. Khi gặp lỗi thường thấy

1. **`No module named pytest` hoặc `No module named selenium`**: cài lại bằng
   lệnh pip ở bước 3 trong đúng Python/môi trường đang chạy test.
2. **Không khởi động được Chrome/WebDriver**: kiểm tra Chrome đã cài, máy có
   thể truy cập Internet để Selenium Manager lấy driver, và thử cập nhật Chrome.
3. **Không truy cập được trang**: kiểm tra Internet, proxy/firewall và thử mở
   URL của bài test trong trình duyệt.
4. **Lỗi khi dùng `--remote-url`**: kiểm tra Grid đang chạy, endpoint đúng và
   node còn khả dụng. Không dùng tham số này nếu muốn chạy Chrome cục bộ.
5. **Một test lỗi ngẫu nhiên do website thay đổi/chậm**: xem URL, assertion và
   ảnh chụp (nếu có); website được kiểm thử là dịch vụ bên ngoài, không phải
   ứng dụng được đóng gói trong repository.

Một giới hạn đã biết: sau khi đóng modal Entry Ad, link bật lại vẫn được kiểm
tra là hiện diện, nhưng test không khẳng định trang mở lại modal. Endpoint được
website hiện tại gọi từ link này trả về HTTP 404.

## 8. Đọc tiếp

- [README.md](README.md): bản tóm tắt cấu trúc.
- [GIAI_THICH_DU_AN.md](GIAI_THICH_DU_AN.md): luồng chạy, vai trò từng lớp,
  từng nhóm test và lộ trình đọc để trình bày dự án.
